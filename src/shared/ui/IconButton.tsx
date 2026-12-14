import type { LucideIcon } from 'lucide-react-native';
import { Pressable, StyleSheet } from 'react-native';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';

export interface IconButtonProps {
  icon: LucideIcon;
  onPress: () => void;
  /** Required: icon-only buttons need a spoken label. */
  accessibilityLabel: string;
  variant?: 'surface' | 'ghost' | 'accent';
  disabled?: boolean;
  testID?: string;
}

/** Round 44×44 button holding a single outline icon. */
export function IconButton({
  icon: Icon,
  onPress,
  accessibilityLabel,
  variant = 'surface',
  disabled = false,
  testID,
}: IconButtonProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);
  const color = variant === 'accent' ? theme.colors.onAccent : theme.colors.textPrimary;

  return (
    <Pressable
      testID={testID}
      onPress={onPress}
      disabled={disabled}
      accessibilityRole="button"
      accessibilityLabel={accessibilityLabel}
      accessibilityState={{ disabled }}
      hitSlop={4}
      style={({ pressed }) => [
        styles.base,
        styles[variant],
        pressed && styles.pressed,
        disabled && styles.disabled,
      ]}
    >
      <Icon size={22} color={color} strokeWidth={theme.iconStroke} />
    </Pressable>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    base: {
      width: t.touchTarget,
      height: t.touchTarget,
      borderRadius: t.radius.pill,
      alignItems: 'center',
      justifyContent: 'center',
    },
    surface: {
      backgroundColor: t.colors.surface,
      borderWidth: t.borderWidth,
      borderColor: t.colors.border,
    },
    ghost: { backgroundColor: 'transparent' },
    accent: { backgroundColor: t.colors.accent },
    pressed: { opacity: 0.7 },
    disabled: { opacity: 0.4 },
  });
