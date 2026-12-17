"""Entry point used by `flet run` and `flet build`."""

import flet as ft

from dzien.app import main

if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
