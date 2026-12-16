import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';

import { formatDayLong } from '@/shared/i18n';
import { type DateKey, dayPeriod } from '@/shared/lib/date';
import { AppText } from '@/shared/ui';

/** "Dzień dobry" + full date for today; just the date for other days. */
export function DayGreeting({ date, isToday }: { date: DateKey; isToday: boolean }) {
  const { t } = useTranslation();
  const dateLabel = formatDayLong(date, t);

  return (
    <View style={styles.root}>
      <AppText variant="display" accessibilityRole="header">
        {isToday ? t(`greeting.${dayPeriod()}`) : dateLabel}
      </AppText>
      {isToday && <AppText tone="secondary">{dateLabel}</AppText>}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { gap: 2 },
});
