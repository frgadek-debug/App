import { createContext, type PropsWithChildren, use, useMemo } from 'react';
import { useColorScheme } from 'react-native';

import type { ColorSchemePreference, StyleVariant } from '@/shared/db/schema/enums';

import { createTheme, defaultTheme, resolveColorScheme, type Theme } from './theme';

const ThemeContext = createContext<Theme>(defaultTheme);

interface ThemeProviderProps extends PropsWithChildren {
  colorScheme: ColorSchemePreference;
  variant: StyleVariant;
}

export function ThemeProvider({ colorScheme, variant, children }: ThemeProviderProps) {
  const system = useColorScheme();
  const scheme = resolveColorScheme(
    colorScheme,
    system === 'light' || system === 'dark' ? system : null,
  );
  const theme = useMemo(() => createTheme(scheme, variant), [scheme, variant]);
  return <ThemeContext value={theme}>{children}</ThemeContext>;
}

export function useTheme(): Theme {
  return use(ThemeContext);
}

/** Builds a StyleSheet from the active theme, recomputed only when the theme changes. */
export function useThemedStyles<T>(factory: (theme: Theme) => T): T {
  const theme = useTheme();
  return useMemo(() => factory(theme), [factory, theme]);
}
