import { ChevronRight } from 'lucide-react-native';
import type { PropsWithChildren, ReactNode } from 'react';
import { Pressable, type StyleProp, StyleSheet, View, type ViewStyle } from 'react-native';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

export interface CardProps extends PropsWithChildren {
  title?: string;
  /** Optional element next to the title (e.g. a badge). */
  trailing?: ReactNode;
  /** Makes the whole card tappable; a chevron then ends the header. */
  onPress?: () => void;
  accessibilityLabel?: string;
  style?: StyleProp<ViewStyle>;
  testID?: string;
}

/** Bordered card (no shadows). The whole card is the touch target when `onPress` is set. */
export function Card({ title, trailing, onPress, accessibilityLabel, style, testID, children }: CardProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);

  const header =
    title || trailing || onPress ? (
      <View style={styles.header}>
        {title ? (
          <AppText variant="bodyStrong" style={styles.title}>
            {title}
          </AppText>
        ) : (
          <View style={styles.title} />
        )}
        {trailing}
        {onPress && <ChevronRight size={20} color={theme.colors.textSecondary} strokeWidth={theme.iconStroke} />}
      </View>
    ) : null;

  if (!onPress) {
    return (
      <View testID={testID} style={[styles.card, style]}>
        {header}
        {children}
      </View>
    );
  }

  return (
    <Pressable
      testID={testID}
      onPress={onPress}
      accessibilityRole="button"
      accessibilityLabel={accessibilityLabel ?? title}
      style={({ pressed }) => [styles.card, pressed && styles.pressed, style]}
    >
      {header}
      {children}
    </Pressable>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    card: {
      backgroundColor: t.colors.card,
      borderRadius: t.radius.card,
      borderWidth: t.borderWidth,
      borderColor: t.colors.border,
      padding: t.space.md,
      gap: t.space.sm,
    },
    header: { flexDirection: 'row', alignItems: 'center', gap: t.space.xs },
    title: { flex: 1 },
    pressed: { backgroundColor: t.colors.surface },
  });
