import type { LucideIcon } from 'lucide-react-native';
import { ActivityIndicator, Pressable, StyleSheet, View } from 'react-native';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

export type ButtonVariant = 'primary' | 'secondary' | 'ghost';

export interface ButtonProps {
  label: string;
  onPress: () => void;
  variant?: ButtonVariant;
  icon?: LucideIcon;
  disabled?: boolean;
  loading?: boolean;
  accessibilityHint?: string;
  testID?: string;
}

/** Pill button. `primary` is the single main action of a screen. */
export function Button({
  label,
  onPress,
  variant = 'primary',
  icon: Icon,
  disabled = false,
  loading = false,
  accessibilityHint,
  testID,
}: ButtonProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);
  const isInactive = disabled || loading;
  const foreground = variant === 'primary' ? theme.colors.onAccent : theme.colors.textPrimary;

  return (
    <Pressable
      testID={testID}
      onPress={onPress}
      disabled={isInactive}
      accessibilityRole="button"
      accessibilityLabel={label}
      accessibilityHint={accessibilityHint}
      accessibilityState={{ disabled: isInactive, busy: loading }}
      style={({ pressed }) => [
        styles.base,
        styles[variant],
        pressed && styles.pressed,
        isInactive && styles.inactive,
      ]}
    >
      <View style={styles.content}>
        {loading ? (
          <ActivityIndicator color={foreground} />
        ) : (
          Icon && <Icon size={20} color={foreground} strokeWidth={2} />
        )}
        <AppText variant="bodyStrong" tone={variant === 'primary' ? 'onAccent' : 'primary'}>
          {label}
        </AppText>
      </View>
    </Pressable>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    base: {
      minHeight: 52,
      borderRadius: t.radius.pill,
      paddingHorizontal: t.space.xl,
      justifyContent: 'center',
      alignItems: 'center',
    },
    primary: { backgroundColor: t.colors.accent },
    secondary: {
      backgroundColor: t.colors.surface,
      borderWidth: t.borderWidth,
      borderColor: t.colors.border,
    },
    ghost: { backgroundColor: 'transparent' },
    pressed: { opacity: 0.8 },
    inactive: { opacity: 0.4 },
    content: { flexDirection: 'row', alignItems: 'center', gap: t.space.xs },
  });
