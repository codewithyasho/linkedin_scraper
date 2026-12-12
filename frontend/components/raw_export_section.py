"""Raw JSON viewer and export (JSON / Markdown / Skills CSV) component."""

import csv
import io
import json
from typing import Any

import streamlit as st


def build_markdown_summary(profile: dict[str, Any]) -> str:
    """Create a clean Markdown dossier from normalized profile data."""
    lines: list[str] = [
        f"# {profile.get('full_name') or 'LinkedIn Profile'}",
        "",
    ]
    if profile.get("headline"):
        lines.append(f"**{profile['headline']}**")
    if profile.get("location_text"):
        lines.append(f"- **Location:** {profile['location_text']}")
    if profile.get("linkedin_url"):
        lines.append(f"- **LinkedIn:** {profile['linkedin_url']}")
    if profile.get("connections_count") is not None:
        lines.append(f"- **Connections:** {profile['connections_count']}")
    if profile.get("follower_count") is not None:
        lines.append(f"- **Followers:** {profile['follower_count']}")

    if profile.get("about"):
        lines.extend(["", "## About", profile["about"]])

    if profile.get("top_skills"):
        lines.extend(["", "## Top Skills", ", ".join(profile["top_skills"])])

    experiences = profile.get("experience") or []
    if experiences:
        lines.extend(["", "## Experience"])
        for exp in experiences:
            period = " – ".join(
                p for p in (exp.get("start_date"), exp.get("end_date")) if p
            )
            lines.append(
                f"### {exp.get('position') or 'Role'} — {exp.get('company_name') or ''}"
            )
            if period or exp.get("duration"):
                lines.append(
                    f"*{ ' · '.join(p for p in (period, exp.get('duration')) if p) }*"
                )
            if exp.get("description"):
                lines.append(exp["description"])
            lines.append("")

    education = profile.get("education") or []
    if education:
        lines.extend(["", "## Education"])
        for edu in education:
            lines.append(f"### {edu.get('school_name') or ''}")
            lines.append(
                f"- { ' · '.join(p for p in (edu.get('degree'), edu.get('field_of_study'), edu.get('period')) if p) }"
            )

    projects = profile.get("projects") or []
    if projects:
        lines.extend(["", "## Projects"])
        for proj in projects:
            lines.append(f"### {proj.get('title') or 'Project'}")
            if proj.get("description"):
                lines.append(proj["description"])

    certs = profile.get("certifications") or []
    if certs:
        lines.extend(["", "## Certifications"])
        for cert in certs:
            lines.append(
                f"- **{cert.get('title') or ''}** ({cert.get('issued_by') or ''}, {cert.get('issued_at') or ''})"
            )

    awards = profile.get("honors_and_awards") or []
    if awards:
        lines.extend(["", "## Honors & Awards"])
        for award in awards:
            lines.append(
                f"- **{award.get('title') or ''}** — {award.get('issued_by') or ''} ({award.get('issued_at') or ''})"
            )

    skills = profile.get("skills") or []
    if skills:
        lines.extend(["", "## All Skills"])
        lines.append(", ".join(s.get("name", "") for s in skills if s.get("name")))

    return "\n".join(lines).strip() + "\n"


def _build_skills_csv(skills: list[dict[str, Any]]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["Skill", "Linked Roles / Certifications"])
    for item in skills:
        writer.writerow([item.get("name", ""), "; ".join(item.get("positions") or [])])
    return buffer.getvalue()


def render_raw_export_section(
    profile: dict[str, Any], raw_data: dict[str, Any]
) -> None:
    """Render download buttons and interactive JSON inspector."""
    slug = profile.get("public_identifier") or "linkedin_profile"

    st.subheader("Export Scraped Profile")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.download_button(
            label="⬇ Download Raw JSON",
            data=json.dumps(raw_data, indent=2, ensure_ascii=False),
            file_name=f"{slug}_raw.json",
            mime="application/json",
            use_container_width=True,
        )
    with c2:
        st.download_button(
            label="⬇ Download Markdown Summary",
            data=build_markdown_summary(profile),
            file_name=f"{slug}_summary.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with c3:
        st.download_button(
            label="⬇ Download Skills CSV",
            data=_build_skills_csv(profile.get("skills") or []),
            file_name=f"{slug}_skills.csv",
            mime="text/csv",
            use_container_width=True,
        )

    st.subheader("Raw Apify JSON Output")
    st.json(raw_data, expanded=False)
