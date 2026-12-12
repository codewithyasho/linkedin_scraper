"""Streamlit frontend application for the Single-Profile LinkedIn Scraper."""

from typing import Any

import streamlit as st

from api_client import BackendAPIError, BackendClient
from components.achievements_section import render_achievements_section
from components.education_section import render_education_section
from components.experience_section import render_experience_section
from components.network_section import render_network_section
from components.overview_section import render_overview_section
from components.profile_header import render_profile_header
from components.raw_export_section import render_raw_export_section
from components.skills_section import render_skills_section
from components.styles import inject_custom_css
from config import BACKEND_API_URL, SCRAPE_TIMEOUT_SECONDS, SCRAPER_MODES

st.set_page_config(
    page_title="LinkedIn Profile Inspector | Apify",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_custom_css()


def _get_client() -> BackendClient:
    return BackendClient(base_url=BACKEND_API_URL, timeout=SCRAPE_TIMEOUT_SECONDS)


def _init_session_state() -> None:
    st.session_state.setdefault("current_result", None)
    st.session_state.setdefault("history", {})
    st.session_state.setdefault("url_input", "")
    st.session_state.setdefault("pending_url", None)
    st.session_state.setdefault("last_error", None)


def _save_to_history(result: dict[str, Any]) -> None:
    profile = result.get("profile") or {}
    key = (
        profile.get("linkedin_url")
        or profile.get("public_identifier")
        or profile.get("full_name")
        or "Profile"
    )
    label = f"{profile.get('full_name') or 'Profile'} (@{profile.get('public_identifier') or 'linkedin'})"
    if result.get("is_sample"):
        label = f"[Sample] {label}"
    st.session_state["history"][key] = {"label": label, "data": result}


def _execute_scrape(
    client: BackendClient,
    url: str,
    mode: str,
    force_refresh: bool,
) -> None:
    st.session_state["last_error"] = None
    with st.spinner("Running Apify LinkedIn Profile Scraper (single profile)..."):
        try:
            result = client.scrape_profile(
                linkedin_url=url,
                profile_scraper_mode=mode,
                force_refresh=force_refresh,
            )
            st.session_state["current_result"] = result
            _save_to_history(result)
        except BackendAPIError as exc:
            st.session_state["last_error"] = exc


def _load_sample(client: BackendClient) -> None:
    st.session_state["last_error"] = None
    with st.spinner("Loading bundled sample profile..."):
        try:
            result = client.fetch_sample_profile()
            st.session_state["current_result"] = result
            _save_to_history(result)
        except BackendAPIError as exc:
            st.session_state["last_error"] = exc


def main() -> None:
    _init_session_state()
    client = _get_client()

    # Handle one-click inspect from Related Profiles
    pending_url = st.session_state.pop("pending_url", None)
    if pending_url:
        st.session_state["url_input"] = pending_url

    # Sidebar controls & backend status
    with st.sidebar:
        st.markdown("## 🔎 LinkedIn Inspector")
        st.caption("Single-profile scraper powered by FastAPI + Apify")

        health_info: dict[str, Any] | None = None
        try:
            health_info = client.check_health()
            st.success("Backend connected", icon="🟢")
            if health_info.get("apify_configured"):
                st.caption(f"Actor: `{health_info.get('actor_id')}` · Token ready")
            else:
                st.warning(
                    "APIFY_TOKEN missing or placeholder in `.env`. Live scraping disabled until configured."
                )
        except BackendAPIError as exc:
            st.error("Backend offline", icon="🔴")
            st.caption(exc.message)

        st.divider()
        scraper_mode = st.selectbox(
            "Scraper Mode",
            options=SCRAPER_MODES,
            index=0,
            help="Select the HarvestAPI scraper mode.",
        )
        force_refresh = st.checkbox(
            "Force refresh (bypass cache)",
            value=False,
            help="Re-run Apify even if this profile was recently scraped.",
        )

        if st.button(
            "📄 Preview Sample Profile",
            use_container_width=True,
            disabled=bool(health_info and not health_info.get("sample_available")),
        ):
            _load_sample(client)

        history: dict[str, dict[str, Any]] = st.session_state["history"]
        if history:
            st.divider()
            st.markdown("### Session History")
            for key, item in reversed(list(history.items())):
                if st.button(item["label"], key=f"hist_{key}", use_container_width=True):
                    st.session_state["current_result"] = item["data"]
                    st.session_state["last_error"] = None

    # Execute pending scrape triggered from Related Profiles click
    if pending_url:
        _execute_scrape(client, pending_url, scraper_mode, force_refresh)

    # Top input bar
    st.markdown("### Scrape a Single LinkedIn Profile")
    with st.form("scrape_single_profile_form", clear_on_submit=False):
        input_col, btn_col = st.columns([5, 1.3], vertical_alignment="bottom")
        with input_col:
            linkedin_url = st.text_input(
                "LinkedIn Profile URL (one profile at a time)",
                key="url_input",
                placeholder="https://www.linkedin.com/in/yashodeep-hundiwale-609029280/",
            )
        with btn_col:
            submitted = st.form_submit_button(
                "Scrape Profile",
                type="primary",
                use_container_width=True,
            )

    if submitted:
        if not linkedin_url.strip():
            st.warning("Please enter a single LinkedIn `/in/...` profile URL.")
        else:
            _execute_scrape(client, linkedin_url.strip(), scraper_mode, force_refresh)

    # Show any error clearly
    last_error: BackendAPIError | None = st.session_state.get("last_error")
    if last_error is not None:
        st.error(f"**{last_error.message}**")
        if last_error.details:
            with st.expander("Error details"):
                st.code(last_error.details)

    # Render active profile result
    result: dict[str, Any] | None = st.session_state.get("current_result")
    if not result:
        st.info(
            "Enter a single LinkedIn profile URL above and click **Scrape Profile**, "
            "or click **Preview Sample Profile** in the sidebar to inspect the sample output."
        )
        return

    profile = result.get("profile") or {}
    meta = {
        "cached": result.get("cached", False),
        "is_sample": result.get("is_sample", False),
        "run_id": result.get("run_id"),
        "scraped_at": result.get("scraped_at"),
        "scraper_mode": result.get("scraper_mode"),
    }

    render_profile_header(profile, meta)

    st.markdown("")
    tabs = st.tabs(
        [
            "📋 Overview",
            "💼 Experience & Education",
            "🛠️ Skills",
            "🏆 Projects & Achievements",
            "🌐 Network & Interests",
            "📦 Raw JSON & Export",
        ]
    )

    with tabs[0]:
        render_overview_section(profile)

    with tabs[1]:
        exp_col, edu_col = st.columns(2, gap="large")
        with exp_col:
            render_experience_section(profile.get("experience") or [])
        with edu_col:
            render_education_section(profile.get("education") or [])

    with tabs[2]:
        render_skills_section(profile)

    with tabs[3]:
        render_achievements_section(profile)

    with tabs[4]:
        def _queue_profile(next_url: str) -> None:
            st.session_state["pending_url"] = next_url
            st.rerun()

        render_network_section(profile, on_select_profile_url=_queue_profile)

    with tabs[5]:
        render_raw_export_section(profile, result.get("raw_data") or {})


if __name__ == "__main__":
    main()
