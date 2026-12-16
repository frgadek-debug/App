import { TabList, Tabs, TabSlot, TabTrigger } from 'expo-router/ui';
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

import { type Theme, useThemedStyles } from '@/shared/theme';

import { TabButton } from './TabButton';
import { TAB_ITEMS } from './tabs';

/** Tab navigator with the app's own bottom bar (same look on Android and web). */
export function BottomTabs() {
  const { t } = useTranslation();
  const styles = useThemedStyles(createStyles);
  const insets = useSafeAreaInsets();

  return (
    <Tabs style={styles.root}>
      <TabSlot style={styles.slot} />
      <TabList asChild>
        {/* Slot children need a flat style object (expo-router/ui merges props on web). */}
        <View style={StyleSheet.flatten([styles.bar, { paddingBottom: Math.max(insets.bottom, 8) }])}>
          {TAB_ITEMS.map((item) => (
            <TabTrigger key={item.name} name={item.name} href={item.href} asChild>
              <TabButton icon={item.icon} label={t(item.labelKey)} />
            </TabTrigger>
          ))}
        </View>
      </TabList>
    </Tabs>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    root: { flex: 1, backgroundColor: t.colors.background },
    slot: { flex: 1 },
    bar: {
      flexDirection: 'row',
      backgroundColor: t.colors.background,
      borderTopWidth: t.borderWidth,
      borderTopColor: t.colors.border,
      paddingHorizontal: t.space.xs,
    },
  });
