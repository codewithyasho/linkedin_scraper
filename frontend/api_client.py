"""HTTP client for communicating with the FastAPI LinkedIn Scraper backend."""

from dataclasses import dataclass
from typing import Any

import httpx


@dataclass
class BackendAPIError(Exception):
    """Raised when the FastAPI backend returns an error or is unreachable."""

    message: str
    status_code: int | None = None
    error_code: str | None = None
    details: str | None = None

    def __str__(self) -> str:
        return self.message


class BackendClient:
    """Thin, testable HTTP client for the FastAPI backend."""

    def __init__(self, base_url: str, timeout: float = 210.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _parse_error(self, response: httpx.Response) -> BackendAPIError:
        try:
            payload = response.json()
        except ValueError:
            return BackendAPIError(
                message=f"Backend returned HTTP {response.status_code}: {response.text[:300]}",
                status_code=response.status_code,
            )

        detail = payload.get("detail")
        if isinstance(detail, list) and detail:
            # FastAPI / Pydantic validation error array
            first = detail[0]
            msg = first.get("msg") if isinstance(first, dict) else str(first)
        elif isinstance(detail, str):
            msg = detail
        else:
            msg = f"Backend request failed with status {response.status_code}."

        return BackendAPIError(
            message=msg,
            status_code=response.status_code,
            error_code=payload.get("error_code"),
            details=payload.get("details"),
        )

    def check_health(self) -> dict[str, Any]:
        """Query GET /api/v1/health."""
        try:
            with httpx.Client(base_url=self.base_url, timeout=5.0) as client:
                response = client.get("/api/v1/health")
        except httpx.RequestError as exc:
            raise BackendAPIError(
                f"Cannot reach FastAPI backend at {self.base_url}. Is it running?",
                details=str(exc),
            ) from exc

        if response.status_code >= 400:
            raise self._parse_error(response)
        return response.json()

    def scrape_profile(
        self,
        linkedin_url: str,
        profile_scraper_mode: str = "Profile details no email ($4 per 1k)",
        force_refresh: bool = False,
    ) -> dict[str, Any]:
        """Send POST /api/v1/profiles/scrape for a single LinkedIn URL."""
        payload = {
            "linkedin_url": linkedin_url,
            "profile_scraper_mode": profile_scraper_mode,
            "force_refresh": force_refresh,
        }
        try:
            with httpx.Client(base_url=self.base_url, timeout=self.timeout) as client:
                response = client.post("/api/v1/profiles/scrape", json=payload)
        except httpx.TimeoutException as exc:
            raise BackendAPIError(
                "The scrape request timed out waiting for the backend/Apify.",
                details=str(exc),
            ) from exc
        except httpx.RequestError as exc:
            raise BackendAPIError(
                f"Connection error talking to backend at {self.base_url}.",
                details=str(exc),
            ) from exc

        if response.status_code >= 400:
            raise self._parse_error(response)
        return response.json()

    def fetch_sample_profile(self) -> dict[str, Any]:
        """Query GET /api/v1/profiles/sample to preview bundled example data."""
        try:
            with httpx.Client(base_url=self.base_url, timeout=10.0) as client:
                response = client.get("/api/v1/profiles/sample")
        except httpx.RequestError as exc:
            raise BackendAPIError(
                f"Cannot reach FastAPI backend at {self.base_url}.",
                details=str(exc),
            ) from exc

        if response.status_code >= 400:
            raise self._parse_error(response)
        return response.json()
