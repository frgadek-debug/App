# Dzień – plan dnia, trening, jedzenie, nawyki

## Cel
Aplikacja na Androida sprzedawana w Google Play (PL i EN). Ekran „Dziś” łączy oś czasu dnia,
trening, posiłki i nawyki, dopasowane do celu, sprzętu, diety i rytmu dnia klienta.
Kalendarz otwiera ten sam widok dla dowolnej daty.
Plan i decyzje: dokument „Aplikacja Dzień – koncepcja i plan budowy” (pliki projektu).

## Stack
Expo SDK 58 (React Native 0.88) + TypeScript strict, Expo Router (headless tabs z `expo-router/ui`),
własne komponenty na tokenach (bez NativeWind), lucide-react-native, Reanimated,
expo-sqlite + Drizzle ORM, Supabase (logowanie, później sync, UE), i18next, Zod, Jest.
Później: RevenueCat, expo-camera, expo-notifications, Moti/Lottie, Maestro. Buildy: EAS.

## Architektura (feature-based)
- `src/app/` – tylko trasy Expo Router, cienkie pliki re-eksportujące ekrany z modułów.
- `src/modules/<moduł>/` – `dashboard`, `calendar`, `habits`, `workouts`, `nutrition`, `profile`.
  Każdy moduł ma `data/` (repozytoria), `hooks/`, `components/`, `screens/`, `lib/` i publiczne `index.ts`.
- `src/shared/` – `db`, `theme`, `ui`, `i18n`, `auth`, `preferences`, `navigation`, `lib`, `config`.
- Moduły importują się nawzajem tylko przez `@/modules/<nazwa>` (ESLint pilnuje). `shared` nigdy nie importuje modułów.
- Moduły komunikują się przez bazę: wspólna tabela `day_items` (ElementDnia) + `useDbQuery`,
  który odświeża ekran, gdy dowolny moduł zapisze do obserwowanej tabeli.
- `dashboard` tylko składa publiczne widżety modułów (DayView), nie ma własnych danych.

## Dane i czas
- Local-first (SQLite). Każdy rekord ma `id`, `user_id`, `created_at`, `updated_at`, `deleted_at` (soft delete pod sync).
- Dzień kalendarzowy: `DateKey` „YYYY-MM-DD” w strefie użytkownika (`src/shared/lib/date.ts`). Momenty w czasie: ISO 8601 UTC.
- Przed zalogowaniem `user_id = "local"`; po zalogowaniu id z Supabase (przejęcie lokalnych rekordów przy sync).
- Zmiana schematu: edytuj `src/shared/db/schema/*`, potem `npm run db:generate` (drizzle-kit + `migrations.generated.ts`).
- Dane o zdrowiu tylko za wyraźną zgodą. RLS w każdej tabeli Supabase. Żadnych kluczy w repo (`.env` poza Gitem).

## Zasady produktu i UI
- 4 zakładki: Dziś, Kalendarz, Trening, Jedzenie. Nawyki żyją na ekranie Dziś, profil pod ikoną w nagłówku.
- Jedno główne działanie na ekran (przycisk-pigułka nad dolną nawigacją).
- Kolory, fonty, odstępy, promienie tylko z `src/shared/theme/tokens.ts`. Dwa warianty: `mono` i `vivid`, jasny i ciemny.
  Domyślnie ciemny `mono`. Styl ostateczny jeszcze niewybrany (przełącznik w Profilu).
- Żadnego tekstu na sztywno: wszystko przez i18next (`src/shared/i18n/locales/pl.ts` jest źródłem, `en.ts` musi mieć te same klucze).
- Przyciski min. 44×44, animacje 150–250 ms, szanuj „ogranicz ruch”. Puste stany: jedno zdanie i maks. jeden przycisk.
- Zdrowe granice (`modules/nutrition/lib/energy.ts`): maks. 0,5 kg/tydz., twarde minimum kcal,
  poniżej 18 lat bez celów odchudzania, bez karzących komunikatów (przekroczenie celu jest neutralne).

## Jakość kodu
- TypeScript strict, zakaz `any`. Pliki do ~250 linii, jedna odpowiedzialność.
- Formularze walidowane Zodem; komunikaty błędów to klucze i18n (`validation.*`).
- Każda operacja async: try/catch, toast z błędem, stan ładowania (Skeleton) i pusty stan.
- Nazwy w kodzie i komentarze po angielsku, teksty w UI po polsku (i angielsku w `en.ts`).

## Expo: nie ufaj pamięci
Expo zmienia API co wersję SDK. Przed użyciem API Expo/RN sprawdź typy w `node_modules`
lub dokumentację dla SDK 58 (https://docs.expo.dev/versions/v58.0.0/). Pakiety natywne instaluj przez
`npx expo install <pakiet>`. Foldery `android/` i `ios/` są generowane – nie edytuj ich ręcznie.

## Sposób pracy
- Najpierw plan, potem kod. Małe commity z opisem po polsku.
- Przed zakończeniem zadania: `npm run check` (typecheck + lint + testy) musi przechodzić.
- Po zmianie UI uruchom aplikację (Expo Go / emulator) i zrób zrzut.
- Podgląd web (`npm run web`): SQLite w przeglądarce wymaga nagłówków COOP/COEP. Metro dodaje je tylko do bundli,
  a nie do HTML, więc do zrzutów (Playwright) postaw przed dev serwerem proxy dodające
  `Cross-Origin-Embedder-Policy: credentialless` i `Cross-Origin-Opener-Policy: same-origin`.
