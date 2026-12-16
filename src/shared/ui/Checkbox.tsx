import * as Haptics from 'expo-haptics';
import { Check } from 'lucide-react-native';
import { Platform, Pressable, StyleSheet, View } from 'react-native';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';

export interface CheckboxProps {
  checked: boolean;
  onToggle: () => void;
  accessibilityLabel: string;
  testID?: string;
}

/** Round one-tap checkbox with a light haptic tick. */
export function Checkbox({ checked, onToggle, accessibilityLabel, testID }: CheckboxProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);

  const handlePress = () => {
    if (Platform.OS !== 'web') {
      Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light).catch(() => undefined);
    }
    onToggle();
  };

  return (
    <Pressable
      testID={testID}
      onPress={handlePress}
      accessibilityRole="checkbox"
      accessibilityLabel={accessibilityLabel}
      accessibilityState={{ checked }}
      hitSlop={8}
      style={styles.target}
    >
      {({ pressed }) => (
        <View style={[styles.circle, checked && styles.checked, pressed && styles.pressed]}>
          {checked && <Check size={16} color={theme.colors.onAccent} strokeWidth={2.5} />}
        </View>
      )}
    </Pressable>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    target: { width: t.touchTarget, height: t.touchTarget, alignItems: 'center', justifyContent: 'center' },
    circle: {
      width: 26,
      height: 26,
      borderRadius: t.radius.pill,
      borderWidth: 1.5,
      borderColor: t.colors.textSecondary,
      alignItems: 'center',
      justifyContent: 'center',
    },
    checked: { backgroundColor: t.colors.success, borderColor: t.colors.success },
    pressed: { opacity: 0.7 },
  });
