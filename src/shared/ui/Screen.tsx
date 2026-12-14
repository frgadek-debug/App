import type { PropsWithChildren, ReactNode } from 'react';
import { ScrollView, StyleSheet, View } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

import { type Theme, useThemedStyles } from '@/shared/theme';

export interface ScreenProps extends PropsWithChildren {
  /** Fixed header above the scrollable content. */
  header?: ReactNode;
  /** Sticky area at the bottom (the screen's main action button). */
  footer?: ReactNode;
  scroll?: boolean;
  /** Modal screens also need the bottom safe area (no tab bar below them). */
  edges?: 'top' | 'top-bottom';
  testID?: string;
}

export function Screen({ header, footer, scroll = true, edges = 'top', testID, children }: ScreenProps) {
  const styles = useThemedStyles(createStyles);
  const safeEdges = edges === 'top' ? (['top'] as const) : (['top', 'bottom'] as const);

  return (
    <SafeAreaView testID={testID} edges={safeEdges} style={styles.root}>
      {header && <View style={styles.header}>{header}</View>}
      {scroll ? (
        <ScrollView
          style={styles.flex}
          contentContainerStyle={styles.content}
          keyboardShouldPersistTaps="handled"
          showsVerticalScrollIndicator={false}
        >
          {children}
        </ScrollView>
      ) : (
        <View style={[styles.flex, styles.content]}>{children}</View>
      )}
      {footer && <View style={styles.footer}>{footer}</View>}
    </SafeAreaView>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    root: { flex: 1, backgroundColor: t.colors.background },
    flex: { flex: 1 },
    header: { paddingHorizontal: t.space.md, paddingTop: t.space.xs, paddingBottom: t.space.sm },
    content: { paddingHorizontal: t.space.md, paddingBottom: t.space.xl, gap: t.space.md },
    footer: { paddingHorizontal: t.space.md, paddingVertical: t.space.sm },
  });
