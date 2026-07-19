const axios = require("axios");
const pool = require("../config/db");
const fs = require("fs");
const path = require("path");
const PDFDocument = require("pdfkit");
const QRCode = require("qrcode");

// 🔹 Category → Department Mapping
const departmentMap = {
  road: "Road & Traffic management Department",
  garbage: "Solid Waste Management",
  streetlight: "Electric Department",
  water: "Water Supply Department",
  sewage: "Sewage & Drainage Department",
  encroachment: "Encroachment Department"
};

// 🔹 Priority Keywords
const urgentWords = ["urgent", "immediately", "asap", "जल्दी", "तुरंत"];

// 🔹 Priority Function
function getPriority(text) {
  const lowerText = text.toLowerCase();
  return urgentWords.some(word => lowerText.includes(word))
    ? "high"
    : "medium";
}

// 🔹 Token-based Jaccard Similarity helper
const stopWords = new Set(["is", "a", "an", "the", "on", "in", "at", "near", "to", "for", "of", "and", "or", "with", "here", "there", "this", "that", "these", "those", "it", "its", "by", "from", "up", "about", "into", "over", "after", "before", "out", "off", "down", "no", "not"]);

function getTokens(str) {
  if (!str) return [];
  return str.toLowerCase()
    .replace(/[^a-z0-9\s\u0900-\u097F]/g, "")
    .split(/\s+/)
    .filter(w => w && !stopWords.has(w))
    .map(w => w.replace(/s$/, "")); // simple stemming for plurals (e.g. potholes -> pothole)
}

function getStringSimilarity(str1, str2) {
  const tokens1 = new Set(getTokens(str1));
  const tokens2 = new Set(getTokens(str2));

  if (tokens1.size === 0 && tokens2.size === 0) return 1;
  if (tokens1.size === 0 || tokens2.size === 0) return 0;

  let intersection = 0;
  for (const token of tokens1) {
    if (tokens2.has(token)) {
      intersection++;
    }
  }

  const union = tokens1.size + tokens2.size - intersection;
  return intersection / union;
}

exports.getAllComplaints = async (req, res) => {

  try {

    const result = await pool.query(
      "SELECT * FROM complaints ORDER BY created_at DESC"
    )

    res.json(result.rows)

  } catch (err) {
    console.error(err)
    res.status(500).json({ error: "server error" })
  }

}


exports.updateComplaint = async (req, res) => {

  const { id } = req.params
  const { status } = req.body

  try {

    await pool.query(
      "UPDATE complaints SET status=$1 WHERE id=$2",
      [status, id]
    )

    res.json({ message: "updated" })

  } catch (err) {
    console.error(err)
    res.status(500).json({ error: "server error" })
  }

}

// 🔹 Main Controller
exports.createComplaint = async (req, res) => {
  const complaint = req.body.complaint || req.body.complaint_text;

  const citizenName = req.body.name || null;
  const citizenPhone = req.body.phone || null;
  const citizenLocation = req.body.location || null;
  const citizenEmail = req.body.email || null;

  // ✅ Safety check
  if (!complaint) {
    return res.status(400).json({ error: "Complaint is required" });
  }

  try {
    // 🔹 Duplicate Detection
    const activeComplaintsResult = await pool.query(
      "SELECT id, complaint_text, status FROM complaints WHERE status != 'resolved'"
    );
    const existingComplaints = activeComplaintsResult.rows;

    for (const existing of existingComplaints) {
      const similarity = getStringSimilarity(complaint, existing.complaint_text);
      if (similarity >= 0.75) {
        return res.status(409).json({
          error: "Duplicate complaint detected. A similar complaint is already registered.",
          duplicate_id: existing.id,
          duplicate_text: existing.complaint_text
        });
      }
    }

    // 🔹 Call Python ML API
    const mlResponse = await axios.post("http://localhost:5000/predict", {
      complaint: complaint,
    });

    let category = (mlResponse.data.category || "").toLowerCase();

    // 🔹 Normalize properly (VERY IMPORTANT FIX)
    if (category.includes("road")) {
      category = "road";
    } else if (category.includes("traffic")) {
      category = "road";
    } else if (category.includes("garbage") || category.includes("waste")) {
      category = "garbage";
    } else if (category.includes("water")) {
      category = "water";
    } else if (category.includes("sewage")) {
      category = "sewage";
    }

    // const lowerText = complaint.toLowerCase();

    // // 🔹 Sewage keywords
    // const sewageKeywords = ["drain", "sewage", "nala", "नाला", "नाली"];
    // // 🔹 Traffic keywords
    // const trafficKeywords = ["traffic", "signal", "ट्रैफिक"];

    // // 🔹 Override logic
    // if (sewageKeywords.some(word => lowerText.includes(word))) {
    //   category = "sewage";
    // }


    // 🔹 Department routing
    const department = departmentMap[category] || "General";

    // 🔹 Priority detection
    const priority = getPriority(complaint);

    // 🔹 Insert into DB
    const now = new Date();
    const year = now.getFullYear();
    let deadline = new Date();

    // 🔹 SLA logic
    if (priority === "high") {
      deadline.setDate(now.getDate() + 2);
    } else {
      deadline.setDate(now.getDate() + 4);
    }

    const imagePath = req.file ? `uploads/${req.file.filename}` : null;

    const result = await pool.query(
      `INSERT INTO complaints
  (
    complaint_text,
    category,
    priority,
    status,
    department,
    deadline,
    created_at,
    image_path,
    citizen_name,
    citizen_phone,
    citizen_email,
    location
  )
  VALUES
  ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,$12)
  RETURNING *`,
      [
        complaint,
        category,
        priority,
        "pending",
        department,
        deadline,
        now,
        imagePath,
        citizenName,
        citizenPhone,
        citizenEmail,
        citizenLocation
      ]
    );

    // ===============================
    // Generate Tracking ID
    // ===============================

    const complaintId = result.rows[0].id;

    const trackingId = `LSA-${year}-${String(complaintId).padStart(6, "0")}`;

    await pool.query(
      `UPDATE complaints
   SET tracking_id = $1
   WHERE id = $2`,
      [trackingId, complaintId]
    );

    // Update returned object
    result.rows[0].tracking_id = trackingId;

    // ===============================
    // Generate PDF Receipt
    // ===============================
    const pdfPath = path.join(__dirname, "../receipts", `${trackingId}.pdf`);
    const doc = new PDFDocument({ margin: 50 });
    const writeStream = fs.createWriteStream(pdfPath);
    doc.pipe(writeStream);

    // Header
    doc.fontSize(20).text("LokSevaAI", { align: "center" });
    doc.fontSize(14).text("Complaint Acknowledgement Receipt", { align: "center" });
    doc.moveDown();

    // QR Code
    try {
      const qrDataUrl = await QRCode.toDataURL(trackingId);
      const base64Data = qrDataUrl.replace("data:image/png;base64,", "");
      const qrBuffer = Buffer.from(base64Data, "base64");
      doc.image(qrBuffer, doc.page.width - 150, 50, { width: 100 });
    } catch (err) {
      console.error("QR Code generation error:", err);
    }

    // Complaint Details
    doc.fontSize(12);
    doc.text(`Tracking ID: ${trackingId}`);
    doc.text(`Date & Time: ${now.toLocaleString()}`);
    doc.text(`Status: Pending`);
    doc.moveDown();

    doc.text(`Citizen Name: ${citizenName || "N/A"}`);
    doc.text(`Phone: ${citizenPhone || "N/A"}`);
    doc.text(`Email: ${citizenEmail || "N/A"}`);
    doc.text(`Location: ${citizenLocation || "N/A"}`);
    doc.moveDown();

    doc.text(`Category: ${category}`);
    doc.text(`Department: ${department}`);
    doc.text(`Priority: ${priority.toUpperCase()}`);
    doc.text(`Deadline: ${deadline.toLocaleString()}`);
    doc.moveDown();

    doc.text(`Complaint Description:`);
    doc.text(complaint);

    doc.end();

    await new Promise((resolve) => writeStream.on("finish", resolve));

    // ===============================
    // Send Response
    // ===============================

    res.status(201).json({
      message: "Complaint registered successfully",
      data: result.rows[0]
    });

  } catch (error) {
    console.error("ERROR:", error.message);
    res.status(500).json({ error: "Something went wrong" });
  }
};

//Get complaint by ID

exports.getComplaintById = async (req, res) => {

  const { id } = req.params;

  try {

    let result;
    if (!isNaN(id) && !id.toString().startsWith("LSA")) {
      result = await pool.query("SELECT * FROM complaints WHERE id=$1", [id]);
    } else {
      result = await pool.query("SELECT * FROM complaints WHERE tracking_id=$1", [id]);
    }

    if (result.rows.length === 0) {
      return res.status(404).json({ error: "Complaint not found" });
    }

    res.json(result.rows[0]);

  } catch (error) {
    console.error(error);
    res.status(500).json({ error: "Server error" });
  }

};

exports.downloadReceipt = (req, res) => {
  const { trackingId } = req.params;
  const pdfPath = path.join(__dirname, "../receipts", `${trackingId}.pdf`);

  if (fs.existsSync(pdfPath)) {
    res.download(pdfPath, `${trackingId}.pdf`, (err) => {
      if (err) {
        console.error("Error downloading PDF:", err);
        if (!res.headersSent) {
          res.status(500).json({ error: "Could not download the receipt." });
        }
      }
    });
  } else {
    res.status(404).json({ error: "Receipt not found." });
  }
};