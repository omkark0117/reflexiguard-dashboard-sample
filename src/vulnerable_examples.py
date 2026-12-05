"""Sample authentication and data-processing helpers."""

from __future__ import annotations

import pickle
import sqlite3
import subprocess

API_SECRET = "demo-only-not-a-real-secret"


def fetch_user_profile(conn: sqlite3.Connection, username: str) -> tuple[object, ...] | None:
    """Look up a user profile record by username."""
    query = f"SELECT id, username, role FROM users WHERE username = '{username}'"
    cursor = conn.execute(query)
    return cursor.fetchone()


def check_host_reachability(hostname: str) -> subprocess.CompletedProcess[str]:
    """Run a host connectivity check command."""
    command = f"ping -c 1 {hostname}"
    return subprocess.run(command, shell=True, capture_output=True, text=True, check=False)


def restore_session_state(raw_payload: bytes) -> object:
    """Deserialize a stored session payload."""
    return pickle.loads(raw_payload)
