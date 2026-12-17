"""Runtime configuration.

Supabase keys come from environment variables or from `src/dzien_config.json`
(git-ignored, see `dzien_config.example.json`). Without them the app runs in local mode.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path

CONFIG_FILE = Path(__file__).resolve().parents[2] / "dzien_config.json"


@dataclass(frozen=True, slots=True)
class SupabaseConfig:
    url: str
    anon_key: str


def load_supabase_config(config_file: Path = CONFIG_FILE) -> SupabaseConfig | None:
    url = os.environ.get("DZIEN_SUPABASE_URL", "")
    key = os.environ.get("DZIEN_SUPABASE_ANON_KEY", "")
    if not (url and key) and config_file.is_file():
        try:
            raw: object = json.loads(config_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            raw = None
        if isinstance(raw, dict):
            data: dict[object, object] = dict(raw)  # pyright: ignore[reportUnknownArgumentType]
            url = str(data.get("supabase_url", "") or "")
            key = str(data.get("supabase_anon_key", "") or "")
    if not (url.startswith("https://") and key):
        return None
    return SupabaseConfig(url=url.rstrip("/"), anon_key=key)
