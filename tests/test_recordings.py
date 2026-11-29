"""The answers committed under responses/, and what they hold."""

from __future__ import annotations

import json
from importlib import resources
from typing import Any


def index() -> dict[str, Any]:
    held = resources.files("riksbank").joinpath("responses", "index.json")
    return json.loads(held.read_text(encoding="utf-8"))  # type: ignore[no-any-return]


def test_the_refinitiv_sourced_recordings_hold_synthetic_values() -> None:
    held = index()
    assert held["curves"].get("synthetic") is True
    assert held["bills"].get("synthetic") is True
    assert "synthetic" not in held["rates"] and "synthetic" not in held["fx"]
