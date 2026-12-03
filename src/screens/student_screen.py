import streamlit as st


from src.screens.components.header import header_dashboard
from PIL import Image, ImageOps
import numpy as np
from src.screens.pipelines.face_pipeline import predict_attendance, get_face_embeddings, train_classifier
from src.screens.pipelines.voice_pipeline import get_voice_embedding
from src.screens.database.db import get_all_students, create_student, get_student_subjects, get_student_attendance, unenroll_student_to_subject
import time

from src.screens.components.dialog_enroll import enroll_dialog
from src.screens.components.subject_card import subject_card

def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data['student_id']
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        st.subheader(f"""Welcome, {student_data['name']} """)
        if st.button("Logout", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['is_logged_in'] = False
            del st.session_state.student_data 
            st.rerun()


    st.space()

    c1, c2 =st.columns(2)
    with c1:
        st.header('Your Enrolled Subjects')
    with c2:
        if st.button('Enroll in Subject', type='primary', width='stretch'):
            enroll_dialog()


    st.divider()


    with st.spinner('Loading your enrolled subjects..'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {}

    for log in logs:
        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {"total":0, "attended": 0}

        stats_map[sid]['total'] +=1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1


    # Older enrollment records may list the same course more than once.
    courses = {row["subjects"]["subject_id"]: row["subjects"] for row in subjects}
    if not courses:
        st.info("You have no enrolled subjects yet. Use Enroll in Subject to add one.")
        return

    query = st.text_input("Find an enrolled subject", placeholder="Search by name, code or section")
    search = query.strip().casefold()
    visible_courses = [
        course for course in courses.values()
        if any(search in str(course[field]).casefold() for field in ("name", "subject_code", "section"))
    ]
    if not visible_courses:
        st.info("No enrolled subjects match your search.")
        return

    cols = st.columns(2)
    for i, sub in enumerate(visible_courses):
        sid = sub['subject_id']


        stats = stats_map.get(sid,{"total":0, "attended": 0} )
        def unenroll_button():
                if st.button("Unenroll from this course", key=f"unenroll_{student_id}_{sid}", type='tertiary', width='stretch', icon=':material/delete_forever:'):
                    unenroll_student_to_subject(student_id, sid)
                    st.toast(f'Unenrolled from {sub['name']} successfully!')
                    st.rerun()

        with cols[i % 2]:

            subject_card(
                name = sub['name'],
                code =sub['subject_code'],
                section = sub['section'],
                stats = [
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button
            )


def student_screen():




    if "student_data" in st.session_state:
        student_dashboard()
        return
    
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        if st.button("", icon=":material/arrow_back:", help="Back to home", key="loginbackbtn"):
            st.session_state['login_type'] = None
            st.rerun()

    with st.container(border=True, key="access_panel"):
        st.subheader("Face sign-in")
    
        show_registration = False
        photo_source = st.camera_input("Position your face in the center")

        if photo_source:
            with Image.open(photo_source) as photo:
                img = np.array(ImageOps.exif_transpose(photo).convert("RGB"))

            with st.spinner('AI is scanning..'):
                detected, all_ids, num_faces = predict_attendance(img)

                if num_faces == 0:
                    st.warning("No face detected. Clear the photo and retake it facing the camera, with light on your face. Move closer so your whole face fills more of the frame.")
                elif num_faces >1:
                    st.warning('Multiple faces found')
                else:
                    if detected:
                        student_id = list(detected.keys())[0]
                        all_students = get_all_students()
                        student = next((s for s in all_students if s['student_id']==student_id), None)

                        if student:
                            st.session_state.is_logged_in = True
                            st.session_state.user_role = 'student'
                            st.session_state.student_data = student
                            st.toast(f'Welcome Back {student['name']}')
                            time.sleep(1)
                            st.rerun()
                    else:
                        st.info('Face not recognized! You might be a new student!')
                        show_registration = True
        if show_registration:
            with st.container(border=True):
                st.header('Register new Profile')
                new_name = st.text_input("Enter your name", placeholder='E.g. Hamza Rizvi')

                st.subheader('Optional : Voice Enrollment')
                st.info("Enroll your for voice only attendance")


                audio_data = None

                try:
                    audio_data = st.audio_input('Record a short phrase like I am present, My name is Akash.')
                except Exception:
                    st.error('Audio Data failed!')

                if st.button('Create Account', type='primary'):
                    if new_name:
                        with st.spinner('Creating profile..'):
                            encodings= get_face_embeddings(img)
                            if encodings:
                                face_emb = encodings[0].tolist()

                                voice_emb = None
                                if audio_data:
                                    voice_emb = get_voice_embedding(audio_data.read())

                                response_data = create_student(new_name, face_embedding=face_emb, voice_embedding=voice_emb)

                                if response_data:
                                    train_classifier()
                                    st.session_state.is_logged_in = True
                                    st.session_state.user_role = 'student'
                                    st.session_state.student_data = response_data[0]
                                    st.toast(f'Profile Created! Hi {new_name}!')
                                    time.sleep(1)
                                    st.rerun()
                            else:
                                st.error('Couldnt capture your facial features for registration')

                    else:
                        st.warning('Please enter your name!')


