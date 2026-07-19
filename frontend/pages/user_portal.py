import streamlit as st
import requests

API_URL = "http://localhost:3000"

from utils.data import classify_complaint, DEPARTMENTS

def render():
    col_back, col_space, col_track = st.columns([2, 5, 2.5])

    with col_back:
        st.markdown('<div class="secondary-btn-container">', unsafe_allow_html=True)
        if st.button("← Back to Home", key="portal_back_home_btn"):
            st.session_state.page = "home"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col_track:
        st.markdown('<div class="track-btn-container">', unsafe_allow_html=True)
        if st.button("🔍 Track Complaint", key="track_complaint_top", use_container_width=True):
            st.session_state.page = "track"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="hero-wrap">
        <div class="hero-tag"><i class="fa-solid fa-file-invoice" style="color: #38bdf8; margin-right: 6px;"></i> Citizen Portal</div>
        <div class="hero-title">File a <span>Grievance</span></div>
        <p class="hero-sub">
        Submit your civic issue below. Our artificial intelligence system will automatically categorize and route your complaint to the appropriate department.
        </p>
    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([3, 2], gap="large")

    with left:
        st.markdown("<h3 style='color: var(--primary-blue); margin-bottom: 1rem;'>Complaint Registration Form</h3>", unsafe_allow_html=True)
        
        name = st.text_input("Full Name *", placeholder="Enter your full name", key="portal_name_input")
        phone = st.text_input("Mobile Number *", placeholder="10-digit mobile number", key="portal_phone_input")
        location = st.text_input("Location / Landmark / Area *", placeholder="e.g. Sector 4, near Main Market Station", key="portal_location_input")

        complaint_text = st.text_area(
            "Grievance Description *",
            placeholder="Please describe the issue in detail. E.g., The street light has been broken for 3 days near the school gate...",
            height=150,
            key="portal_text_input"
        )

        uploaded_image = st.file_uploader(
            "Attach Image Evidence (Optional, max 200MB)",
            type=["jpg", "jpeg", "png"],
            key="portal_image_uploader"
        )

        if uploaded_image:
            st.image(uploaded_image, width=280, caption="Preview of attached evidence")

        predicted_dept = None
        if complaint_text and len(complaint_text.strip()) > 10:
            predicted_dept = classify_complaint(complaint_text)
            st.markdown(f"""
            <div style="background-color: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 8px; padding: 0.8rem 1.2rem; margin-top: 1rem; color: #166534; font-size: 0.95rem;">
                🤖 <strong>AI Predicted Department:</strong> {predicted_dept}
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
        st.markdown('<div class="submit-btn-container">', unsafe_allow_html=True)
        submit = st.button("Submit Complaint →", use_container_width=True, key="portal_submit_btn")
        st.markdown('</div>', unsafe_allow_html=True)

        if submit:
            if not name or not phone or not location or not complaint_text:
                st.error("Please fill in all the required fields indicated with *.")
                return

            files = {}
            if uploaded_image:
                files = {"image": (uploaded_image.name, uploaded_image.getvalue(), uploaded_image.type)}

            try:
                response = requests.post(
                    f"{API_URL}/complaints",
                    data={"complaint": complaint_text},
                    files=files
                )

                if response.status_code == 201:
                    data = response.json()
                    c = data["data"]
                    st.session_state["last_complaint"] = c

                    st.success("✅ Complaint Submitted Successfully!")
                    st.markdown("---")
                    
                    st.markdown(f"""
                    <div class="lk-card" style="border-left: 5px solid var(--secondary-gold);">
                        <p style="margin: 0; font-size: 1rem; color: var(--text-dark);"><strong>Complaint Registered Successfully</strong></p>
                        <p style="margin: 0.5rem 0; font-size: 1.1rem; color: var(--secondary-gold);">
                            Complaint ID: <span class="complaint-id">{c.get("tracking_id", c["id"])}</span>
                        </p>
                        <p style="margin: 0; font-size: 0.95rem; color: var(--text-body);">
                            <strong>Assigned Department:</strong> {c["department"]}<br>
                            <strong>Status:</strong> 🟡 Pending Approval / Action
                        </p>
                    </div>
                    """, unsafe_allow_html=True)

                    if "tracking_id" in c:
                        try:
                            receipt_res = requests.get(f"{API_URL}/complaints/{c['tracking_id']}/receipt")
                            if receipt_res.status_code == 200:
                                st.download_button(
                                    label="📄 Download Acknowledgement Receipt",
                                    data=receipt_res.content,
                                    file_name=f"{c['tracking_id']}.pdf",
                                    mime="application/pdf",
                                    use_container_width=True
                                )
                        except Exception:
                            pass

                    colA, colB = st.columns(2)
                    with colA:
                        st.markdown('<div class="track-btn-container">', unsafe_allow_html=True)
                        if st.button("🔎 Track Complaint Status", key="track_complaint_bottom", use_container_width=True):
                            st.session_state.page = "track"
                            st.rerun()
                        st.markdown('</div>', unsafe_allow_html=True)
                    with colB:
                        st.markdown('<div class="secondary-btn-container">', unsafe_allow_html=True)
                        if st.button("➕ File Another Grievance", key="submit_another_complaint", use_container_width=True):
                            st.rerun()
                        st.markdown('</div>', unsafe_allow_html=True)

                elif response.status_code == 409:
                    res_data = response.json()
                    st.markdown(f"""
                    <div style="background-color: #fff1f2; border: 1px solid #fecdd3; border-radius: 8px; padding: 1rem; color: #9f1239; margin-top: 1rem; font-size: 0.95rem;">
                        <strong>⚠️ Duplicate Complaint Blocked:</strong> A highly similar active complaint already exists under ID <strong>{res_data.get('duplicate_id')}</strong>.
                    </div>
                    <div style="background-color: #fffbeb; border: 1px solid #fef3c7; border-radius: 8px; padding: 1rem; color: #b45309; margin-top: 0.5rem; font-size: 0.95rem;">
                        <strong>Existing Complaint Text:</strong> "{res_data.get('duplicate_text')}"
                    </div>
                    """, unsafe_allow_html=True)

                else:
                    st.error(f"Server Error ({response.status_code}): {response.text}")

            except Exception as e:
                st.error(f"Failed to connect to the backend server: {e}")

    with right:
        st.markdown("""
        <div class="lk-card">
            <h4 style="color: var(--primary-blue); margin-bottom: 0.8rem; font-size: 1.2rem;">📝 Guidelines for Citizens</h4>
            <ul style="margin: 0; padding-left: 1.2rem; color: var(--text-body); font-size: 0.92rem; line-height: 1.7;">
                <li>Identify the exact street name, landmark, or crossroad.</li>
                <li>Write details in clear English or Devanagari.</li>
                <li>An image attachment of the issue accelerates validation.</li>
                <li>Please submit only one issue per complaint form.</li>
                <li>Keep your unique <strong>Complaint ID</strong> for checking progress.</li>
            </ul>
        </div>
        
        <div class="lk-card" style="margin-top: 1.5rem;">
            <h4 style="color: var(--primary-blue); margin-bottom: 0.8rem; font-size: 1.2rem;">🏛 Supported Departments</h4>
            <ul style="margin: 0; padding-left: 1.2rem; color: var(--text-body); font-size: 0.92rem; line-height: 1.7;">
        """, unsafe_allow_html=True)
        
        for dept in DEPARTMENTS:
            st.markdown(f"<li style='color: var(--text-body); font-size: 0.9rem;'>{dept}</li>", unsafe_allow_html=True)
            
        st.markdown("""
            </ul>
        </div>
        """, unsafe_allow_html=True)