import { StyleSheet, Text, type TextProps } from 'react-native';

import { type TypeVariant, useTheme } from '@/shared/theme';

export type TextTone = 'primary' | 'secondary' | 'accent' | 'onAccent' | 'danger';

export interface AppTextProps extends TextProps {
  variant?: TypeVariant;
  tone?: TextTone;
  align?: 'left' | 'center' | 'right';
}

/** The only text component: typography and colors always come from theme tokens. */
export function AppText({
  variant = 'body',
  tone = 'primary',
  align,
  style,
  ...props
}: AppTextProps) {
  const theme = useTheme();
  const color = {
    primary: theme.colors.textPrimary,
    secondary: theme.colors.textSecondary,
    accent: theme.colors.accent,
    onAccent: theme.colors.onAccent,
    danger: theme.colors.danger,
  }[tone];

  return (
    <Text
      {...props}
      style={[theme.type[variant], { color }, align && { textAlign: align }, styles.base, style]}
    />
  );
}

const styles = StyleSheet.create({
  base: { includeFontPadding: false },
});
