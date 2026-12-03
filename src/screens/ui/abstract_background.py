import streamlit as st

from src.screens.ui.base_layout import campus_photo


def style_abstract_background():
    photo = campus_photo("abstract-background.jpg")
    st.html(f'<style>.stApp {{ --attendance-texture: url("{photo}"); }}</style>')
