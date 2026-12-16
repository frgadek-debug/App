import { and, asc, eq, isNull } from 'drizzle-orm';

import { getDb } from '@/shared/db/client';
import { habitCompletions, habits } from '@/shared/db/schema/habits';
import { newRecordFields, softDeleteFields, touchFields } from '@/shared/db/sync';
import type { DateKey } from '@/shared/lib/date';

import { isScheduledOn } from '../lib/schedule';

export type Habit = typeof habits.$inferSelect;

export interface HabitForDay {
  habit: Habit;
  completed: boolean;
}

/** Active habits due on `date`, each with its completion state for that day. */
export async function listHabitsForDay(userId: string, date: DateKey): Promise<HabitForDay[]> {
  const [activeHabits, completions] = await Promise.all([
    getDb()
      .select()
      .from(habits)
      .where(and(eq(habits.userId, userId), isNull(habits.deletedAt), isNull(habits.archivedAt)))
      .orderBy(asc(habits.sortOrder), asc(habits.createdAt)),
    getDb()
      .select({ habitId: habitCompletions.habitId })
      .from(habitCompletions)
      .where(
        and(
          eq(habitCompletions.userId, userId),
          eq(habitCompletions.date, date),
          isNull(habitCompletions.deletedAt),
        ),
      ),
  ]);

  const done = new Set(completions.map((row) => row.habitId));
  return activeHabits
    .filter((habit) => isScheduledOn(habit.weekdays, date))
    .map((habit) => ({ habit, completed: done.has(habit.id) }));
}

/** One-tap tick: creates, restores or soft-deletes the completion of `habitId` on `date`. */
export async function setHabitCompleted(
  userId: string,
  habitId: string,
  date: DateKey,
  completed: boolean,
): Promise<void> {
  const existing = await getDb()
    .select({ id: habitCompletions.id })
    .from(habitCompletions)
    .where(and(eq(habitCompletions.habitId, habitId), eq(habitCompletions.date, date)))
    .limit(1);
  const row = existing[0];

  if (!row) {
    if (completed) {
      await getDb().insert(habitCompletions).values({ ...newRecordFields(userId), habitId, date, value: 1 });
    }
    return;
  }

  await getDb()
    .update(habitCompletions)
    .set(completed ? { deletedAt: null, ...touchFields() } : softDeleteFields())
    .where(eq(habitCompletions.id, row.id));
}
