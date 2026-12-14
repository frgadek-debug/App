import type { TFunction } from 'i18next';

import { type DateKey, dayOfMonth, isoWeekday, monthIndex, year } from '@/shared/lib/date';

/** "poniedziałek, 14 grudnia" / "Monday, December 14". */
export function formatDayLong(key: DateKey, t: TFunction): string {
  const weekdays = t('date.weekdaysLong', { returnObjects: true });
  const months = t('date.monthsGenitive', { returnObjects: true });
  return t('date.dayLong', {
    weekday: weekdays[isoWeekday(key) - 1] ?? '',
    day: dayOfMonth(key),
    month: months[monthIndex(key)] ?? '',
  });
}

/** "Grudzień 2026". */
export function formatMonthYear(key: DateKey, t: TFunction): string {
  const months = t('date.months', { returnObjects: true });
  return `${months[monthIndex(key)] ?? ''} ${year(key)}`;
}

/** "Pn" … "Nd" for an ISO weekday (1 = Monday). */
export function weekdayShort(weekday: number, t: TFunction): string {
  const names = t('date.weekdaysShort', { returnObjects: true });
  return names[weekday - 1] ?? '';
}
