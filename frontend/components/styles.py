"""Custom CSS styling for the Streamlit LinkedIn Profile Inspector."""

import streamlit as st

CUSTOM_CSS = """
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1180px;
    }

    .profile-hero {
        border: 1px solid rgba(128, 128, 128, 0.22);
        border-radius: 16px;
        overflow: hidden;
        background: rgba(128, 128, 128, 0.04);
        margin-bottom: 1.25rem;
        box-shadow: 0 6px 24px rgba(0, 0, 0, 0.08);
    }

    .profile-cover {
        width: 100%;
        height: 190px;
        background: linear-gradient(120deg, #0a66c2 0%, #004182 55%, #0f172a 100%);
        position: relative;
        overflow: hidden;
    }

    .profile-cover img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
    }

    .profile-hero-body {
        padding: 0 1.75rem 1.5rem 1.75rem;
        position: relative;
    }

    .profile-avatar-row {
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        margin-top: -58px;
        margin-bottom: 0.75rem;
        flex-wrap: wrap;
        gap: 1rem;
    }

    .profile-avatar-wrap {
        width: 116px;
        height: 116px;
        border-radius: 50%;
        border: 4px solid #0e1117;
        background: linear-gradient(135deg, #0a66c2, #2563eb);
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        color: #ffffff;
        font-size: 2.2rem;
        font-weight: 700;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.22);
        flex-shrink: 0;
    }

    .profile-avatar-wrap img {
        width: 100%;
        height: 100%;
        object-fit: cover;
    }

    .badge-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.45rem;
        align-items: center;
        margin: 0.5rem 0 0.75rem 0;
    }

    .badge {
        display: inline-flex;
        align-items: center;
        gap: 0.3rem;
        padding: 0.24rem 0.7rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.01em;
    }

    .badge-otw {
        background: rgba(16, 185, 129, 0.15);
        color: #10b981;
        border: 1px solid rgba(16, 185, 129, 0.4);
    }

    .badge-blue {
        background: rgba(10, 102, 194, 0.16);
        color: #3b82f6;
        border: 1px solid rgba(59, 130, 246, 0.35);
    }

    .badge-gold {
        background: rgba(245, 158, 11, 0.16);
        color: #f59e0b;
        border: 1px solid rgba(245, 158, 11, 0.35);
    }

    .badge-neutral {
        background: rgba(148, 163, 184, 0.14);
        color: inherit;
        border: 1px solid rgba(148, 163, 184, 0.3);
    }

    .profile-name {
        font-size: 1.85rem;
        font-weight: 750;
        margin: 0;
        line-height: 1.2;
    }

    .profile-headline {
        font-size: 1.05rem;
        opacity: 0.9;
        margin: 0.35rem 0 0.5rem 0;
        line-height: 1.45;
    }

    .profile-meta {
        font-size: 0.9rem;
        opacity: 0.75;
        display: flex;
        flex-wrap: wrap;
        gap: 1rem;
        align-items: center;
    }

    .section-card {
        border: 1px solid rgba(128, 128, 128, 0.2);
        border-radius: 14px;
        padding: 1.15rem 1.35rem;
        background: rgba(128, 128, 128, 0.03);
        margin-bottom: 0.9rem;
    }

    .section-card:hover {
        border-color: rgba(10, 102, 194, 0.45);
    }

    .item-header {
        display: flex;
        align-items: flex-start;
        gap: 0.9rem;
    }

    .item-logo {
        width: 46px;
        height: 46px;
        border-radius: 10px;
        object-fit: cover;
        border: 1px solid rgba(128, 128, 128, 0.22);
        background: #ffffff;
        flex-shrink: 0;
    }

    .item-logo-placeholder {
        width: 46px;
        height: 46px;
        border-radius: 10px;
        background: rgba(10, 102, 194, 0.14);
        color: #3b82f6;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 1.1rem;
        flex-shrink: 0;
    }

    .item-title {
        font-size: 1.06rem;
        font-weight: 700;
        margin: 0;
    }

    .item-subtitle {
        font-size: 0.94rem;
        opacity: 0.88;
        margin: 0.15rem 0;
    }

    .item-dates {
        font-size: 0.84rem;
        opacity: 0.68;
        margin: 0.1rem 0 0.45rem 0;
    }

    .item-desc {
        font-size: 0.93rem;
        line-height: 1.55;
        opacity: 0.9;
        margin-top: 0.45rem;
        white-space: pre-line;
    }

    .skill-pill {
        display: inline-block;
        padding: 0.34rem 0.78rem;
        margin: 0.22rem;
        border-radius: 999px;
        font-size: 0.85rem;
        font-weight: 500;
        border: 1px solid rgba(10, 102, 194, 0.35);
        background: rgba(10, 102, 194, 0.1);
    }

    .skill-pill-top {
        border-color: rgba(16, 185, 129, 0.45);
        background: rgba(16, 185, 129, 0.13);
        font-weight: 600;
    }

    .stat-box {
        border: 1px solid rgba(128, 128, 128, 0.2);
        border-radius: 12px;
        padding: 0.75rem 0.95rem;
        text-align: center;
        background: rgba(128, 128, 128, 0.04);
    }

    .stat-value {
        font-size: 1.35rem;
        font-weight: 750;
        color: #3b82f6;
        line-height: 1.2;
    }

    .stat-label {
        font-size: 0.78rem;
        opacity: 0.72;
        margin-top: 0.2rem;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
</style>
"""


def inject_custom_css() -> None:
    """Inject global CSS styles into the active Streamlit page."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
