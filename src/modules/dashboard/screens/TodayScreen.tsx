import { useState } from 'react';

import { type DateKey, todayKey } from '@/shared/lib/date';

import { DayView } from '../components/DayView';

/** "Dziś" tab. The week strip lets you peek at other days without leaving the tab. */
export function TodayScreen() {
  const [date, setDate] = useState<DateKey>(todayKey());
  return <DayView date={date} onSelectDate={setDate} />;
}
