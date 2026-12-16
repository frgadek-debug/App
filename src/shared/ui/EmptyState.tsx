import type { LucideIcon } from 'lucide-react-native';
import { StyleSheet, View } from 'react-native';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';
import { Badge } from './Badge';
import { Button } from './Button';

export interface EmptyStateProps {
  icon: LucideIcon;
  title?: string;
  /** One sentence: what to do next. */
  message: string;
  action?: { label: string; onPress: () => void };
  badge?: string;
  testID?: string;
}

/** Empty state: one sentence and at most one button. */
export function EmptyState({ icon: Icon, title, message, action, badge, testID }: EmptyStateProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);

  return (
    <View testID={testID} style={styles.root}>
      <View style={styles.iconWrap}>
        <Icon size={28} color={theme.colors.textPrimary} strokeWidth={theme.iconStroke} />
      </View>
      {badge && <Badge label={badge} />}
      {title && (
        <AppText variant="title" align="center">
          {title}
        </AppText>
      )}
      <AppText tone="secondary" align="center">
        {message}
      </AppText>
      {action && <Button label={action.label} onPress={action.onPress} variant="secondary" />}
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    root: { alignItems: 'center', gap: t.space.sm, paddingVertical: t.space.xl, paddingHorizontal: t.space.md },
    iconWrap: {
      width: 56,
      height: 56,
      borderRadius: t.radius.pill,
      backgroundColor: t.colors.surface,
      alignItems: 'center',
      justifyContent: 'center',
    },
  });
