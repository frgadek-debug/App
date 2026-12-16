import { StyleSheet, View } from 'react-native';

import { type Theme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

/** Small neutral label, e.g. "Wkrótce". */
export function Badge({ label }: { label: string }) {
  const styles = useThemedStyles(createStyles);
  return (
    <View style={styles.badge}>
      <AppText variant="captionStrong" tone="secondary">
        {label}
      </AppText>
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    badge: {
      borderRadius: t.radius.pill,
      borderWidth: t.borderWidth,
      borderColor: t.colors.border,
      paddingHorizontal: t.space.xs,
      paddingVertical: 2,
    },
  });
