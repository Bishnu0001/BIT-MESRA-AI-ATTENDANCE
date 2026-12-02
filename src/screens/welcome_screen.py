import streamlit as st

from src.screens.components.header import LOGO
from src.screens.ui.base_layout import campus_photo


def home_screen():
    st.html(f"""
        <style>
            .stApp:has(.st-key-campus_welcome) {{
                --welcome-photo: url("{campus_photo("campus.jpg")}");
            }}
        </style>
    """)
    with st.container(key="campus_welcome"):
        intro, access = st.columns([1.45, 1], gap="medium", vertical_alignment="center")
        with intro, st.container(key="welcome_intro"):
            st.image(str(LOGO), width=80)
            st.markdown("**Birla Institute of Technology, Mesra**")
            st.title("Attendance AI")
            st.write("Record and review classroom attendance, and keep track of your subjects.")

        with access, st.container(key="welcome_access"):
            st.subheader("Choose your portal")
            for role, icon, description in (
                ("Student", "school", "Sign in with your face and check your attendance."),
                ("Teacher", "co_present", "Sign in to take attendance and review class records."),
            ):
                st.write(description)
                if st.button(
                    f"Open {role} Portal",
                    icon=f":material/{icon}:",
                    type="primary" if role == "Teacher" else "secondary",
                    width="stretch",
                ):
                    st.session_state.login_type = role.lower()
                    st.rerun()
