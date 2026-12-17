import string
from dataclasses import fields, is_dataclass

from dzien.shared.i18n import LOCALES
from dzien.shared.i18n.en import EN
from dzien.shared.i18n.pl import PL
from dzien.shared.preferences import Language


def _flatten(value: object, prefix: str = "") -> dict[str, str]:
    result: dict[str, str] = {}
    if is_dataclass(value) and not isinstance(value, type):
        for f in fields(value):
            result |= _flatten(getattr(value, f.name), f"{prefix}{f.name}.")
    elif isinstance(value, tuple):
        items: tuple[object, ...] = value  # pyright: ignore[reportUnknownVariableType]
        for index, item in enumerate(items):
            result |= _flatten(item, f"{prefix}{index}.")
    else:
        result[prefix.rstrip(".")] = str(value)
    return result


def _placeholders(text: str) -> set[str]:
    return {name for _, name, _, _ in string.Formatter().parse(text) if name}


def test_every_language_has_strings():
    assert set(LOCALES) == set(Language)


def test_no_empty_strings():
    for locale in (PL, EN):
        assert all(text.strip() for text in _flatten(locale).values())


def test_placeholders_match_between_languages():
    pl, en = _flatten(PL), _flatten(EN)
    assert pl.keys() == en.keys()
    for key in pl:
        assert _placeholders(pl[key]) == _placeholders(en[key]), key


def test_calendar_names_are_complete():
    for locale in (PL, EN):
        assert len(locale.date.months) == 12
        assert len(locale.date.months_genitive) == 12
