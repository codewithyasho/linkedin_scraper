"""Tests for the frontend BackendClient and export helpers."""

import httpx

from api_client import BackendAPIError, BackendClient
from components.raw_export_section import build_markdown_summary


def test_backend_client_parses_structured_errors(monkeypatch) -> None:
    def fake_post(self, url, json=None):
        request = httpx.Request("POST", f"http://testserver{url}")
        return httpx.Response(
            422,
            json={
                "error_code": "INVALID_PROFILE_URL",
                "detail": "Only one LinkedIn profile URL can be scraped at a time.",
            },
            request=request,
        )

    monkeypatch.setattr(httpx.Client, "post", fake_post)
    client = BackendClient("http://testserver")

    try:
        client.scrape_profile("https://www.linkedin.com/in/a,https://www.linkedin.com/in/b")
    except BackendAPIError as exc:
        assert exc.status_code == 422
        assert exc.error_code == "INVALID_PROFILE_URL"
        assert "Only one LinkedIn profile URL" in exc.message
    else:
        raise AssertionError("Expected BackendAPIError")


def test_backend_client_health_and_sample(monkeypatch) -> None:
    def fake_get(self, url):
        request = httpx.Request("GET", f"http://testserver{url}")
        if url == "/api/v1/health":
            return httpx.Response(
                200,
                json={"status": "ok", "apify_configured": True},
                request=request,
            )
        return httpx.Response(
            200,
            json={"status": "success", "is_sample": True, "profile": {"full_name": "Ada"}},
            request=request,
        )

    monkeypatch.setattr(httpx.Client, "get", fake_get)
    client = BackendClient("http://testserver")

    assert client.check_health()["status"] == "ok"
    assert client.fetch_sample_profile()["profile"]["full_name"] == "Ada"


def test_build_markdown_summary() -> None:
    md = build_markdown_summary(
        {
            "full_name": "Yashodeep Hundiwale",
            "headline": "Building Production Grade Backend",
            "top_skills": ["Python", "FastAPI"],
            "projects": [{"title": "CAT vs DOG Classification", "description": "CNN model"}],
        }
    )

    assert "# Yashodeep Hundiwale" in md
    assert "Building Production Grade Backend" in md
    assert "Python, FastAPI" in md
    assert "CAT vs DOG Classification" in md
