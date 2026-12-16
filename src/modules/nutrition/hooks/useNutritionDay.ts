import { useUserId } from '@/shared/auth';
import { mealEntries } from '@/shared/db/schema/nutrition';
import { dailyGoals } from '@/shared/db/schema/user';
import { useDbQuery } from '@/shared/db/useDbQuery';
import type { DateKey } from '@/shared/lib/date';

import { getNutritionDay } from '../data/nutrition.repository';

export function useNutritionDay(date: DateKey) {
  const userId = useUserId();
  return useDbQuery(`nutrition-day:${userId}:${date}`, () => getNutritionDay(userId, date), [
    mealEntries,
    dailyGoals,
  ]);
}
