import { useTranslation } from 'react-i18next';
import { Pressable, StyleSheet, View } from 'react-native';

import { formatDayLong, weekdayShort } from '@/shared/i18n';
import { type DateKey, dayOfMonth, isSameMonth, monthGrid } from '@/shared/lib/date';
import { type Theme, useThemedStyles } from '@/shared/theme';
import { AppText } from '@/shared/ui';

interface MonthGridProps {
  /** Any day inside the month to display. */
  month: DateKey;
  selected: DateKey;
  today: DateKey;
  markedDays: ReadonlySet<DateKey>;
  onSelect: (day: DateKey) => void;
}

const WEEKDAYS = [1, 2, 3, 4, 5, 6, 7] as const;

/** Month view: Monday-first weeks, a dot under days that have items. */
export function MonthGrid({ month, selected, today, markedDays, onSelect }: MonthGridProps) {
  const { t } = useTranslation();
  const styles = useThemedStyles(createStyles);

  return (
    <View style={styles.root}>
      <View style={styles.row}>
        {WEEKDAYS.map((weekday) => (
          <AppText key={weekday} variant="caption" tone="secondary" align="center" style={styles.cell}>
            {weekdayShort(weekday, t)}
          </AppText>
        ))}
      </View>
      {monthGrid(month).map((week) => (
        <View key={week[0]} style={styles.row}>
          {week.map((day) => {
            const inMonth = isSameMonth(day, month);
            const isSelected = day === selected;
            return (
              <Pressable
                key={day}
                onPress={() => onSelect(day)}
                accessibilityRole="button"
                accessibilityLabel={formatDayLong(day, t)}
                accessibilityState={{ selected: isSelected }}
                style={styles.cell}
              >
                <View style={[styles.day, day === today && styles.today, isSelected && styles.selected]}>
                  <AppText
                    variant={day === today ? 'bodyStrong' : 'body'}
                    tone={isSelected ? 'onAccent' : inMonth ? 'primary' : 'secondary'}
                  >
                    {dayOfMonth(day)}
                  </AppText>
                </View>
                <View style={[styles.dot, markedDays.has(day) && styles.dotVisible]} />
              </Pressable>
            );
          })}
        </View>
      ))}
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    root: { gap: t.space.xxs },
    row: { flexDirection: 'row' },
    cell: { flex: 1, alignItems: 'center', minHeight: t.touchTarget + t.space.xs, gap: 2 },
    day: {
      width: 40,
      height: 40,
      borderRadius: t.radius.pill,
      alignItems: 'center',
      justifyContent: 'center',
    },
    today: { borderWidth: t.borderWidth, borderColor: t.colors.textSecondary },
    selected: { backgroundColor: t.colors.accent, borderColor: t.colors.accent },
    dot: { width: 4, height: 4, borderRadius: 2 },
    dotVisible: { backgroundColor: t.colors.textSecondary },
  });
