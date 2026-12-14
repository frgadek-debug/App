import { useRouter } from 'expo-router';
import { CalendarDays, Plus } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';

import { DayTimeline } from '@/modules/calendar';
import { HabitsDaySection } from '@/modules/habits';
import { NutritionDayCard } from '@/modules/nutrition';
import { WorkoutDayCard } from '@/modules/workouts';
import { formatDayLong } from '@/shared/i18n';
import { type DateKey, todayKey } from '@/shared/lib/date';
import { Button, type HeaderAction, Screen, ScreenHeader, WeekStrip } from '@/shared/ui';

import { DayGreeting } from './DayGreeting';

interface DayViewProps {
  date: DateKey;
  onSelectDate: (date: DateKey) => void;
  /** Modal-like presentation for days opened from the calendar. */
  leading?: HeaderAction;
}

/**
 * The Daily Hub: the same view for today and for any calendar day.
 * It only composes the public widgets of each module; it owns no data itself.
 */
export function DayView({ date, onSelectDate, leading }: DayViewProps) {
  const { t } = useTranslation();
  const router = useRouter();
  const today = todayKey();
  const isToday = date === today;

  return (
    <Screen
      testID="day-view"
      header={
        <ScreenHeader
          title={isToday ? t('common.today') : formatDayLong(date, t)}
          leading={leading}
          action={{
            icon: CalendarDays,
            label: t('tabs.calendar'),
            onPress: () => router.push('/calendar'),
          }}
        />
      }
      footer={
        <Button
          label={t('common.add')}
          icon={Plus}
          onPress={() => router.push({ pathname: '/add-task', params: { date } })}
          testID="day-add"
        />
      }
    >
      <DayGreeting date={date} isToday={isToday} />
      <WeekStrip selected={date} today={today} onSelect={onSelectDate} />
      <NutritionDayCard date={date} />
      <WorkoutDayCard date={date} />
      <HabitsDaySection date={date} />
      <DayTimeline date={date} />
    </Screen>
  );
}
