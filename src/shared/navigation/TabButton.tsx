import type { TabTriggerSlotProps } from 'expo-router/ui';
import type { LucideIcon } from 'lucide-react-native';
import type { ComponentProps } from 'react';
import { Pressable, StyleSheet, View } from 'react-native';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';
import { AppText } from '@/shared/ui';

type TabButtonProps = Omit<TabTriggerSlotProps, 'ref'> &
  Pick<ComponentProps<typeof Pressable>, 'ref'> & {
    icon: LucideIcon;
    label: string;
  };

/** Bottom navigation item: icon + label; the active one sits in an accent pill with a bold label. */
export function TabButton({ icon: Icon, label, isFocused = false, ...pressableProps }: TabButtonProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);

  return (
    <Pressable
      {...pressableProps}
      accessibilityRole="tab"
      accessibilityLabel={label}
      accessibilityState={{ selected: isFocused }}
      style={styles.item}
    >
      <View style={[styles.indicator, isFocused && styles.indicatorActive]}>
        <Icon
          size={22}
          color={isFocused ? theme.colors.onAccent : theme.colors.textSecondary}
          strokeWidth={isFocused ? 2 : theme.iconStroke}
        />
      </View>
      <AppText variant={isFocused ? 'captionStrong' : 'caption'} tone={isFocused ? 'primary' : 'secondary'}>
        {label}
      </AppText>
    </Pressable>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    item: { flex: 1, alignItems: 'center', gap: t.space.xxs, minHeight: t.touchTarget, paddingTop: t.space.xs },
    indicator: {
      width: 56,
      height: 32,
      borderRadius: t.radius.pill,
      alignItems: 'center',
      justifyContent: 'center',
    },
    indicatorActive: { backgroundColor: t.colors.accent },
  });
