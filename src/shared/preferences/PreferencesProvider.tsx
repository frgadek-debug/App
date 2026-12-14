import { createContext, type PropsWithChildren, type ReactNode, use, useEffect, useMemo } from 'react';

import { useUserId } from '@/shared/auth';
import { preferences as preferencesTable } from '@/shared/db/schema/user';
import { useDbQuery } from '@/shared/db/useDbQuery';
import { applyLanguage, detectDeviceLanguage } from '@/shared/i18n';

import {
  createDefaultPreferences,
  findPreferences,
  type Preferences,
  type PreferencesPatch,
  updatePreferences,
} from './preferences.repository';

interface PreferencesContextValue {
  preferences: Preferences;
  update: (patch: PreferencesPatch) => Promise<void>;
}

const PreferencesContext = createContext<PreferencesContextValue | null>(null);

interface PreferencesProviderProps extends PropsWithChildren {
  fallback?: ReactNode;
}

/** Loads (or creates) the user's settings and keeps them reactive for the whole app. */
export function PreferencesProvider({ children, fallback = null }: PreferencesProviderProps) {
  const userId = useUserId();
  const { data, error } = useDbQuery(`preferences:${userId}`, () => findPreferences(userId), [
    preferencesTable,
  ]);

  useEffect(() => {
    if (data === null) {
      createDefaultPreferences(userId, detectDeviceLanguage()).catch((cause: unknown) => {
        console.error('Could not create default preferences', cause);
      });
    }
  }, [data, userId]);

  useEffect(() => {
    if (data) applyLanguage(data.language);
  }, [data]);

  const value = useMemo<PreferencesContextValue | null>(
    () => (data ? { preferences: data, update: (patch) => updatePreferences(userId, patch) } : null),
    [data, userId],
  );

  if (error) throw error;
  if (!value) return fallback;
  return <PreferencesContext value={value}>{children}</PreferencesContext>;
}

export function usePreferences(): PreferencesContextValue {
  const value = use(PreferencesContext);
  if (!value) throw new Error('usePreferences must be used inside PreferencesProvider');
  return value;
}
