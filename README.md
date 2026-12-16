# Dzień

Aplikacja na Androida: plan dnia, trening, jedzenie i nawyki w jednym miejscu.
Zasady projektu i architektura: [CLAUDE.md](CLAUDE.md).

## Uruchomienie

Wymagania: Node.js LTS (22+), Git, na telefonie aplikacja **Expo Go** (albo emulator z Android Studio).

```bash
npm install
npm start          # skanujesz kod QR w Expo Go
npm run android    # emulator Androida
```

Logowanie jest opcjonalne. Żeby je włączyć, skopiuj `.env.example` do `.env` i wpisz dane projektu Supabase.
Bez nich aplikacja działa w pełni offline, a dane zostają na telefonie.

## Skrypty

| Polecenie | Co robi |
| --- | --- |
| `npm run check` | typecheck + lint + testy (uruchom przed każdym commitem) |
| `npm run typecheck` | TypeScript w trybie strict |
| `npm run lint` | ESLint (m.in. granice między modułami, zakaz `any`) |
| `npm test` | testy Jest (daty, cele kalorii, tłumaczenia, kontrast kolorów, migracje) |
| `npm run db:generate` | nowa migracja po zmianie schematu w `src/shared/db/schema` |

## Struktura

```
src/
  app/                 trasy Expo Router (tylko re-eksport ekranów)
    (tabs)/            Dziś, Kalendarz, Trening, Jedzenie
    day/[date].tsx     dowolny dzień z kalendarza (ten sam widok co Dziś)
    add-task, profile, onboarding, sign-in   ekrany modalne
  modules/
    dashboard/         ekran Dziś (Daily Hub): składa widżety modułów
    calendar/          oś dnia (ElementyDnia), kalendarz tydzień/miesiąc, dodawanie zadań
    habits/            nawyki na ekranie Dziś
    workouts/          karta treningu, zakładka Trening (szkielet)
    nutrition/         pierścień kalorii i makro, reguły celów kcal, zakładka Jedzenie (szkielet)
    profile/           profil, ustawienia wyglądu, onboarding, logowanie
  shared/
    db/                schemat SQLite (Drizzle), migracje, useDbQuery
    theme/             tokeny (mono/kolorowy × jasny/ciemny), ThemeProvider
    ui/                komponenty: Button, Card, Pill, WeekStrip, ProgressRing, Toast…
    i18n/              PL (źródło) i EN
    auth/              Supabase, AuthProvider, walidacja
    preferences/       ustawienia użytkownika (motyw, język, moduły)
    navigation/        dolna nawigacja
    lib/               model dat, id, walidacja
drizzle/               migracje SQL wygenerowane przez drizzle-kit
```

## Build na Androida

```bash
npx eas-cli@latest build --platform android --profile preview      # APK dla testerów
npx eas-cli@latest build --platform android --profile production   # AAB do Google Play
```

Identyfikator `pl.dzien.app` w `app.json` jest roboczy: ustal ostateczny przed pierwszą publikacją w Google Play.
