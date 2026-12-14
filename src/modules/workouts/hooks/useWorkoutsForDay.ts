import { useUserId } from '@/shared/auth';
import { dayItems } from '@/shared/db/schema/dayItems';
import { useDbQuery } from '@/shared/db/useDbQuery';
import type { DateKey } from '@/shared/lib/date';

import { listWorkoutsForDay } from '../data/workoutItems.repository';

export function useWorkoutsForDay(date: DateKey) {
  const userId = useUserId();
  return useDbQuery(`workouts-day:${userId}:${date}`, () => listWorkoutsForDay(userId, date), [dayItems]);
}
