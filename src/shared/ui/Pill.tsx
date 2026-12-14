import { Pressable, StyleSheet, View } from 'react-native';

import { type Theme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

export interface PillProps {
  label: string;
  active?: boolean;
  onPress?: () => void;
  testID?: string;
}

/** Rounded label: active pills use the accent color, inactive ones the surface color. */
export function Pill({ label, active = false, onPress, testID }: PillProps) {
  const styles = useThemedStyles(createStyles);
  const content = (
    <AppText variant="captionStrong" tone={active ? 'onAccent' : 'secondary'}>
      {label}
    </AppText>
  );

  if (!onPress) {
    return <View style={[styles.pill, active && styles.active]}>{content}</View>;
  }

  return (
    <Pressable
      testID={testID}
      onPress={onPress}
      accessibilityRole="button"
      accessibilityState={{ selected: active }}
      style={({ pressed }) => [styles.pill, styles.touchable, active && styles.active, pressed && styles.pressed]}
    >
      {content}
    </Pressable>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    pill: {
      borderRadius: t.radius.pill,
      paddingHorizontal: t.space.md,
      paddingVertical: t.space.xs,
      backgroundColor: t.colors.surface,
      alignItems: 'center',
      justifyContent: 'center',
    },
    touchable: { minHeight: t.touchTarget },
    active: { backgroundColor: t.colors.accent },
    pressed: { opacity: 0.8 },
  });
