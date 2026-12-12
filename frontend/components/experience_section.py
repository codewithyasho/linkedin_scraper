"""Experience timeline component."""

import html
from typing import Any

import streamlit as st


def render_experience_section(experiences: list[dict[str, Any]]) -> None:
    """Render work and contributor experience cards."""
    st.subheader(f"Experience ({len(experiences)})")
    if not experiences:
        st.info("No experience entries found on this profile.")
        return

    for exp in experiences:
        company = exp.get("company_name") or "Company"
        position = exp.get("position") or "Role"
        logo_url = exp.get("company_logo_url")
        company_url = exp.get("company_linkedin_url")

        logo_html = (
            f'<img class="item-logo" src="{html.escape(logo_url)}" alt="{html.escape(company)}" '
            f'onerror="this.style.display=\'none\'">'
            if logo_url
            else f'<div class="item-logo-placeholder">{html.escape(company[:1].upper())}</div>'
        )

        company_html = (
            f'<a href="{html.escape(company_url)}" target="_blank" rel="noopener noreferrer" '
            f'style="text-decoration:none;color:#3b82f6;">{html.escape(company)} ↗</a>'
            if company_url
            else html.escape(company)
        )

        tags = [
            t
            for t in (
                exp.get("employment_type"),
                exp.get("workplace_type"),
                exp.get("location"),
            )
            if t
        ]
        date_range = " – ".join(
            d for d in (exp.get("start_date"), exp.get("end_date")) if d
        )
        duration = exp.get("duration")
        date_parts = [p for p in (date_range, duration) if p]
        meta_line = " · ".join(date_parts + tags)

        desc = exp.get("description")
        desc_html = (
            f'<div class="item-desc">{html.escape(desc)}</div>' if desc else ""
        )

        role_skills = exp.get("skills") or []
        skills_html = (
            '<div style="margin-top:0.55rem;">'
            + "".join(
                f'<span class="skill-pill">{html.escape(s)}</span>'
                for s in role_skills
            )
            + "</div>"
            if role_skills
            else ""
        )

        st.markdown(
            f"""
            <div class="section-card">
                <div class="item-header">
                    {logo_html}
                    <div style="flex:1;">
                        <div class="item-title">{html.escape(position)}</div>
                        <div class="item-subtitle">{company_html}</div>
                        <div class="item-dates">{html.escape(meta_line)}</div>
                        {desc_html}
                        {skills_html}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
