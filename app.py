import streamlit as st

from src.screens.attendance_home import home_screen
from src.screens.teacher_portal import teacher_screen
from src.screens.student_portal import student_screen


from src.screens.components.header import LOGO, masthead
from src.screens.ui.base_layout import campus_photo, style_base_layout


def main():
    st.set_page_config(
        page_title='Automated AI Attendance System',
        layout='wide',
        page_icon=str(LOGO)
    )
    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    style_base_layout()
    if st.session_state.login_type in ('teacher', 'student'):
        texture = campus_photo("portal-paper.jpg")
        st.html(f'<style>.stApp {{ --portal-texture: url("{texture}"); }}</style>')
        masthead()
    else:
        texture = campus_photo("home-watercolor.jpg")
        st.html(f'<style>.stApp {{ --home-texture: url("{texture}"); }}</style>')
    match st.session_state['login_type']:
        case 'teacher':
            teacher_screen()

        case 'student':
            student_screen()

        case None:
            home_screen()



main()
