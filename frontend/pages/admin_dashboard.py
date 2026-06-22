import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://localhost:3000"

def render():
    col1, col2 = st.columns([8, 2])

    with col1:
        st.markdown('<div class="secondary-btn-container">', unsafe_allow_html=True)
        if st.button("← Back to User Page", key="admin_back_user_btn"):
            st.session_state.page = "user"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="secondary-btn-container">', unsafe_allow_html=True)
        if st.button("Logout", key="admin_logout_btn", use_container_width=True):
            st.session_state.user = None
            st.session_state.page = "home"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<h2 style='color: var(--primary-blue); margin-bottom: 1.5rem;'>🏛 Administrative Grievance Console</h2>", unsafe_allow_html=True)

    try:
        response = requests.get(f"{API_URL}/complaints")
        if response.status_code == 200:
            complaints = response.json()
        else:
            st.error("Failed to load complaints from database.")
            return
    except Exception as e:
        st.error(f"Backend connection failed: {e}")
        return

    if not complaints:
        st.warning("No complaint records located in the system database.")
        return

    df = pd.DataFrame(complaints)

    # ── CUSTOM HTML METRICS OVERLAY ──
    colA, colB, colC, colD = st.columns(4)
    with colA:
        st.markdown(f'<div class="stat-tile"><div class="num">{len(df)}</div><div class="lbl">Total Complaints</div></div>', unsafe_allow_html=True)
    with colB:
        st.markdown(f'<div class="stat-tile"><div class="num">{len(df[df["status"]=="pending"])}</div><div class="lbl">Pending Action</div></div>', unsafe_allow_html=True)
    with colC:
        st.markdown(f'<div class="stat-tile"><div class="num">{len(df[df["status"]=="in progress"])}</div><div class="lbl">In Progress</div></div>', unsafe_allow_html=True)
    with colD:
        st.markdown(f'<div class="stat-tile"><div class="num">{len(df[df["status"]=="resolved"])}</div><div class="lbl">Resolved</div></div>', unsafe_allow_html=True)

    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)

    # ── FILTERED DATAFRAME VIEW ──
    st.markdown("<h3 style='color: var(--text-dark); font-size: 1.4rem; margin-bottom: 0.8rem;'>All Grievances Records</h3>", unsafe_allow_html=True)
    
    # Select specific columns to look official and professional
    display_df = df.copy()
    if "image_path" in display_df.columns:
        # Hide image path from the main table grid for clean aesthetics
        display_df = display_df.drop(columns=["image_path"])

    st.dataframe(display_df, use_container_width=True)

    st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

    # ── CHARTS OVERHAUL ──
    st.markdown("<h3 style='color: var(--text-dark); font-size: 1.4rem; margin-bottom: 0.8rem;'>Analytics & Visualizations</h3>", unsafe_allow_html=True)
    
    department_filter = st.selectbox(
        "Filter Analytics by Department",
        [
            "All",
            "Road & Traffic management Department",
            "Solid Waste Management",
            "Electric Department",
            "Water Supply Department",
            "Sewage & Drainage Department",
            "Encroachment Department"
        ],
        key="admin_dept_filter"
    )

    filtered_df = df[df["department"] == department_filter] if department_filter != "All" else df

    chart_col1, chart_col2 = st.columns(2, gap="large")
    color_palette = ["#1e3a8a", "#0284c7", "#b45309", "#16a34a", "#dc2626", "#64748b"]

    with chart_col1:
        if not filtered_df.empty:
            dept_chart = px.pie(
                filtered_df,
                names="department",
                title="Grievance Department Distribution",
                color_discrete_sequence=color_palette
            )
            dept_chart.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font_color='#334155',
                title_font_family="Outfit",
                title_font_color="#0f172a",
                title_font_size=16
            )
            st.plotly_chart(dept_chart, use_container_width=True)
        else:
            st.info("No distribution records for selected filter.")

    with chart_col2:
        if not filtered_df.empty:
            status_chart = px.bar(
                filtered_df,
                x="status",
                title="Grievance Status Breakdown",
                color="status",
                color_discrete_sequence=color_palette
            )
            status_chart.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font_color='#334155',
                title_font_family="Outfit",
                title_font_color="#0f172a",
                title_font_size=16,
                showlegend=False
            )
            st.plotly_chart(status_chart, use_container_width=True)
        else:
            st.info("No status records for selected filter.")

    st.markdown("<div style='height: 25px;'></div>", unsafe_allow_html=True)

    # ── DETAILED VIEW & ACTION ──
    st.markdown("<h3 style='color: var(--text-dark); font-size: 1.4rem; margin-bottom: 0.8rem;'>View / Update Grievance Details</h3>", unsafe_allow_html=True)

    complaint_ids = filtered_df["id"].tolist() if not filtered_df.empty else []
    
    if not complaint_ids:
        st.info("No complaints match the filter to view details.")
        return

    selected_id = st.selectbox("Select Grievance Reference ID", complaint_ids, key="admin_select_cid")

    if selected_id:
        selected_row = filtered_df[filtered_df["id"] == selected_id].iloc[0]
        
        st.markdown(f"""
        <div class="lk-card" style="border-left: 5px solid var(--primary-blue);">
            <h4 style="margin: 0; color: var(--primary-blue); font-size: 1.15rem;">Grievance ID Reference: #{selected_id}</h4>
            <p style="margin: 0.8rem 0; font-size: 0.98rem; line-height: 1.6; color: var(--text-body); background-color: var(--bg-main); padding: 1rem; border-radius: 6px; border: 1.5px solid var(--border-color);">
                <strong>Citizen Description:</strong> "{selected_row['complaint_text']}"
            </p>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; font-size: 0.92rem; color: var(--text-body);">
                <div>
                    <strong>Category Tag:</strong> {selected_row.get('category', 'N/A').upper()}<br>
                    <strong>Priority:</strong> {selected_row.get('priority', 'N/A').upper()}
                </div>
                <div>
                    <strong>Assigned Department:</strong> {selected_row.get('department', 'N/A')}<br>
                    <strong>SLA Resolution Deadline:</strong> {selected_row.get('deadline', 'N/A')}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
            
        image_path = selected_row.get("image_path")
        if pd.notna(image_path) and image_path:
            st.image(f"{API_URL}/{image_path}", caption=f"Attachment Evidence for ID: {selected_id}", width=400)
        else:
            st.markdown("""
            <div style="background-color: var(--bg-card); border: 1.5px dashed var(--border-color); padding: 0.8rem; border-radius: 8px; font-size: 0.9rem; color: var(--text-muted); text-align: center; margin-bottom: 1.5rem;">
                📷 No photo evidence was uploaded with this complaint.
            </div>
            """, unsafe_allow_html=True)

        # Update action nested in the same block
        st.markdown("<h4 style='color: var(--text-dark); margin-top: 1rem; margin-bottom: 0.5rem;'>Update Resolution Status</h4>", unsafe_allow_html=True)
        
        current_status = selected_row.get("status", "pending")
        status_options = ["pending", "in progress", "resolved"]
        default_index = status_options.index(current_status) if current_status in status_options else 0
        
        new_status = st.selectbox(
            "Target Status",
            status_options,
            index=default_index,
            key="admin_update_status_select"
        )

        if st.button("Apply Status Modification", key="admin_update_status_btn"):
            try:
                response = requests.put(
                    f"{API_URL}/complaints/{selected_id}",
                    json={"status": new_status}
                )

                if response.status_code == 200:
                    st.success("Grievance status modified successfully!")
                    st.rerun()
                else:
                    st.error("Failed to commit status change to backend.")
            except Exception as e:
                st.error(f"Grievance database update error: {e}")