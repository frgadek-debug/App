import { useUserId } from '@/shared/auth';
import { habitCompletions, habits } from '@/shared/db/schema/habits';
import { useDbQuery } from '@/shared/db/useDbQuery';
import type { DateKey } from '@/shared/lib/date';

import { listHabitsForDay } from '../data/habits.repository';

export function useHabitsForDay(date: DateKey) {
  const userId = useUserId();
  return useDbQuery(`habits:${userId}:${date}`, () => listHabitsForDay(userId, date), [
    habits,
    habitCompletions,
  ]);
}
