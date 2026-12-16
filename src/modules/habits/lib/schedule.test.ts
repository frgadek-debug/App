import type { DateKey } from '@/shared/lib/date';

import { isScheduledOn } from './schedule';

describe('habit schedule', () => {
  it('matches ISO weekdays', () => {
    const monday = '2026-12-14' as DateKey;
    const sunday = '2026-12-20' as DateKey;
    expect(isScheduledOn([1, 3, 5], monday)).toBe(true);
    expect(isScheduledOn([1, 3, 5], sunday)).toBe(false);
    expect(isScheduledOn([1, 2, 3, 4, 5, 6, 7], sunday)).toBe(true);
  });
});
