import streamlit as st

from src.screens.components.header import LOGO
from src.screens.ui.base_layout import campus_photo


def home_screen():
    st.html(f"""
        <style>
            .stApp:has(.st-key-campus_welcome) {{
                --welcome-photo: url("{campus_photo("campus-evening.jpg")}");
            }}
        </style>
    """)
    with st.container(key="campus_welcome"):
        with st.container(key="welcome_intro", horizontal=True, vertical_alignment="center"):
            st.image(str(LOGO), width=72)
            st.markdown("**Birla Institute of Technology, Mesra**\n\n# Attendance AI")

        students, teachers = st.columns(2, gap="medium")
        for column, role, icon, description in (
            (students, "Student", "school", "Enroll in subjects and check your classroom attendance."),
            (teachers, "Teacher", "co_present", "Take attendance, manage subjects and review class records."),
        ):
            slug = role.lower()
            with column, st.container(key=f"hero_{slug}"):
                st.html(f'<span class="portal-watermark" aria-hidden="true">{role}</span>')
                st.subheader(f"{role} Portal")
                st.write(description)
                if st.button(
                    f"Open {role} Portal",
                    icon=f":material/{icon}:",
                    width="stretch",
                ):
                    st.session_state.login_type = slug
                    st.rerun()
