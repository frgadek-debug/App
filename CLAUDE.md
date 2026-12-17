# Dzień – plan dnia, trening, jedzenie, nawyki

## Cel
Aplikacja na Androida sprzedawana w Google Play (PL i EN). Ekran „Dziś” łączy oś czasu dnia,
trening, posiłki i nawyki, dopasowane do celu, sprzętu, diety i rytmu dnia klienta.
Kalendarz otwiera ten sam widok dla dowolnej daty.
Plan i decyzje: dokument „Aplikacja Dzień – koncepcja i plan budowy” (pliki projektu).

## Stack (od 2026-12-17: Flet zamiast Expo)
- Python 3.12+ i Flet 1.1.4 (deklaratywnie: `@ft.component` + hooki, `ft.Router` z `manage_views=True`).
- SQLite przez moduł `sqlite3` + własne migracje (`PRAGMA user_version`), Pydantic v2 do walidacji
  (wersja przypięta pod paczki Androida z pypi.flet.dev).
- Supabase Auth przez REST (httpx), bez supabase-py. Tryb lokalny bez kluczy.
- Jakość: pyright strict, ruff, pytest. Build: `flet build apk` / `flet build aab`, CI w GitHub Actions.

## Architektura
- `src/dzien/modules/<moduł>/` z podfolderami `domain/`, `data/`, `ui/`; publiczne API tylko w `__init__.py`.
- Moduły nie importują się nawzajem. Wyjątek: `dashboard` składa ekran dnia z publicznych API innych modułów.
- `shared/` nie importuje `modules/` ani `app/`. Nawigacja po ścieżkach z `shared/navigation.py`.
- Test `tests/test_architecture.py` pilnuje granic i limitu 300 linii na plik.
- Dane: `use_query` (odczyt, odświeżanie po zmianie) i `use_mutation` (zapis + toast) z `shared/data.py`.
- Stan komponentów: `use_value` z `shared/hooks.py` (typowany zamiennik `ft.use_state`).

## Zasady produktu
- 4 zakładki: Dziś, Kalendarz, Trening, Jedzenie. Jedno główne działanie na ekran.
- Wszystko jest ElementemDnia (tabela `day_items`: trening, posiłek, przygotowanie, nawyk, zadanie).
- Kolory, fonty, odstępy tylko z `shared/theme/tokens.py`. Dwa style (mono, vivid) × jasny/ciemny do wyboru w profilu.
- Żadnego tekstu na sztywno: wszystko w `shared/i18n/pl.py` i `en.py` (typowane, test sprawdza placeholdery).
- Przyciski min. 44×44, animacje 150–250 ms.
- Zdrowe granice: maks. 0,5 kg/tydz., minimalny cel kcal, poniżej 18 lat bez celów odchudzania.

## Dane i prywatność
- Local-first; każdy rekord ma `user_id`, `created_at`, `updated_at`, `deleted_at` (miękkie usuwanie).
- Daty dnia jako lokalne "YYYY-MM-DD", momenty jako ISO 8601 UTC.
- Żadnych kluczy w repozytorium: `src/dzien_config.json` jest w `.gitignore`.

## Sposób pracy
- Najpierw plan, potem kod. Commity po polsku.
- Po zmianie UI: `scripts/web_preview.py` + `scripts/screenshots.mjs` (Playwright) i obejrzyj zrzuty.
- Przed końcem zadania: `uv run ruff check`, `uv run pyright`, `uv run pytest` muszą przechodzić.
