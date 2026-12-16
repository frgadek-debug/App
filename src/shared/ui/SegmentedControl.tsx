import { Pressable, StyleSheet, View } from 'react-native';

import { type Theme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

export interface SegmentOption<T extends string> {
  value: T;
  label: string;
}

export interface SegmentedControlProps<T extends string> {
  options: readonly SegmentOption<T>[];
  value: T;
  onChange: (value: T) => void;
  accessibilityLabel?: string;
}

/** Active option is an accent pill, the others stay on the surface color. */
export function SegmentedControl<T extends string>({
  options,
  value,
  onChange,
  accessibilityLabel,
}: SegmentedControlProps<T>) {
  const styles = useThemedStyles(createStyles);

  return (
    <View style={styles.track} accessibilityRole="tablist" accessibilityLabel={accessibilityLabel}>
      {options.map((option) => {
        const selected = option.value === value;
        return (
          <Pressable
            key={option.value}
            onPress={() => onChange(option.value)}
            accessibilityRole="tab"
            accessibilityState={{ selected }}
            style={[styles.segment, selected && styles.selected]}
          >
            <AppText variant="captionStrong" tone={selected ? 'onAccent' : 'secondary'}>
              {option.label}
            </AppText>
          </Pressable>
        );
      })}
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    track: {
      flexDirection: 'row',
      backgroundColor: t.colors.surface,
      borderRadius: t.radius.pill,
      padding: t.space.xxs,
      gap: t.space.xxs,
    },
    segment: {
      flex: 1,
      minHeight: t.touchTarget - t.space.xs,
      borderRadius: t.radius.pill,
      alignItems: 'center',
      justifyContent: 'center',
      paddingHorizontal: t.space.sm,
    },
    selected: { backgroundColor: t.colors.accent },
  });
