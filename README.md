# Dzień

Aplikacja na Androida: plan dnia, trening, jedzenie i nawyki w jednym miejscu.
Napisana w Pythonie na [Flet](https://flet.dev) 1.1 (Flutter pod spodem).

## Uruchomienie w VS Code

1. Zainstaluj [uv](https://docs.astral.sh/uv/) i Git. uv sam pobierze właściwego Pythona.
2. Sklonuj repozytorium i otwórz folder w VS Code. Zainstaluj polecane rozszerzenia (Python, Pylance, Ruff).
3. W terminalu VS Code:

   ```bash
   uv sync                     # tworzy .venv i instaluje zależności
   uv run flet run src/main.py # okno aplikacji na komputerze
   ```

   Albo w panelu „Run and Debug” wybierz **Dzień (okno na komputerze)**.
4. Podgląd w przeglądarce: `uv run python scripts/web_preview.py`, potem otwórz http://127.0.0.1:8550.

Dane zapisują się lokalnie w `~/.dzien/dzien.sqlite3` (na telefonie w prywatnym folderze aplikacji).

## Telefon z Androidem

- **APK z GitHuba:** każdy push uruchamia GitHub Actions. W zakładce *Actions*, w ostatnim
  przebiegu, pobierz artefakt `dzien-apk`, rozpakuj i zainstaluj plik `.apk` na telefonie.
- **APK lokalnie:** `uv run flet build apk` (za pierwszym razem sam doinstaluje JDK, Android SDK i Flutter).
- **Na żywo przez kabel USB:** włącz debugowanie USB w telefonie i uruchom `uv run flet debug android`.
- **Google Play:** `uv run flet build aab` z kluczem podpisu (patrz `[tool.flet.android.signing]`
  w dokumentacji Fleta). Nazwa pakietu `pl.dzien.app` jest tymczasowa.

## Sprawdzanie jakości

```bash
uv run ruff check src tests scripts   # lint
uv run ruff format src tests scripts  # formatowanie
uv run pyright                        # typy (strict)
uv run pytest                         # testy, w tym granice modułów
```

## Logowanie (opcjonalne)

Bez kluczy aplikacja działa w trybie lokalnym. Żeby włączyć logowanie Supabase, skopiuj
`src/dzien_config.example.json` do `src/dzien_config.json` (plik jest poza Gitem) i wpisz URL oraz klucz anon.

## Struktura

```
src/main.py                 punkt startowy (flet run / flet build)
src/assets/                 ikona i fonty Geist (OFL)
src/dzien/app/              start, routing, dolna nawigacja
src/dzien/modules/          dashboard, calendar, habits, workouts, nutrition, profile
src/dzien/shared/           baza SQLite, motywy, tłumaczenia PL/EN, komponenty UI, konto
tests/                      pytest
scripts/                    podgląd web i zrzuty ekranów
```

Plan i decyzje: dokument „Aplikacja Dzień – koncepcja i plan budowy” oraz `CLAUDE.md`.
