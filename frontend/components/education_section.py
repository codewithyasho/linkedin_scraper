"""Education timeline component."""

import html
from typing import Any

import streamlit as st


def render_education_section(education_list: list[dict[str, Any]]) -> None:
    """Render academic education cards."""
    st.subheader(f"Education ({len(education_list)})")
    if not education_list:
        st.info("No education entries found on this profile.")
        return

    for edu in education_list:
        school = edu.get("school_name") or "Institution"
        logo_url = edu.get("school_logo_url")
        school_url = edu.get("school_linkedin_url")

        logo_html = (
            f'<img class="item-logo" src="{html.escape(logo_url)}" alt="{html.escape(school)}" '
            f'onerror="this.style.display=\'none\'">'
            if logo_url
            else f'<div class="item-logo-placeholder">🎓</div>'
        )

        school_html = (
            f'<a href="{html.escape(school_url)}" target="_blank" rel="noopener noreferrer" '
            f'style="text-decoration:none;color:#3b82f6;">{html.escape(school)} ↗</a>'
            if school_url
            else html.escape(school)
        )

        degree_line = " · ".join(
            p for p in (edu.get("degree"), edu.get("field_of_study")) if p
        )
        period = edu.get("period") or " – ".join(
            d for d in (edu.get("start_date"), edu.get("end_date")) if d
        )
        grade_html = (
            f'<div style="font-size:0.86rem;margin-top:0.25rem;"><strong>Grade:</strong> {html.escape(edu["grade"])}</div>'
            if edu.get("grade")
            else ""
        )
        insights_html = (
            f'<div style="font-size:0.86rem;opacity:0.85;margin-top:0.25rem;">{html.escape(edu["insights"])}</div>'
            if edu.get("insights")
            else ""
        )
        desc_html = (
            f'<div class="item-desc">{html.escape(edu["description"])}</div>'
            if edu.get("description")
            else ""
        )

        st.markdown(
            f"""
            <div class="section-card">
                <div class="item-header">
                    {logo_html}
                    <div style="flex:1;">
                        <div class="item-title">{school_html}</div>
                        <div class="item-subtitle">{html.escape(degree_line)}</div>
                        <div class="item-dates">{html.escape(period)}</div>
                        {grade_html}
                        {insights_html}
                        {desc_html}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
