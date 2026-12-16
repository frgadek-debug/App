import { StyleSheet, View } from 'react-native';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';

import { clampProgress } from './ProgressRing';

export interface ProgressBarProps {
  progress: number;
  color?: string;
  height?: number;
}

/** Horizontal progress on a neutral track. */
export function ProgressBar({ progress, color, height = 6 }: ProgressBarProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);

  return (
    <View style={[styles.track, { height, borderRadius: height / 2 }]}>
      <View
        style={[
          styles.fill,
          {
            width: `${clampProgress(progress) * 100}%`,
            borderRadius: height / 2,
            backgroundColor: color ?? theme.colors.accent,
          },
        ]}
      />
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    track: { backgroundColor: t.colors.border, overflow: 'hidden', width: '100%' },
    fill: { height: '100%' },
  });
