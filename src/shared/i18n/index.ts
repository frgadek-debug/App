import { getLocales } from 'expo-localization';
import { createInstance } from 'i18next';
import { initReactI18next } from 'react-i18next';

import type { Language } from '@/shared/db/schema/enums';

import { en } from './locales/en';
import { pl } from './locales/pl';

export const resources = {
  pl: { translation: pl },
  en: { translation: en },
} as const;

/** Polish unless the device prefers English. The saved preference overrides this later. */
export function detectDeviceLanguage(): Language {
  const code = getLocales()[0]?.languageCode;
  return code === 'en' ? 'en' : 'pl';
}

const i18n = createInstance();

// Initialised synchronously so every screen (including error screens) can translate immediately.
void i18n.use(initReactI18next).init({
  resources,
  lng: detectDeviceLanguage(),
  fallbackLng: 'pl',
  interpolation: { escapeValue: false },
  returnNull: false,
});

export function applyLanguage(language: Language): void {
  if (i18n.language !== language) {
    void i18n.changeLanguage(language);
  }
}

export { i18n };
export { formatDayLong, formatMonthYear, weekdayShort } from './format';
