import { and, desc, eq, isNull, lte, sum } from 'drizzle-orm';

import { getDb } from '@/shared/db/client';
import { mealEntries } from '@/shared/db/schema/nutrition';
import { dailyGoals } from '@/shared/db/schema/user';
import type { DateKey } from '@/shared/lib/date';

export type DailyGoals = typeof dailyGoals.$inferSelect;

export interface NutritionTotals {
  kcal: number;
  proteinG: number;
  fatG: number;
  carbsG: number;
}

export interface NutritionDay {
  totals: NutritionTotals;
  goals: DailyGoals | null;
}

const toNumber = (value: string | number | null) => (value === null ? 0 : Number(value));

export async function getDayTotals(userId: string, date: DateKey): Promise<NutritionTotals> {
  const rows = await getDb()
    .select({
      kcal: sum(mealEntries.kcal),
      proteinG: sum(mealEntries.proteinG),
      fatG: sum(mealEntries.fatG),
      carbsG: sum(mealEntries.carbsG),
    })
    .from(mealEntries)
    .where(and(eq(mealEntries.userId, userId), eq(mealEntries.date, date), isNull(mealEntries.deletedAt)));
  const row = rows[0];
  return {
    kcal: toNumber(row?.kcal ?? null),
    proteinG: toNumber(row?.proteinG ?? null),
    fatG: toNumber(row?.fatG ?? null),
    carbsG: toNumber(row?.carbsG ?? null),
  };
}

/** Goals in force on `date`: the latest row that started on or before it. */
export async function getGoalsForDate(userId: string, date: DateKey): Promise<DailyGoals | null> {
  const rows = await getDb()
    .select()
    .from(dailyGoals)
    .where(and(eq(dailyGoals.userId, userId), lte(dailyGoals.effectiveFrom, date), isNull(dailyGoals.deletedAt)))
    .orderBy(desc(dailyGoals.effectiveFrom))
    .limit(1);
  return rows[0] ?? null;
}

export async function getNutritionDay(userId: string, date: DateKey): Promise<NutritionDay> {
  const [totals, goals] = await Promise.all([getDayTotals(userId, date), getGoalsForDate(userId, date)]);
  return { totals, goals };
}
