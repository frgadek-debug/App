import { integer, real, sqliteTable, text, uniqueIndex } from 'drizzle-orm/sqlite-core';

import { syncColumns } from './columns';
import {
  ACTIVITY_LEVELS,
  type AppModule,
  COLOR_SCHEME_PREFERENCES,
  GOALS,
  LANGUAGES,
  SEXES,
  STYLE_VARIANTS,
  UNIT_SYSTEMS,
} from './enums';

/** Body data used to compute calorie targets (Profil). One row per user. */
export const profiles = sqliteTable(
  'profiles',
  {
    ...syncColumns(),
    birthYear: integer('birth_year'),
    sex: text('sex', { enum: SEXES }),
    heightCm: real('height_cm'),
    weightKg: real('weight_kg'),
    activityLevel: text('activity_level', { enum: ACTIVITY_LEVELS }),
    goal: text('goal', { enum: GOALS }),
  },
  (t) => [uniqueIndex('profiles_user_idx').on(t.userId)],
);

/** App settings and onboarding answers (Preferencje). One row per user. */
export const preferences = sqliteTable(
  'preferences',
  {
    ...syncColumns(),
    language: text('language', { enum: LANGUAGES }).notNull().default('pl'),
    colorScheme: text('color_scheme', { enum: COLOR_SCHEME_PREFERENCES }).notNull().default('dark'),
    styleVariant: text('style_variant', { enum: STYLE_VARIANTS }).notNull().default('mono'),
    unitSystem: text('unit_system', { enum: UNIT_SYSTEMS }).notNull().default('metric'),
    timeZone: text('time_zone').notNull(),
    enabledModules: text('enabled_modules', { mode: 'json' }).$type<AppModule[]>().notNull(),
    onboardingAnswers: text('onboarding_answers', { mode: 'json' }).$type<Record<string, unknown>>(),
    onboardingCompletedAt: text('onboarding_completed_at'),
  },
  (t) => [uniqueIndex('preferences_user_idx').on(t.userId)],
);

/** Daily targets (CeleDnia). A new row starts applying from `effectiveFrom`. */
export const dailyGoals = sqliteTable('daily_goals', {
  ...syncColumns(),
  effectiveFrom: text('effective_from').notNull(),
  kcal: integer('kcal').notNull(),
  proteinG: integer('protein_g').notNull(),
  fatG: integer('fat_g').notNull(),
  carbsG: integer('carbs_g').notNull(),
  fiberG: integer('fiber_g'),
  waterMl: integer('water_ml').notNull(),
  trainingDayKcalDelta: integer('training_day_kcal_delta').notNull().default(0),
});

/** Body weight log, used for the 7-day trend behind weekly calorie corrections. */
export const weightEntries = sqliteTable('weight_entries', {
  ...syncColumns(),
  date: text('date').notNull(),
  weightKg: real('weight_kg').notNull(),
});
