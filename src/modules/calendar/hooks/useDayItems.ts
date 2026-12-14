import { useUserId } from '@/shared/auth';
import { dayItems } from '@/shared/db/schema/dayItems';
import { useDbQuery } from '@/shared/db/useDbQuery';
import type { DateKey } from '@/shared/lib/date';

import { countDayItemsByDate, listDayItems } from '../data/dayItems.repository';

export function useDayItems(date: DateKey) {
  const userId = useUserId();
  return useDbQuery(`day-items:${userId}:${date}`, () => listDayItems(userId, date), [dayItems]);
}

/** Days in [from, to] that have at least one item. */
export function useMarkedDays(from: DateKey, to: DateKey) {
  const userId = useUserId();
  const query = useDbQuery(
    `day-item-counts:${userId}:${from}:${to}`,
    () => countDayItemsByDate(userId, from, to),
    [dayItems],
  );
  return new Set(query.data?.keys() ?? []);
}
