"""Runs the app as a local web page (for screenshots and quick checks).

Usage: uv run python scripts/web_preview.py [--port 8550]
CanvasKit is served locally (no CDN), so it works offline too.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import flet as ft

SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))

from dzien.app import main  # noqa: E402


def run() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8550)
    args = parser.parse_args()
    ft.run(
        main,
        assets_dir=str(SRC / "assets"),
        view=ft.AppView.WEB_BROWSER,
        port=args.port,
        no_cdn=True,
    )


if __name__ == "__main__":
    run()
