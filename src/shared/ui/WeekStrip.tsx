import { useTranslation } from 'react-i18next';
import { Pressable, StyleSheet, View } from 'react-native';

import { formatDayLong, weekdayShort } from '@/shared/i18n';
import { type DateKey, dayOfMonth, isoWeekday, weekDays } from '@/shared/lib/date';
import { type Theme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

export interface WeekStripProps {
  /** Selected day; the strip shows its week (Monday → Sunday). */
  selected: DateKey;
  today: DateKey;
  onSelect: (day: DateKey) => void;
  /** Days that have at least one item get a small dot. */
  markedDays?: ReadonlySet<DateKey>;
}

/** Seven day chips; the selected day is an accent pill. */
export function WeekStrip({ selected, today, onSelect, markedDays }: WeekStripProps) {
  const { t } = useTranslation();
  const styles = useThemedStyles(createStyles);

  return (
    <View style={styles.row}>
      {weekDays(selected).map((day) => {
        const isSelected = day === selected;
        const isToday = day === today;
        return (
          <Pressable
            key={day}
            onPress={() => onSelect(day)}
            accessibilityRole="button"
            accessibilityLabel={formatDayLong(day, t)}
            accessibilityState={{ selected: isSelected }}
            style={[styles.chip, isSelected && styles.selected]}
          >
            <AppText variant="caption" tone={isSelected ? 'onAccent' : 'secondary'}>
              {weekdayShort(isoWeekday(day), t)}
            </AppText>
            <AppText
              variant={isToday ? 'bodyStrong' : 'body'}
              tone={isSelected ? 'onAccent' : 'primary'}
            >
              {dayOfMonth(day)}
            </AppText>
            <View
              style={[
                styles.dot,
                markedDays?.has(day) && (isSelected ? styles.dotOnAccent : styles.dotVisible),
              ]}
            />
          </Pressable>
        );
      })}
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    row: { flexDirection: 'row', gap: t.space.xxs },
    chip: {
      flex: 1,
      alignItems: 'center',
      gap: 2,
      paddingVertical: t.space.xs,
      borderRadius: t.radius.pill,
      minHeight: t.touchTarget,
    },
    selected: { backgroundColor: t.colors.accent },
    dot: { width: 4, height: 4, borderRadius: 2, backgroundColor: 'transparent' },
    dotVisible: { backgroundColor: t.colors.textSecondary },
    dotOnAccent: { backgroundColor: t.colors.onAccent },
  });
