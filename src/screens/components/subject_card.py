from html import escape

import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    metrics = "".join(
        f"<li><strong>{escape(str(value))}</strong> {escape(label)}</li>"
        for _, label, value in (stats or [])
    )
    st.html(f"""
        <article class="course-card">
            <h3>{escape(str(name))}</h3>
            <p><strong>{escape(str(code))}</strong> &middot; Section {escape(str(section))}</p>
            {f'<ul class="course-metrics">{metrics}</ul>' if metrics else ''}
        </article>
    """)
    if footer_callback:
        footer_callback()
