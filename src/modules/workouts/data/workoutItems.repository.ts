import { and, asc, eq, isNull } from 'drizzle-orm';

import { getDb } from '@/shared/db/client';
import { dayItems } from '@/shared/db/schema/dayItems';
import type { DateKey } from '@/shared/lib/date';

export type WorkoutDayItem = typeof dayItems.$inferSelect;

/** Workouts planned on a day (they live on the shared day timeline). */
export async function listWorkoutsForDay(userId: string, date: DateKey): Promise<WorkoutDayItem[]> {
  return getDb()
    .select()
    .from(dayItems)
    .where(
      and(
        eq(dayItems.userId, userId),
        eq(dayItems.date, date),
        eq(dayItems.type, 'workout'),
        isNull(dayItems.deletedAt),
      ),
    )
    .orderBy(asc(dayItems.startTime));
}
