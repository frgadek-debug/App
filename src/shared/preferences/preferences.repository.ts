import { and, eq, isNull } from 'drizzle-orm';

import { getDb } from '@/shared/db/client';
import { APP_MODULES, type Language } from '@/shared/db/schema/enums';
import { preferences } from '@/shared/db/schema/user';
import { newRecordFields, touchFields } from '@/shared/db/sync';
import { deviceTimeZone } from '@/shared/lib/date';

export type Preferences = typeof preferences.$inferSelect;

export type PreferencesPatch = Partial<
  Pick<
    Preferences,
    | 'language'
    | 'colorScheme'
    | 'styleVariant'
    | 'unitSystem'
    | 'timeZone'
    | 'enabledModules'
    | 'onboardingAnswers'
    | 'onboardingCompletedAt'
  >
>;

export async function findPreferences(userId: string): Promise<Preferences | null> {
  const rows = await getDb()
    .select()
    .from(preferences)
    .where(and(eq(preferences.userId, userId), isNull(preferences.deletedAt)))
    .limit(1);
  return rows[0] ?? null;
}

/** Creates the settings row on first launch, with safe defaults (dark mono, all modules on). */
export async function createDefaultPreferences(userId: string, language: Language): Promise<void> {
  await getDb()
    .insert(preferences)
    .values({
      ...newRecordFields(userId),
      language,
      colorScheme: 'dark',
      styleVariant: 'mono',
      unitSystem: 'metric',
      timeZone: deviceTimeZone(),
      enabledModules: [...APP_MODULES],
    })
    .onConflictDoNothing();
}

export async function updatePreferences(userId: string, patch: PreferencesPatch): Promise<void> {
  await getDb()
    .update(preferences)
    .set({ ...patch, ...touchFields() })
    .where(eq(preferences.userId, userId));
}
