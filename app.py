import streamlit as st

from src.screens.welcome_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen 


from src.screens.components.header import LOGO, masthead
from src.screens.components.footer import creator_credit
from src.screens.ui.base_layout import style_base_layout, style_portal_background


def main():
    st.set_page_config(
        page_title='BIT Mesra Attendance AI',
        layout='wide',
        page_icon=str(LOGO)
    )
    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    style_base_layout()
    if st.session_state.login_type in ('teacher', 'student'):
        style_portal_background()
        masthead()
    match st.session_state['login_type']:
        case 'teacher':
            teacher_screen()

        case 'student':
            student_screen()
        
        case None:
            home_screen()

    creator_credit()


main()
