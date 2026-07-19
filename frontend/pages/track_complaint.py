import streamlit as st
import requests

API_URL = "http://localhost:3000"

def get_badge_class(status):
    return {
        "pending": "badge-pending",
        "in progress": "badge-progress",
        "resolved": "badge-resolved",
        "escalated": "badge-escalate"
    }.get(status, "badge-pending")

def render():
    col_back, _ = st.columns([2, 8])
    with col_back:
        st.markdown('<div class="secondary-btn-container">', unsafe_allow_html=True)
        if st.button("← Back to Home", key="track_back_home_btn"):
            if "tracked_id" in st.session_state:
                st.session_state.tracked_id = ""
            st.session_state.page = "home"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="hero-wrap">
        <div class="hero-tag"><i class="fa-solid fa-magnifying-glass-location" style="color: #38bdf8; margin-right: 6px;"></i> Track Status</div>
        <div class="hero-title">Grievance <span>Tracking</span></div>
        <p class="hero-sub">Enter your unique tracking ID to verify the status, department routing, and progress of your grievance.</p>
    </div>
    """, unsafe_allow_html=True)

    # Centralized Search Box UI
    _, center_col, _ = st.columns([1.2, 3, 1.2])
    with center_col:
        with st.container(border=True):
            st.markdown("""
            <div style="text-align: center; margin-bottom: 0.8rem;">
                <h4 style="margin: 0; color: var(--primary-blue); font-size: 1.15rem; font-weight: 700;">
                    <i class="fa-solid fa-magnifying-glass" style="margin-right: 6px;"></i> Locate Grievance Status
                </h4>
                <p style="margin: 0.2rem 0; font-size: 0.88rem; color: var(--text-muted);">
                    Enter the Complaint ID printed on your submission receipt
                </p>
            </div>
            """, unsafe_allow_html=True)

            cid = st.text_input("Complaint ID Reference", label_visibility="collapsed", placeholder="e.g. LSA-2026-000123", key="track_id_input")
            
            st.markdown("<div style='height: 5px;'></div>", unsafe_allow_html=True)
            st.markdown('<div class="track-btn-container">', unsafe_allow_html=True)
            search = st.button("Search Tracking ID →", use_container_width=True, key="track_complaint_search_btn")
            st.markdown('</div>', unsafe_allow_html=True)

    if "tracked_id" not in st.session_state:
        st.session_state.tracked_id = ""

    if search and cid:
        st.session_state.tracked_id = cid

    if st.session_state.tracked_id:
        target_id = st.session_state.tracked_id
        try:
            r = requests.get(f"{API_URL}/complaints/{target_id}")
            if r.status_code != 200:
                st.error("Grievance tracking ID not found. Please verify the ID number.")
                return
            data = r.json()
        except Exception as e:
            st.error(f"Unable to communicate with server: {e}")
            return

        st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)

        # ── INTERACTIVE TIMELINE / STEPPER ──
        status = data.get("status", "pending").lower()
        
        step1_cls = "completed"
        step2_cls = ""
        step3_cls = ""
        progress_width = "0%"

        if status == "pending":
            step2_cls = "active"
        elif status in ["in progress", "escalated"]:
            step2_cls = "completed"
            step3_cls = "active"
            progress_width = "50%"
        elif status == "resolved":
            step2_cls = "completed"
            step3_cls = "completed"
            progress_width = "100%"

        stepper_html = f"""<div class="stepper-wrapper">
<div class="stepper-progress" style="width: {progress_width};"></div>
<div class="stepper-item {step1_cls}">
<div class="step-counter"><i class="fa-solid fa-file-circle-check"></i></div>
<div class="step-name">Submitted</div>
</div>
<div class="stepper-item {step2_cls}">
<div class="step-counter"><i class="fa-solid fa-gears"></i></div>
<div class="step-name">Processing</div>
</div>
<div class="stepper-item {step3_cls}">
<div class="step-counter"><i class="fa-solid fa-circle-check"></i></div>
<div class="step-name">Resolved</div>
</div>
</div>"""

        st.markdown(stepper_html, unsafe_allow_html=True)
        st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)

        is_active_escalated = data.get("escalated", False) and data.get("status") != "resolved"

        # SLA Escalation Alert
        if is_active_escalated:
            st.markdown("""
            <div style="background-color: #fff1f2; border: 1px solid #fecdd3; border-radius: 8px; padding: 1rem; color: #9f1239; margin-bottom: 1.5rem; font-size: 0.95rem;">
                <i class="fa-solid fa-triangle-exclamation"></i> <strong>SLA Escalation Alert:</strong> This grievance has exceeded its target resolution deadline and has been flagged for prioritized departmental intervention.
            </div>
            """, unsafe_allow_html=True)

        if is_active_escalated:
            badge_cls = "badge-escalate"
            status_name = "ESCALATED (OVERDUE)"
        else:
            badge_cls = get_badge_class(data["status"])
            status_name = data["status"].upper()

        # Grievance Details layout
        det_col, img_col = st.columns([1.5, 1], gap="large")

        with det_col:
            st.markdown(f"""
            <div class="lk-card" style="border-left: 5px solid var(--primary-blue); height: 100%;">
                <h3 style="color: var(--primary-blue); font-size: 1.3rem; margin-top: 0; margin-bottom: 1rem;">Grievance Details</h3>
                <div style="background-color: var(--bg-main); padding: 1.2rem; border-radius: 8px; border: 1px solid var(--border-color); margin-bottom: 1.2rem;">
                    <p style="margin: 0 0 0.5rem; font-size: 1rem; color: var(--text-dark);">
                        <strong>Tracking ID:</strong> <span class="complaint-id" style="font-size: 1.4rem;">{data.get("tracking_id", "#" + str(data["id"]))}</span>
                    </p>
                    <p style="margin: 0.3rem 0; font-size: 0.92rem; color: var(--text-body); line-height: 1.6;">
                        <strong>Assigned Department:</strong> {data["department"]}<br>
                        <strong>Priority Level:</strong> {data["priority"].capitalize()}<br>
                        <strong>Current Status:</strong> <span class="badge {badge_cls}">{status_name}</span><br>
                        <strong>Resolution SLA Deadline:</strong> {data.get("deadline", "N/A")}
                    </p>
                </div>
                <h4 style="color: var(--text-dark); margin-bottom: 0.5rem; font-size: 1.05rem;">Citizen Description</h4>
                <p style="background-color: #ffffff; border: 1.5px solid var(--border-color); padding: 0.8rem 1rem; border-radius: 6px; color: var(--text-body); font-size: 0.92rem; margin: 0; line-height: 1.5;">
                    "{data["complaint_text"]}"
                </p>
            </div>
            """, unsafe_allow_html=True)

        with img_col:
            image_path = data.get("image_path")
            if image_path:
                st.markdown(f"""
                <div class="lk-card" style="text-align: center; height: 100%;">
                    <h4 style="color: var(--text-dark); margin-top: 0; margin-bottom: 0.8rem; font-size: 1.05rem;"><i class="fa-regular fa-image"></i> Attachment Evidence</h4>
                """, unsafe_allow_html=True)
                st.image(f"{API_URL}/{image_path}", caption=f"Evidence for ID: {data.get('tracking_id', data['id'])}", use_container_width=True)
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="lk-card" style="text-align: center; display: flex; flex-direction: column; justify-content: center; align-items: center; min-height: 250px; border-style: dashed !important; height: 100%;">
                    <i class="fa-regular fa-image" style="font-size: 3rem; color: var(--text-muted); margin-bottom: 1rem;"></i>
                    <p style="margin: 0; font-size: 0.9rem; color: var(--text-muted);">No photo evidence was attached with this complaint.</p>
                </div>
                """, unsafe_allow_html=True)