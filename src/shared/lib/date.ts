/**
 * Shared date model.
 *
 * Every record that belongs to a calendar day stores a `DateKey` ("YYYY-MM-DD"),
 * interpreted in the user's local time zone. Moments in time (createdAt, finishedAt…)
 * are stored as ISO 8601 UTC strings. Keeping both apart makes "what happened on
 * a given day" a simple string comparison, independent of time zone offsets.
 */

/** Calendar day in the user's local time zone, formatted as "YYYY-MM-DD". */
export type DateKey = string & { readonly __brand: 'DateKey' };

/** ISO weekday: 1 = Monday … 7 = Sunday. */
export type IsoWeekday = 1 | 2 | 3 | 4 | 5 | 6 | 7;

/** Time of day, formatted as "HH:mm" (24h). */
export type TimeOfDay = string & { readonly __brand: 'TimeOfDay' };

const DATE_KEY_PATTERN = /^(\d{4})-(\d{2})-(\d{2})$/;
const TIME_PATTERN = /^([01]\d|2[0-3]):([0-5]\d)$/;

const pad = (value: number): string => String(value).padStart(2, '0');

export function toDateKey(date: Date): DateKey {
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}` as DateKey;
}

export function isDateKey(value: unknown): value is DateKey {
  if (typeof value !== 'string') return false;
  const match = DATE_KEY_PATTERN.exec(value);
  if (!match) return false;
  const [, y, m, d] = match;
  const date = new Date(Number(y), Number(m) - 1, Number(d));
  return toDateKey(date) === value;
}

/** Returns local midnight of the given day. */
export function parseDateKey(key: DateKey): Date {
  const [y, m, d] = key.split('-').map(Number) as [number, number, number];
  return new Date(y, m - 1, d);
}

export function todayKey(now: Date = new Date()): DateKey {
  return toDateKey(now);
}

export function addDays(key: DateKey, days: number): DateKey {
  const date = parseDateKey(key);
  date.setDate(date.getDate() + days);
  return toDateKey(date);
}

export function isoWeekday(key: DateKey): IsoWeekday {
  const day = parseDateKey(key).getDay();
  return (day === 0 ? 7 : day) as IsoWeekday;
}

/** Monday of the week containing `key`. */
export function startOfWeek(key: DateKey): DateKey {
  return addDays(key, 1 - isoWeekday(key));
}

/** The 7 days (Monday → Sunday) of the week containing `key`. */
export function weekDays(key: DateKey): DateKey[] {
  const monday = startOfWeek(key);
  return Array.from({ length: 7 }, (_, i) => addDays(monday, i));
}

export function startOfMonth(key: DateKey): DateKey {
  return `${key.slice(0, 7)}-01` as DateKey;
}

export function addMonths(key: DateKey, months: number): DateKey {
  const date = parseDateKey(startOfMonth(key));
  date.setMonth(date.getMonth() + months);
  return toDateKey(date);
}

export function isSameMonth(a: DateKey, b: DateKey): boolean {
  return a.slice(0, 7) === b.slice(0, 7);
}

/**
 * Weeks (Monday-first) covering the whole month of `key`.
 * Days from adjacent months are included so every row has 7 days.
 */
export function monthGrid(key: DateKey): DateKey[][] {
  const first = startOfMonth(key);
  const weeks: DateKey[][] = [];
  let cursor = startOfWeek(first);
  do {
    const week = Array.from({ length: 7 }, (_, i) => addDays(cursor, i));
    weeks.push(week);
    cursor = addDays(cursor, 7);
  } while (isSameMonth(cursor, first));
  return weeks;
}

export function dayOfMonth(key: DateKey): number {
  return Number(key.slice(8, 10));
}

/** 0-based month index (0 = January). */
export function monthIndex(key: DateKey): number {
  return Number(key.slice(5, 7)) - 1;
}

export function year(key: DateKey): number {
  return Number(key.slice(0, 4));
}

export function isTimeOfDay(value: unknown): value is TimeOfDay {
  return typeof value === 'string' && TIME_PATTERN.test(value);
}

/** Current moment as ISO 8601 UTC string, used for createdAt/updatedAt. */
export function nowIso(now: Date = new Date()): string {
  return now.toISOString();
}

export type DayPeriod = 'morning' | 'afternoon' | 'evening';

export function dayPeriod(now: Date = new Date()): DayPeriod {
  const hour = now.getHours();
  if (hour < 12) return 'morning';
  if (hour < 18) return 'afternoon';
  return 'evening';
}

/** IANA time zone of the device, e.g. "Europe/Warsaw". */
export function deviceTimeZone(): string {
  return Intl.DateTimeFormat().resolvedOptions().timeZone;
}
