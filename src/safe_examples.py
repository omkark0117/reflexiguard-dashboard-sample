"""Standard data-processing and configuration helpers."""

from __future__ import annotations

import json
import os
import re
import sqlite3

_SAFE_IDENTIFIER_RE = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")


def validate_identifier(raw_value: str) -> str:
    """Ensure user-supplied identifiers match a strict allowlist."""
    cleaned = raw_value.strip()
    if not _SAFE_IDENTIFIER_RE.fullmatch(cleaned):
        raise ValueError("Identifier contains disallowed characters.")
    return cleaned


def get_runtime_setting(env_var_name: str = "APP_RUNTIME_CREDENTIAL") -> str:
    """Read a required runtime credential from an environment variable."""
    configured_value = os.environ.get(env_var_name, "").strip()
    if not configured_value:
        raise RuntimeError(f"Missing required environment variable: {env_var_name}")
    return configured_value


def fetch_user_profile_safe(
    conn: sqlite3.Connection, username: str
) -> tuple[object, ...] | None:
    """Look up a user profile record using bound query parameters."""
    validated_user = validate_identifier(username)
    cursor = conn.execute(
        "SELECT id, username, role FROM users WHERE username = ?",
        (validated_user,),
    )
    return cursor.fetchone()


def parse_session_payload(raw_payload: str) -> dict[str, object]:
    """Parse and validate a JSON-encoded session object."""
    decoded = json.loads(raw_payload)
    if not isinstance(decoded, dict):
        raise TypeError("Expected a JSON object payload.")
    return decoded
