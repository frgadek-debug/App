import type { ReactNode } from 'react';
import { Pressable, StyleSheet, View } from 'react-native';

import { type Theme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

export interface ListRowProps {
  /** Time ("07:30") or index on the left. */
  leading?: string;
  title: string;
  subtitle?: string;
  /** Usually a checkbox. */
  trailing?: ReactNode;
  muted?: boolean;
  onPress?: () => void;
  testID?: string;
}

export function ListRow({ leading, title, subtitle, trailing, muted = false, onPress, testID }: ListRowProps) {
  const styles = useThemedStyles(createStyles);

  const body = (
    <>
      {leading !== undefined && (
        <AppText variant="numberSmall" tone="secondary" style={styles.leading}>
          {leading}
        </AppText>
      )}
      <View style={styles.text}>
        <AppText variant="bodyStrong" tone={muted ? 'secondary' : 'primary'} numberOfLines={2}>
          {title}
        </AppText>
        {subtitle && (
          <AppText variant="caption" tone="secondary">
            {subtitle}
          </AppText>
        )}
      </View>
      {trailing}
    </>
  );

  if (!onPress) {
    return (
      <View testID={testID} style={styles.row}>
        {body}
      </View>
    );
  }

  return (
    <Pressable testID={testID} onPress={onPress} accessibilityRole="button" style={styles.row}>
      {body}
    </Pressable>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    row: {
      flexDirection: 'row',
      alignItems: 'center',
      gap: t.space.sm,
      minHeight: t.touchTarget + t.space.xs,
      paddingVertical: t.space.xxs,
    },
    leading: { width: 52 },
    text: { flex: 1, gap: 2 },
  });
