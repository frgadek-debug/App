import { StyleSheet, View } from 'react-native';

import { type HabitColorKey, HABIT_COLOR_KEYS, type Theme, useTheme, useThemedStyles } from '@/shared/theme';
import { AppText, Checkbox } from '@/shared/ui';

import type { Habit } from '../data/habits.repository';

interface HabitTileProps {
  habit: Habit;
  completed: boolean;
  onToggle: () => void;
  checkLabel: string;
}

const isHabitColorKey = (key: string): key is HabitColorKey =>
  (HABIT_COLOR_KEYS as readonly string[]).includes(key);

/** Habit row: color marker, name, optional target and a one-tap checkbox. */
export function HabitTile({ habit, completed, onToggle, checkLabel }: HabitTileProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);
  const color = isHabitColorKey(habit.colorKey) ? theme.colors.habit[habit.colorKey] : theme.colors.accent;
  const target =
    habit.targetValue !== null ? `${completed ? habit.targetValue : 0} / ${habit.targetValue} ${habit.targetUnit ?? ''}` : null;

  return (
    <View style={styles.tile}>
      <View style={[styles.marker, { backgroundColor: color }]} />
      <View style={styles.text}>
        <AppText variant="bodyStrong">{habit.name}</AppText>
        {target && (
          <AppText variant="caption" tone="secondary">
            {target.trim()}
          </AppText>
        )}
      </View>
      <Checkbox checked={completed} onToggle={onToggle} accessibilityLabel={checkLabel} />
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    tile: {
      flexDirection: 'row',
      alignItems: 'center',
      gap: t.space.sm,
      backgroundColor: t.colors.surface,
      borderRadius: t.radius.tile,
      paddingLeft: t.space.md,
      paddingRight: t.space.xxs,
      minHeight: 56,
    },
    marker: { width: 10, height: 10, borderRadius: 5 },
    text: { flex: 1 },
  });
