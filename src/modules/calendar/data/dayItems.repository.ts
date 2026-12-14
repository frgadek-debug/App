import { and, asc, between, count, eq, isNull, sql } from 'drizzle-orm';

import { getDb } from '@/shared/db/client';
import { dayItems } from '@/shared/db/schema/dayItems';
import type { DayItemStatus } from '@/shared/db/schema/enums';
import { newRecordFields, touchFields } from '@/shared/db/sync';
import { type DateKey, nowIso, type TimeOfDay } from '@/shared/lib/date';

export type DayItem = typeof dayItems.$inferSelect;

/** Items of one day: timed ones first (by start time), then "any time" items in creation order. */
export async function listDayItems(userId: string, date: DateKey): Promise<DayItem[]> {
  return getDb()
    .select()
    .from(dayItems)
    .where(and(eq(dayItems.userId, userId), eq(dayItems.date, date), isNull(dayItems.deletedAt)))
    .orderBy(sql`${dayItems.startTime} IS NULL`, asc(dayItems.startTime), asc(dayItems.createdAt));
}

/** Number of items per day in a date range (calendar dots). */
export async function countDayItemsByDate(
  userId: string,
  from: DateKey,
  to: DateKey,
): Promise<Map<DateKey, number>> {
  const rows = await getDb()
    .select({ date: dayItems.date, total: count() })
    .from(dayItems)
    .where(and(eq(dayItems.userId, userId), between(dayItems.date, from, to), isNull(dayItems.deletedAt)))
    .groupBy(dayItems.date);
  return new Map(rows.map((row) => [row.date as DateKey, row.total]));
}

export interface NewTask {
  date: DateKey;
  title: string;
  startTime: TimeOfDay | null;
}

export async function createTask(userId: string, task: NewTask): Promise<string> {
  const fields = newRecordFields(userId);
  await getDb().insert(dayItems).values({
    ...fields,
    date: task.date,
    title: task.title,
    startTime: task.startTime,
    type: 'task',
    status: 'planned',
  });
  return fields.id;
}

export async function setDayItemStatus(userId: string, id: string, status: DayItemStatus): Promise<void> {
  await getDb()
    .update(dayItems)
    .set({ status, completedAt: status === 'done' ? nowIso() : null, ...touchFields() })
    .where(and(eq(dayItems.id, id), eq(dayItems.userId, userId)));
}
