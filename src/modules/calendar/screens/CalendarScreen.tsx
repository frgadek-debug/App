import { useRouter } from 'expo-router';
import { CalendarCheck, ChevronLeft, ChevronRight } from 'lucide-react-native';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';

import { formatMonthYear } from '@/shared/i18n';
import {
  addDays,
  addMonths,
  type DateKey,
  monthGrid,
  startOfWeek,
  todayKey,
} from '@/shared/lib/date';
import { AppText, IconButton, Screen, ScreenHeader, SegmentedControl, WeekStrip } from '@/shared/ui';

import { MonthGrid } from '../components/MonthGrid';
import { useMarkedDays } from '../hooks/useDayItems';

type CalendarMode = 'week' | 'month';

/** Day switcher: tapping any date opens the same view as Today, for that date. */
export function CalendarScreen() {
  const { t } = useTranslation();
  const router = useRouter();
  const today = todayKey();
  const [mode, setMode] = useState<CalendarMode>('month');
  const [selected, setSelected] = useState<DateKey>(today);

  const grid = monthGrid(selected);
  const firstWeek = grid[0] ?? [];
  const lastWeek = grid[grid.length - 1] ?? [];
  const markedDays = useMarkedDays(firstWeek[0] ?? selected, lastWeek[6] ?? selected);

  const openDay = (day: DateKey) => {
    setSelected(day);
    router.push({ pathname: '/day/[date]', params: { date: day } });
  };

  const step = (direction: -1 | 1) =>
    setSelected((current) =>
      mode === 'month' ? addMonths(current, direction) : addDays(startOfWeek(current), direction * 7),
    );

  return (
    <Screen
      header={
        <ScreenHeader
          title={t('calendar.title')}
          action={{ icon: CalendarCheck, label: t('common.today'), onPress: () => setSelected(today) }}
        />
      }
    >
      <SegmentedControl
        options={[
          { value: 'week', label: t('calendar.week') },
          { value: 'month', label: t('calendar.month') },
        ]}
        value={mode}
        onChange={setMode}
      />
      <View style={styles.navigation}>
        <IconButton
          icon={ChevronLeft}
          variant="ghost"
          accessibilityLabel={mode === 'month' ? t('calendar.previousMonth') : t('calendar.previousWeek')}
          onPress={() => step(-1)}
        />
        <AppText variant="title" align="center" style={styles.monthTitle}>
          {formatMonthYear(selected, t)}
        </AppText>
        <IconButton
          icon={ChevronRight}
          variant="ghost"
          accessibilityLabel={mode === 'month' ? t('calendar.nextMonth') : t('calendar.nextWeek')}
          onPress={() => step(1)}
        />
      </View>
      {mode === 'month' ? (
        <MonthGrid month={selected} selected={selected} today={today} markedDays={markedDays} onSelect={openDay} />
      ) : (
        <WeekStrip selected={selected} today={today} markedDays={markedDays} onSelect={openDay} />
      )}
    </Screen>
  );
}

const styles = StyleSheet.create({
  navigation: { flexDirection: 'row', alignItems: 'center' },
  monthTitle: { flex: 1 },
});
