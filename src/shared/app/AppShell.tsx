import { DarkTheme, DefaultTheme, Stack, ThemeProvider as NavigationThemeProvider } from 'expo-router';
import * as SplashScreen from 'expo-splash-screen';
import { StatusBar } from 'expo-status-bar';
import * as SystemUI from 'expo-system-ui';
import { useEffect, useMemo } from 'react';

import { usePreferences } from '@/shared/preferences';
import { ThemeProvider, useTheme } from '@/shared/theme';
import { ToastProvider } from '@/shared/ui';

/** Applies the user's theme to our components, the navigator and the system bars. */
export function AppShell() {
  const { preferences } = usePreferences();
  return (
    <ThemeProvider colorScheme={preferences.colorScheme} variant={preferences.styleVariant}>
      <ToastProvider>
        <ThemedNavigator />
      </ToastProvider>
    </ThemeProvider>
  );
}

function ThemedNavigator() {
  const theme = useTheme();

  const navigationTheme = useMemo(() => {
    const base = theme.scheme === 'dark' ? DarkTheme : DefaultTheme;
    return {
      ...base,
      colors: {
        ...base.colors,
        primary: theme.colors.accent,
        background: theme.colors.background,
        card: theme.colors.background,
        text: theme.colors.textPrimary,
        border: theme.colors.border,
      },
    };
  }, [theme]);

  useEffect(() => {
    SystemUI.setBackgroundColorAsync(theme.colors.background).catch(() => undefined);
  }, [theme.colors.background]);

  useEffect(() => {
    SplashScreen.hideAsync().catch(() => undefined);
  }, []);

  const modal = { presentation: 'modal' as const };

  return (
    <NavigationThemeProvider value={navigationTheme}>
      <StatusBar style={theme.scheme === 'dark' ? 'light' : 'dark'} />
      <Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: theme.colors.background } }}>
        <Stack.Screen name="(tabs)" />
        <Stack.Screen name="day/[date]" />
        <Stack.Screen name="add-task" options={modal} />
        <Stack.Screen name="profile" options={modal} />
        <Stack.Screen name="onboarding" options={modal} />
        <Stack.Screen name="sign-in" options={modal} />
      </Stack>
    </NavigationThemeProvider>
  );
}
