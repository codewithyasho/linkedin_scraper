"""Featured items, interests, and related profiles component."""

import html
from typing import Any, Callable

import streamlit as st


def render_network_section(
    profile: dict[str, Any],
    on_select_profile_url: Callable[[str], None] | None = None,
) -> None:
    """Render featured posts, interests, and related profiles."""
    featured = profile.get("featured") or []
    if featured:
        st.subheader(f"Featured ({len(featured)})")
        cols = st.columns(2)
        for idx, item in enumerate(featured):
            with cols[idx % 2]:
                title = item.get("title") or "Featured Post / Link"
                subtitle = item.get("subtitle") or ""
                url = item.get("url")
                img_url = item.get("image_url")
                img_html = (
                    f'<img src="{html.escape(img_url)}" alt="Featured" '
                    f'style="width:100%;max-height:170px;object-fit:cover;border-radius:10px;margin-bottom:0.6rem;" '
                    f'onerror="this.style.display=\'none\'">'
                    if img_url
                    else ""
                )
                link_html = (
                    f'<a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer" '
                    f'style="font-size:0.86rem;color:#3b82f6;text-decoration:none;">View on LinkedIn ↗</a>'
                    if url
                    else ""
                )
                st.markdown(
                    f"""
                    <div class="section-card">
                        {img_html}
                        <div class="item-title">{html.escape(title)}</div>
                        {f'<div class="item-dates">{html.escape(subtitle)}</div>' if subtitle else ''}
                        {link_html}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    interests = profile.get("interests") or []
    if interests:
        st.subheader("Interests")
        for group in interests:
            group_name = group.get("interest_name") or "Interests"
            elements = group.get("elements") or []
            if not elements:
                continue
            with st.expander(f"{group_name} ({len(elements)})", expanded=False):
                for elem in elements:
                    title = elem.get("title") or ""
                    subtitle = elem.get("subtitle") or ""
                    caption = elem.get("caption") or ""
                    link = elem.get("link")
                    link_html = (
                        f'<a href="{html.escape(link)}" target="_blank" rel="noopener noreferrer" '
                        f'style="text-decoration:none;color:#3b82f6;font-weight:600;">{html.escape(title)} ↗</a>'
                        if link
                        else html.escape(title)
                    )
                    meta = " · ".join(p for p in (subtitle, caption) if p)
                    st.markdown(
                        f"""
                        <div class="section-card" style="padding:0.75rem 1rem;">
                            <div>{link_html}</div>
                            {f'<div class="item-dates" style="margin-bottom:0;">{html.escape(meta)}</div>' if meta else ''}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

    more_profiles = profile.get("more_profiles") or []
    if more_profiles:
        st.subheader(f"Related Profiles ({len(more_profiles)})")
        st.caption("Click 'Inspect' on any profile below to scrape that single profile next.")
        for idx, rel in enumerate(more_profiles):
            rel_name = rel.get("full_name") or rel.get("public_identifier") or "Profile"
            rel_pos = rel.get("position") or ""
            rel_url = rel.get("linkedin_url")

            c1, c2 = st.columns([5, 1])
            with c1:
                link_html = (
                    f'<a href="{html.escape(rel_url)}" target="_blank" rel="noopener noreferrer" '
                    f'style="text-decoration:none;color:#3b82f6;font-weight:650;">{html.escape(rel_name)} ↗</a>'
                    if rel_url
                    else html.escape(rel_name)
                )
                st.markdown(
                    f"""
                    <div class="section-card" style="padding:0.75rem 1rem;margin-bottom:0.45rem;">
                        <div>{link_html}</div>
                        <div class="item-dates" style="margin-bottom:0;">{html.escape(rel_pos)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with c2:
                if rel_url and on_select_profile_url is not None:
                    if st.button("Inspect", key=f"inspect_rel_{idx}", use_container_width=True):
                        on_select_profile_url(rel_url)
