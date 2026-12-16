import {
  addDays,
  addMonths,
  type DateKey,
  dayPeriod,
  isDateKey,
  isoWeekday,
  isTimeOfDay,
  monthGrid,
  startOfWeek,
  toDateKey,
  weekDays,
} from './date';

const key = (value: string) => value as DateKey;

describe('date model', () => {
  it('formats local dates as YYYY-MM-DD', () => {
    expect(toDateKey(new Date(2026, 11, 14, 23, 59))).toBe('2026-12-14');
    expect(toDateKey(new Date(2026, 0, 5))).toBe('2026-01-05');
  });

  it('validates date keys, including impossible days', () => {
    expect(isDateKey('2026-12-14')).toBe(true);
    expect(isDateKey('2026-02-30')).toBe(false);
    expect(isDateKey('2026-2-3')).toBe(false);
    expect(isDateKey(undefined)).toBe(false);
  });

  it('adds days across month, year and DST boundaries', () => {
    expect(addDays(key('2026-12-31'), 1)).toBe('2027-01-01');
    expect(addDays(key('2026-03-01'), -1)).toBe('2026-02-28');
    expect(addDays(key('2026-03-28'), 2)).toBe('2026-03-30');
    expect(addDays(key('2026-10-24'), 2)).toBe('2026-10-26');
  });

  it('uses ISO weekdays with Monday-first weeks', () => {
    expect(isoWeekday(key('2026-12-14'))).toBe(1);
    expect(isoWeekday(key('2026-12-20'))).toBe(7);
    expect(startOfWeek(key('2026-12-20'))).toBe('2026-12-14');
    expect(weekDays(key('2026-12-16'))).toEqual([
      '2026-12-14',
      '2026-12-15',
      '2026-12-16',
      '2026-12-17',
      '2026-12-18',
      '2026-12-19',
      '2026-12-20',
    ]);
  });

  it('builds a month grid of full weeks', () => {
    const grid = monthGrid(key('2026-12-14'));
    expect(grid).toHaveLength(5);
    expect(grid[0]?.[0]).toBe('2026-11-30');
    expect(grid[4]?.[6]).toBe('2027-01-03');
    grid.forEach((week) => expect(week).toHaveLength(7));
  });

  it('moves between months from the first day', () => {
    expect(addMonths(key('2026-01-31'), 1)).toBe('2026-02-01');
    expect(addMonths(key('2026-01-15'), -1)).toBe('2025-12-01');
  });

  it('validates times of day', () => {
    expect(isTimeOfDay('07:30')).toBe(true);
    expect(isTimeOfDay('23:59')).toBe(true);
    expect(isTimeOfDay('24:00')).toBe(false);
    expect(isTimeOfDay('7:30')).toBe(false);
  });

  it('names the part of the day for greetings', () => {
    expect(dayPeriod(new Date(2026, 0, 1, 8))).toBe('morning');
    expect(dayPeriod(new Date(2026, 0, 1, 13))).toBe('afternoon');
    expect(dayPeriod(new Date(2026, 0, 1, 20))).toBe('evening');
  });
});
