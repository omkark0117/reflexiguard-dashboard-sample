"""Harmless baseline utility module for the repository."""

from __future__ import annotations

SERVICE_NAME = "dashboard-sample-service"
SERVICE_VERSION = "0.1.0"


def format_service_banner() -> str:
    """Return a formatted service banner string."""
    return f"{SERVICE_NAME} ({SERVICE_VERSION})"
