"""Bundled Geist fonts (SIL Open Font License, see assets/fonts/OFL.txt).

Flutter maps one file to one family name, so each weight is its own family.
"""

from dzien.shared.theme.tokens import Font

FONT_FILES: dict[str, str] = {
    Font.REGULAR: "fonts/Geist-Regular.ttf",
    Font.MEDIUM: "fonts/Geist-Medium.ttf",
    Font.SEMIBOLD: "fonts/Geist-SemiBold.ttf",
    Font.BOLD: "fonts/Geist-Bold.ttf",
    Font.MONO_MEDIUM: "fonts/GeistMono-Medium.ttf",
    Font.MONO_BOLD: "fonts/GeistMono-Bold.ttf",
}
