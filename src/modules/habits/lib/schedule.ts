import type { IsoWeekdayList } from '@/shared/db/schema/types';
import { type DateKey, isoWeekday } from '@/shared/lib/date';

/** True when a habit with these weekdays is due on `date`. */
export function isScheduledOn(weekdays: IsoWeekdayList, date: DateKey): boolean {
  return weekdays.includes(isoWeekday(date));
}
