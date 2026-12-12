"""Searchable and filterable skills explorer component."""

import html
from typing import Any

import streamlit as st


def render_skills_section(profile: dict[str, Any]) -> None:
    """Render top skills and the full searchable skills list."""
    top_skills: list[str] = profile.get("top_skills") or []
    skills: list[dict[str, Any]] = profile.get("skills") or []

    if top_skills:
        st.subheader(f"Top Featured Skills ({len(top_skills)})")
        pills = "".join(
            f'<span class="skill-pill skill-pill-top">★ {html.escape(s)}</span>'
            for s in top_skills
        )
        st.markdown(f'<div class="section-card">{pills}</div>', unsafe_allow_html=True)

    st.subheader(f"All Skills ({len(skills)})")
    if not skills:
        st.info("No skills listed on this profile.")
        return

    col_search, col_filter = st.columns([2, 1])
    with col_search:
        query = st.text_input(
            "Filter skills",
            placeholder="Search by skill name or associated credential/role...",
            key="skills_search_query",
        ).strip().lower()
    with col_filter:
        mode = st.selectbox(
            "Show",
            options=["All skills", "With linked roles/certs only"],
            key="skills_filter_mode",
        )

    filtered: list[dict[str, Any]] = []
    for item in skills:
        name = item.get("name") or ""
        positions = item.get("positions") or []
        if mode == "With linked roles/certs only" and not positions:
            continue
        if query:
            haystack = f"{name} {' '.join(positions)}".lower()
            if query not in haystack:
                continue
        filtered.append(item)

    if not filtered:
        st.warning("No skills match your current filter.")
        return

    with_links = [s for s in filtered if s.get("positions")]
    plain_skills = [s for s in filtered if not s.get("positions")]

    if with_links:
        st.markdown("**Skills linked to Roles & Certifications**")
        for skill in with_links:
            positions_html = "".join(
                f'<div style="font-size:0.84rem;opacity:0.8;margin-top:0.2rem;">• {html.escape(pos)}</div>'
                for pos in (skill.get("positions") or [])
            )
            st.markdown(
                f"""
                <div class="section-card" style="padding:0.85rem 1.1rem;">
                    <div class="item-title" style="font-size:0.98rem;">{html.escape(skill["name"])}</div>
                    {positions_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

    if plain_skills:
        st.markdown("**Additional Skills**")
        pills_html = "".join(
            f'<span class="skill-pill">{html.escape(s["name"])}</span>'
            for s in plain_skills
        )
        st.markdown(
            f'<div class="section-card">{pills_html}</div>',
            unsafe_allow_html=True,
        )
