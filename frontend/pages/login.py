import streamlit as st
from utils.auth import login

def render():
    col_back, _ = st.columns([2, 8])
    with col_back:
        st.markdown('<div class="secondary-btn-container">', unsafe_allow_html=True)
        if st.button("← Back to Home", key="login_back_home_btn"):
            st.session_state.page = "home"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style='margin-bottom: 0.2rem; color: var(--navy); font-size: 2.2rem;'>🔐 Portal Secure Access</h2>
        <p style='color: var(--text-muted); font-size: 1rem;'>Select your access portal below to continue</p>
    </div>
    """, unsafe_allow_html=True)

    # Wrap form in a neat card layout
    _, center_col, _ = st.columns([1, 2, 1])

    with center_col:
        with st.container(border=True):
            role = st.selectbox(
                "Access Type",
                ["Citizen Portal", "Official / Employee Portal"],
                key="login_role_select"
            )
            
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

            if role == "Citizen Portal":
                st.markdown("""
                <div style="background-color: #E8F5E9; padding: 1rem; border-radius: 8px; margin-bottom: 1.5rem; border: 1px solid #A5D6A7; border-left: 4px solid var(--india-green);">
                    <p style="color: var(--text-body); font-size: 0.95rem; line-height: 1.5; margin: 0;">
                    📢 Public portal for citizens to register issues, upload image attachments, and track department resolution.
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("Continue to Citizen Portal →", use_container_width=True, key="citizen_continue_btn"):
                    st.session_state.page = "user"
                    st.rerun()

            else:  # Official / Employee Portal
                st.markdown("<h4 style='color: var(--text-dark); margin-bottom: 1rem;'>Enter Credentials</h4>", unsafe_allow_html=True)
                
                email = st.text_input(
                    "Email Address",
                    placeholder="employee@loksevaai.gov",
                    key="login_email_input"
                )
                
                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="••••••••",
                    key="login_password_input"
                )
                
                st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
                
                login_btn = st.button("Access Dashboard", use_container_width=True, key="official_login_btn")
                
                if login_btn:
                    if not email or not password:
                        st.error("Please fill in both email and password fields.")
                    else:
                        ok, official_role = login(email, password)
                        if ok:
                            st.success("Authorized! Directing to dashboard...")
                            if official_role == "admin":
                                st.session_state.page = "admin"
                            elif official_role == "manager":
                                st.session_state.page = "manager"
                            st.rerun()
                        else:
                            st.error("Invalid employee credentials. Please check spelling or contact IT.")

    # Demo credentials notice in a formal footer
    st.markdown("""
    <div style="margin-top: 40px; text-align: center;">
        <div style="display: inline-block; background-color: var(--bg-card); border: 1.5px dashed var(--saffron); border-radius: 8px; padding: 1rem 2rem; max-width: 480px;">
            <p style="margin: 0; font-size: 0.85rem; font-weight: 600; color: var(--india-green);">Demo Access Accounts:</p>
            <p style="margin: 0.3rem 0 0; font-size: 0.85rem; color: var(--text-body);">
                <strong>Administrator:</strong> admin@loksevaai.gov / admin123<br>
                <strong>Manager:</strong> manager@loksevaai.gov / manager123
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)