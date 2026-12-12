"""Projects, certifications, honors & awards, courses, publications, patents, and volunteering."""

import html
from typing import Any

import streamlit as st


def _render_projects(projects: list[dict[str, Any]]) -> None:
    st.subheader(f"Projects ({len(projects)})")
    if not projects:
        st.caption("No projects listed.")
        return

    for proj in projects:
        title = proj.get("title") or "Untitled Project"
        url = proj.get("url")
        title_html = (
            f'<a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer" '
            f'style="text-decoration:none;color:#3b82f6;">{html.escape(title)} ↗</a>'
            if url
            else html.escape(title)
        )
        date_parts = [
            p
            for p in (
                " – ".join(
                    d for d in (proj.get("start_date"), proj.get("end_date")) if d
                ),
                proj.get("duration"),
            )
            if p
        ]
        dates_html = (
            f'<div class="item-dates">{html.escape(" · ".join(date_parts))}</div>'
            if date_parts
            else ""
        )
        desc_html = (
            f'<div class="item-desc">{html.escape(proj["description"])}</div>'
            if proj.get("description")
            else ""
        )
        st.markdown(
            f"""
            <div class="section-card">
                <div class="item-title">{title_html}</div>
                {dates_html}
                {desc_html}
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_certifications(certs: list[dict[str, Any]]) -> None:
    st.subheader(f"Licenses & Certifications ({len(certs)})")
    if not certs:
        st.caption("No certifications listed.")
        return

    for cert in certs:
        title = cert.get("title") or "Certification"
        issuer = cert.get("issued_by") or ""
        issued_at = cert.get("issued_at") or ""
        cred_id = cert.get("credential_id")
        link = cert.get("link")
        logo_url = cert.get("issued_by_logo_url")

        logo_html = (
            f'<img class="item-logo" src="{html.escape(logo_url)}" alt="{html.escape(issuer)}" '
            f'onerror="this.style.display=\'none\'">'
            if logo_url
            else '<div class="item-logo-placeholder">📜</div>'
        )
        link_html = (
            f'<div style="margin-top:0.4rem;"><a href="{html.escape(link)}" target="_blank" '
            f'rel="noopener noreferrer" style="font-size:0.86rem;color:#3b82f6;text-decoration:none;">'
            f'View Credential ↗</a></div>'
            if link
            else ""
        )
        meta = " · ".join(p for p in (issuer, issued_at) if p)
        cred_html = (
            f'<div class="item-dates">Credential ID: {html.escape(cred_id)}</div>'
            if cred_id
            else ""
        )

        st.markdown(
            f"""
            <div class="section-card">
                <div class="item-header">
                    {logo_html}
                    <div style="flex:1;">
                        <div class="item-title">{html.escape(title)}</div>
                        <div class="item-subtitle">{html.escape(meta)}</div>
                        {cred_html}
                        {link_html}
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_awards(awards: list[dict[str, Any]]) -> None:
    st.subheader(f"Honors & Awards ({len(awards)})")
    if not awards:
        st.caption("No honors or awards listed.")
        return

    for award in awards:
        meta = " · ".join(
            p
            for p in (
                award.get("issued_by"),
                award.get("issued_at"),
                award.get("associated_with"),
            )
            if p
        )
        desc_html = (
            f'<div class="item-desc">{html.escape(award["description"])}</div>'
            if award.get("description")
            else ""
        )
        st.markdown(
            f"""
            <div class="section-card">
                <div class="item-title">🏆 {html.escape(award.get("title") or "Award")}</div>
                <div class="item-dates">{html.escape(meta)}</div>
                {desc_html}
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_achievements_section(profile: dict[str, Any]) -> None:
    """Render projects, certifications, awards, courses, publications, patents, and volunteering."""
    _render_projects(profile.get("projects") or [])
    _render_certifications(profile.get("certifications") or [])
    _render_awards(profile.get("honors_and_awards") or [])

    courses = profile.get("courses") or []
    if courses:
        st.subheader(f"Courses ({len(courses)})")
        for course in courses:
            meta = " · ".join(
                p for p in (course.get("number"), course.get("associated_with")) if p
            )
            st.markdown(
                f"""
                <div class="section-card">
                    <div class="item-title">📘 {html.escape(course.get("title") or "Course")}</div>
                    {f'<div class="item-dates">{html.escape(meta)}</div>' if meta else ''}
                </div>
                """,
                unsafe_allow_html=True,
            )

    publications = profile.get("publications") or []
    if publications:
        st.subheader(f"Publications ({len(publications)})")
        for pub in publications:
            meta = " · ".join(
                p for p in (pub.get("publisher"), pub.get("published_at")) if p
            )
            st.markdown(
                f"""
                <div class="section-card">
                    <div class="item-title">📄 {html.escape(pub.get("title") or "Publication")}</div>
                    <div class="item-dates">{html.escape(meta)}</div>
                    {f'<div class="item-desc">{html.escape(pub["description"])}</div>' if pub.get("description") else ''}
                </div>
                """,
                unsafe_allow_html=True,
            )

    patents = profile.get("patents") or []
    if patents:
        st.subheader(f"Patents ({len(patents)})")
        for pat in patents:
            meta = " · ".join(
                p for p in (pat.get("patent_number"), pat.get("issued_at")) if p
            )
            st.markdown(
                f"""
                <div class="section-card">
                    <div class="item-title">💡 {html.escape(pat.get("title") or "Patent")}</div>
                    <div class="item-dates">{html.escape(meta)}</div>
                    {f'<div class="item-desc">{html.escape(pat["description"])}</div>' if pat.get("description") else ''}
                </div>
                """,
                unsafe_allow_html=True,
            )

    volunteering = profile.get("volunteering") or []
    if volunteering:
        st.subheader(f"Volunteering ({len(volunteering)})")
        for vol in volunteering:
            meta = " · ".join(
                p
                for p in (
                    vol.get("organization"),
                    vol.get("cause"),
                    vol.get("duration"),
                )
                if p
            )
            st.markdown(
                f"""
                <div class="section-card">
                    <div class="item-title">🤝 {html.escape(vol.get("role") or "Volunteer")}</div>
                    <div class="item-dates">{html.escape(meta)}</div>
                    {f'<div class="item-desc">{html.escape(vol["description"])}</div>' if vol.get("description") else ''}
                </div>
                """,
                unsafe_allow_html=True,
            )

    received_recs = profile.get("received_recommendations") or []
    given_recs = profile.get("given_recommendations") or []
    if received_recs or given_recs:
        st.subheader(
            f"Recommendations (Received: {len(received_recs)} · Given: {len(given_recs)})"
        )
        for label, recs in (("Received", received_recs), ("Given", given_recs)):
            for rec in recs:
                st.markdown(
                    f"""
                    <div class="section-card">
                        <div class="item-title">{html.escape(rec.get("author_name") or "LinkedIn Member")} ({label})</div>
                        <div class="item-dates">{html.escape(rec.get("author_headline") or "")}</div>
                        <div class="item-desc">{html.escape(rec.get("text") or "")}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
