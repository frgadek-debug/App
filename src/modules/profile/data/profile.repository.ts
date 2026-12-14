import { and, eq, isNull } from 'drizzle-orm';

import { getDb } from '@/shared/db/client';
import type { Goal } from '@/shared/db/schema/enums';
import { profiles } from '@/shared/db/schema/user';
import { newRecordFields, touchFields } from '@/shared/db/sync';

export type Profile = typeof profiles.$inferSelect;

export async function findProfile(userId: string): Promise<Profile | null> {
  const rows = await getDb()
    .select()
    .from(profiles)
    .where(and(eq(profiles.userId, userId), isNull(profiles.deletedAt)))
    .limit(1);
  return rows[0] ?? null;
}

/** Saves the goal from onboarding (creates the profile on first use). */
export async function saveGoal(userId: string, goal: Goal): Promise<void> {
  const existing = await findProfile(userId);
  if (existing) {
    await getDb().update(profiles).set({ goal, ...touchFields() }).where(eq(profiles.id, existing.id));
    return;
  }
  await getDb().insert(profiles).values({ ...newRecordFields(userId), goal });
}
