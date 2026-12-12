"""Overview tab: About, Top Skills, Open-to-Work card, Emails, Languages."""

import html
from typing import Any

import streamlit as st


def render_overview_section(profile: dict[str, Any]) -> None:
    """Render the Overview tab contents."""
    left_col, right_col = st.columns([2, 1], gap="large")

    with left_col:
        st.subheader("About")
        about = profile.get("about")
        if about:
            st.markdown(
                f'<div class="section-card"><div class="item-desc" style="margin-top:0;">'
                f"{html.escape(about)}</div></div>",
                unsafe_allow_html=True,
            )
        else:
            st.info("No 'About' summary provided on this profile.")

        top_skills = profile.get("top_skills") or []
        if top_skills:
            st.subheader("Top Skills")
            pills_html = "".join(
                f'<span class="skill-pill skill-pill-top">★ {html.escape(skill)}</span>'
                for skill in top_skills
            )
            st.markdown(
                f'<div class="section-card">{pills_html}</div>',
                unsafe_allow_html=True,
            )

        # Quick highlights for latest experience & education
        experiences = profile.get("experience") or []
        if experiences:
            latest = experiences[0]
            st.subheader("Latest Role")
            st.markdown(
                f"""
                <div class="section-card">
                    <div class="item-title">{html.escape(latest.get("position") or "Role")}</div>
                    <div class="item-subtitle">{html.escape(latest.get("company_name") or "")}</div>
                    <div class="item-dates">{html.escape(" · ".join(p for p in [latest.get("start_date"), latest.get("end_date"), latest.get("duration")] if p))}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with right_col:
        otw = profile.get("open_to_work_card")
        if otw:
            st.subheader("Open to Work")
            locations = ", ".join(otw.get("locations") or [])
            workplace = ", ".join(otw.get("workplace_types") or [])
            st.markdown(
                f"""
                <div class="section-card">
                    <div><strong>Visibility:</strong> {html.escape(otw.get("visibility") or "—")}</div>
                    <div style="margin-top:0.35rem;"><strong>Locations:</strong> {html.escape(locations or "—")}</div>
                    <div style="margin-top:0.35rem;"><strong>Workplace:</strong> {html.escape(workplace or "—")}</div>
                    <div class="item-dates" style="margin-top:0.5rem;">{html.escape(otw.get("description") or "")}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        emails = profile.get("emails") or []
        st.subheader("Contact & Emails")
        if emails:
            email_lines = "".join(
                f"<div>📧 <code>{html.escape(email)}</code></div>" for email in emails
            )
            st.markdown(
                f'<div class="section-card">{email_lines}</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<div class="section-card" style="opacity:0.78;">No emails returned. '
                'Use <em>Profile details + email</em> mode if you need email enrichment.</div>',
                unsafe_allow_html=True,
            )

        languages = profile.get("languages") or []
        if languages:
            st.subheader("Languages")
            lang_html = "".join(
                f'<div style="margin-bottom:0.4rem;"><strong>{html.escape(lang.get("name") or "")}</strong>'
                f'{" — <span style=\'opacity:0.75;\'>" + html.escape(lang["proficiency"]) + "</span>" if lang.get("proficiency") else ""}'
                f"</div>"
                for lang in languages
            )
            st.markdown(
                f'<div class="section-card">{lang_html}</div>',
                unsafe_allow_html=True,
            )
