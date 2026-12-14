import type { PropsWithChildren } from 'react';
import { StyleSheet, View } from 'react-native';

import { AppText } from '@/shared/ui';

/** Label above a control (segmented picker, button) inside a settings card. */
export function SettingsRow({ label, hint, children }: PropsWithChildren<{ label: string; hint?: string }>) {
  return (
    <View style={styles.root}>
      <AppText variant="captionStrong" tone="secondary">
        {label}
      </AppText>
      {children}
      {hint && (
        <AppText variant="caption" tone="secondary">
          {hint}
        </AppText>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { gap: 8 },
});
