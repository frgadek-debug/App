"""Active UI copy for components: `use_strings()`."""

from __future__ import annotations

import flet as ft

from dzien.shared.i18n.en import EN
from dzien.shared.i18n.pl import PL
from dzien.shared.i18n.strings import Strings
from dzien.shared.preferences.models import Language

LOCALES: dict[Language, Strings] = {Language.PL: PL, Language.EN: EN}

StringsContext = ft.create_context(PL)


def strings_for(language: Language) -> Strings:
    return LOCALES[language]


def use_strings() -> Strings:
    return ft.use_context(StringsContext)
