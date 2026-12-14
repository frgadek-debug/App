import { StyleSheet, View } from 'react-native';

import { AppText, ProgressBar } from '@/shared/ui';

interface MacroRowProps {
  label: string;
  value: number;
  goal: number;
  color: string;
}

/** "Białko 64 / 140 g" with a thin progress bar. */
export function MacroRow({ label, value, goal, color }: MacroRowProps) {
  return (
    <View style={styles.root}>
      <View style={styles.labels}>
        <AppText variant="caption" tone="secondary">
          {label}
        </AppText>
        <AppText variant="captionStrong">{`${Math.round(value)} / ${goal} g`}</AppText>
      </View>
      <ProgressBar progress={goal > 0 ? value / goal : 0} color={color} />
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, gap: 6 },
  labels: { gap: 2 },
});
