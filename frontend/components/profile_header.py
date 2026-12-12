"""Profile header hero card and top-level metrics."""

import html
from typing import Any

import streamlit as st


def _initials(full_name: str) -> str:
    parts = [p for p in full_name.split() if p]
    if not parts:
        return "IN"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def render_profile_header(profile: dict[str, Any], meta: dict[str, Any]) -> None:
    """Render cover banner, avatar, badges, headline, and key profile metrics."""
    full_name = profile.get("full_name") or "LinkedIn Member"
    pronoun = profile.get("pronoun")
    headline = profile.get("headline") or ""
    location = profile.get("location_text") or ""
    industry = profile.get("industry") or ""
    linkedin_url = profile.get("linkedin_url") or ""
    cover_url = profile.get("cover_picture_url")
    avatar_url = profile.get("profile_picture_url")
    initials = _initials(full_name)

    cover_img_html = (
        f'<img src="{html.escape(cover_url)}" alt="Cover banner" onerror="this.style.display=\'none\'">'
        if cover_url
        else ""
    )
    avatar_inner = (
        f'<img src="{html.escape(avatar_url)}" alt="{html.escape(full_name)}" '
        f'onerror="this.style.display=\'none\'; this.parentElement.textContent=\'{html.escape(initials)}\';">'
        if avatar_url
        else html.escape(initials)
    )

    badges: list[str] = []
    if profile.get("open_to_work"):
        badges.append('<span class="badge badge-otw">Open to Work</span>')
    if profile.get("hiring"):
        badges.append('<span class="badge badge-blue">Hiring</span>')
    if profile.get("verified"):
        badges.append('<span class="badge badge-blue">Verified</span>')
    if profile.get("premium"):
        badges.append('<span class="badge badge-gold">Premium</span>')
    if profile.get("creator"):
        badges.append('<span class="badge badge-neutral">Creator</span>')
    if profile.get("influencer"):
        badges.append('<span class="badge badge-gold">Top Voice / Influencer</span>')
    if meta.get("is_sample"):
        badges.append('<span class="badge badge-gold">Sample Dataset Preview</span>')
    elif meta.get("cached"):
        badges.append('<span class="badge badge-neutral">Cached Result</span>')

    pronoun_html = (
        f' <span style="font-size:0.95rem;font-weight:400;opacity:0.68;">({html.escape(pronoun)})</span>'
        if pronoun
        else ""
    )

    meta_parts: list[str] = []
    if location:
        meta_parts.append(f"<span>📍 {html.escape(location)}</span>")
    if industry:
        meta_parts.append(f"<span>🏢 {html.escape(industry)}</span>")
    if profile.get("public_identifier"):
        meta_parts.append(f"<span>🆔 @{html.escape(profile['public_identifier'])}</span>")

    link_button_html = (
        f'<a href="{html.escape(linkedin_url)}" target="_blank" rel="noopener noreferrer" '
        f'style="text-decoration:none;background:#0a66c2;color:#fff;padding:0.48rem 1rem;'
        f'border-radius:999px;font-weight:600;font-size:0.88rem;display:inline-block;">'
        f'Open on LinkedIn ↗</a>'
        if linkedin_url
        else ""
    )

    hero_html = f"""
    <div class="profile-hero">
        <div class="profile-cover">{cover_img_html}</div>
        <div class="profile-hero-body">
            <div class="profile-avatar-row">
                <div class="profile-avatar-wrap">{avatar_inner}</div>
                <div>{link_button_html}</div>
            </div>
            <h1 class="profile-name">{html.escape(full_name)}{pronoun_html}</h1>
            <div class="profile-headline">{html.escape(headline)}</div>
            <div class="badge-row">{"".join(badges)}</div>
            <div class="profile-meta">{"".join(meta_parts)}</div>
        </div>
    </div>
    """
    st.markdown(hero_html, unsafe_allow_html=True)

    # Summary KPI strip
    totals = profile.get("section_totals") or {}
    connections = profile.get("connections_count")
    followers = profile.get("follower_count")
    exp_count = totals.get("experience", len(profile.get("experience") or []))
    edu_count = totals.get("education", len(profile.get("education") or []))
    skills_count = totals.get("skills", len(profile.get("skills") or []))
    achievements_count = (
        len(profile.get("projects") or [])
        + len(profile.get("certifications") or [])
        + len(profile.get("honors_and_awards") or [])
    )

    metrics = [
        ("Connections", f"{connections:,}" if isinstance(connections, int) else "—"),
        ("Followers", f"{followers:,}" if isinstance(followers, int) else "—"),
        ("Experience", str(exp_count)),
        ("Education", str(edu_count)),
        ("Skills", str(skills_count)),
        ("Projects & Certs", str(achievements_count)),
    ]

    cols = st.columns(len(metrics))
    for col, (label, val) in zip(cols, metrics):
        with col:
            st.markdown(
                f"""
                <div class="stat-box">
                    <div class="stat-value">{html.escape(val)}</div>
                    <div class="stat-label">{html.escape(label)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
