import type { ColorSchemePreference, StyleVariant } from '@/shared/db/schema/enums';

import {
  type ColorScheme,
  type ColorTokens,
  borderWidth,
  iconStroke,
  motion,
  palettes,
  radius,
  space,
  touchTarget,
  typeScale,
} from './tokens';

export interface Theme {
  scheme: ColorScheme;
  variant: StyleVariant;
  colors: ColorTokens;
  space: typeof space;
  radius: typeof radius;
  type: typeof typeScale;
  motion: typeof motion;
  borderWidth: number;
  touchTarget: number;
  iconStroke: number;
}

export function resolveColorScheme(
  preference: ColorSchemePreference,
  system: ColorScheme | null | undefined,
): ColorScheme {
  if (preference === 'system') return system ?? 'dark';
  return preference;
}

export function createTheme(scheme: ColorScheme, variant: StyleVariant): Theme {
  return {
    scheme,
    variant,
    colors: palettes[variant][scheme],
    space,
    radius,
    type: typeScale,
    motion,
    borderWidth,
    touchTarget,
    iconStroke,
  };
}

/** Used before preferences are loaded (e.g. fatal error screen). */
export const defaultTheme = createTheme('dark', 'mono');
