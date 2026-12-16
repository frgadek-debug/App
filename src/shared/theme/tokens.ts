/**
 * Design tokens: the only source of colors, spacing, radii, type and motion values.
 *
 * Two style variants are kept side by side until the final look is chosen:
 * - `mono`:  monochrome, sporty (concept document): black/white pills, 1 px borders, no shadows
 * - `vivid`: dark with colorful accents (reference screenshots): violet accent, colorful habits
 * Each has a light and a dark palette. Default: dark + mono.
 */
import type { StyleVariant } from '@/shared/db/schema/enums';

export type ColorScheme = 'light' | 'dark';

export interface MacroColors {
  kcal: string;
  protein: string;
  fat: string;
  carbs: string;
  fiber: string;
}

export interface ColorTokens {
  /** Screen background. */
  background: string;
  /** Card background (cards also always have a 1 px border). */
  card: string;
  /** Inactive pills, inputs, tile backgrounds. */
  surface: string;
  /** Pressed / raised surface. */
  surfaceStrong: string;
  /** Card borders, list separators, progress tracks. */
  border: string;
  textPrimary: string;
  textSecondary: string;
  /** Primary buttons, active states, charts. */
  accent: string;
  /** Text and icons placed on `accent`. */
  onAccent: string;
  /** Errors and warnings only, always paired with an icon and text. */
  danger: string;
  /** Completion state (done habit, finished set). */
  success: string;
  macro: MacroColors;
  /** Colors a habit can use, referenced by key so they follow the active palette. */
  habit: Record<HabitColorKey, string>;
}

export const HABIT_COLOR_KEYS = [
  'red',
  'orange',
  'yellow',
  'green',
  'teal',
  'blue',
  'violet',
  'pink',
] as const;
export type HabitColorKey = (typeof HABIT_COLOR_KEYS)[number];

const monoHabitDark: Record<HabitColorKey, string> = {
  red: '#FAFAFA',
  orange: '#E4E4E7',
  yellow: '#D4D4D8',
  green: '#FAFAFA',
  teal: '#E4E4E7',
  blue: '#D4D4D8',
  violet: '#FAFAFA',
  pink: '#E4E4E7',
};

const monoHabitLight: Record<HabitColorKey, string> = {
  red: '#0A0A0A',
  orange: '#27272A',
  yellow: '#3F3F46',
  green: '#0A0A0A',
  teal: '#27272A',
  blue: '#3F3F46',
  violet: '#0A0A0A',
  pink: '#27272A',
};

const vividHabit: Record<HabitColorKey, string> = {
  red: '#F87171',
  orange: '#FB923C',
  yellow: '#FACC15',
  green: '#4ADE80',
  teal: '#2DD4BF',
  blue: '#60A5FA',
  violet: '#8B7CF6',
  pink: '#F472B6',
};

export const palettes: Record<StyleVariant, Record<ColorScheme, ColorTokens>> = {
  mono: {
    dark: {
      background: '#0A0A0A',
      card: '#0A0A0A',
      surface: '#18181B',
      surfaceStrong: '#27272A',
      border: '#27272A',
      textPrimary: '#FAFAFA',
      textSecondary: '#A1A1AA',
      accent: '#FAFAFA',
      onAccent: '#0A0A0A',
      danger: '#F87171',
      success: '#FAFAFA',
      macro: { kcal: '#FAFAFA', protein: '#E4E4E7', fat: '#A1A1AA', carbs: '#71717A', fiber: '#52525B' },
      habit: monoHabitDark,
    },
    light: {
      background: '#FFFFFF',
      card: '#FFFFFF',
      surface: '#F4F4F5',
      surfaceStrong: '#E4E4E7',
      border: '#E4E4E7',
      textPrimary: '#0A0A0A',
      textSecondary: '#71717A',
      accent: '#0A0A0A',
      onAccent: '#FAFAFA',
      danger: '#DC2626',
      success: '#0A0A0A',
      macro: { kcal: '#0A0A0A', protein: '#27272A', fat: '#52525B', carbs: '#71717A', fiber: '#A1A1AA' },
      habit: monoHabitLight,
    },
  },
  vivid: {
    dark: {
      background: '#09090B',
      card: '#141418',
      surface: '#1C1C21',
      surfaceStrong: '#2A2A31',
      border: '#2A2A31',
      textPrimary: '#FAFAFA',
      textSecondary: '#A1A1AA',
      accent: '#6D5DF5',
      onAccent: '#FFFFFF',
      danger: '#F87171',
      success: '#4ADE80',
      macro: { kcal: '#F0ABFC', protein: '#7DD3FC', fat: '#FDE68A', carbs: '#A78BFA', fiber: '#86EFAC' },
      habit: vividHabit,
    },
    light: {
      background: '#FFFFFF',
      card: '#FFFFFF',
      surface: '#F4F4F5',
      surfaceStrong: '#E4E4E7',
      border: '#E4E4E7',
      textPrimary: '#0A0A0A',
      textSecondary: '#71717A',
      accent: '#6D5DF5',
      onAccent: '#FFFFFF',
      danger: '#DC2626',
      success: '#16A34A',
      macro: { kcal: '#C026D3', protein: '#0284C7', fat: '#CA8A04', carbs: '#7C3AED', fiber: '#16A34A' },
      habit: vividHabit,
    },
  },
};

/** Spacing scale: 4 / 8 / 12 / 16 / 20 / 24 / 32 px. */
export const space = {
  xxs: 4,
  xs: 8,
  sm: 12,
  md: 16,
  lg: 20,
  xl: 24,
  xxl: 32,
} as const;

export const radius = {
  field: 12,
  tile: 16,
  card: 20,
  pill: 999,
} as const;

export const borderWidth = 1;

/** Minimum touch target (Material / HIG). */
export const touchTarget = 44;

export const fontFamily = {
  regular: 'Geist_400Regular',
  medium: 'Geist_500Medium',
  semibold: 'Geist_600SemiBold',
  bold: 'Geist_700Bold',
  monoMedium: 'GeistMono_500Medium',
  monoBold: 'GeistMono_700Bold',
} as const;

export const typeScale = {
  /** Greeting and screen titles. */
  display: { fontSize: 28, lineHeight: 34, fontFamily: fontFamily.bold },
  /** Section headings. */
  title: { fontSize: 20, lineHeight: 26, fontFamily: fontFamily.semibold },
  body: { fontSize: 15, lineHeight: 21, fontFamily: fontFamily.regular },
  bodyStrong: { fontSize: 15, lineHeight: 21, fontFamily: fontFamily.semibold },
  caption: { fontSize: 13, lineHeight: 18, fontFamily: fontFamily.regular },
  captionStrong: { fontSize: 13, lineHeight: 18, fontFamily: fontFamily.semibold },
  /** Big numbers (calories), fixed-width digits. */
  number: { fontSize: 40, lineHeight: 46, fontFamily: fontFamily.monoBold },
  numberSmall: { fontSize: 17, lineHeight: 22, fontFamily: fontFamily.monoMedium },
} as const;
export type TypeVariant = keyof typeof typeScale;

/** Animation durations in ms (150–250 ms, only where something changes). */
export const motion = {
  fast: 150,
  base: 200,
  slow: 250,
} as const;

export const iconStroke = 1.5;
