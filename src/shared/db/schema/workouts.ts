import { index, integer, real, sqliteTable, text } from 'drizzle-orm/sqlite-core';

import { catalogColumns, syncColumns } from './columns';
import { EXERCISE_SOURCES } from './enums';
import type { IsoWeekdayList } from './types';

/** Ćwiczenie: built-in rows come from free-exercise-db (userId = null), custom rows are per user. */
export const exercises = sqliteTable('exercises', {
  ...catalogColumns(),
  name: text('name').notNull(),
  namePl: text('name_pl'),
  primaryMuscles: text('primary_muscles', { mode: 'json' }).$type<string[]>().notNull(),
  secondaryMuscles: text('secondary_muscles', { mode: 'json' }).$type<string[]>().notNull(),
  equipment: text('equipment'),
  imageUrl: text('image_url'),
  source: text('source', { enum: EXERCISE_SOURCES }).notNull(),
  sourceId: text('source_id'),
});

/** PlanTreningowy, e.g. "Push/Pull/Legs". */
export const workoutPlans = sqliteTable('workout_plans', {
  ...syncColumns(),
  name: text('name').notNull(),
  weekdays: text('weekdays', { mode: 'json' }).$type<IsoWeekdayList>().notNull(),
  isActive: integer('is_active', { mode: 'boolean' }).notNull().default(false),
});

/** Training day inside a plan, e.g. "Push" on Mondays. */
export const workoutPlanDays = sqliteTable('workout_plan_days', {
  ...syncColumns(),
  planId: text('plan_id')
    .notNull()
    .references(() => workoutPlans.id),
  name: text('name').notNull(),
  weekday: integer('weekday'),
  sortOrder: integer('sort_order').notNull().default(0),
});

export const workoutPlanExercises = sqliteTable('workout_plan_exercises', {
  ...syncColumns(),
  planDayId: text('plan_day_id')
    .notNull()
    .references(() => workoutPlanDays.id),
  exerciseId: text('exercise_id')
    .notNull()
    .references(() => exercises.id),
  sortOrder: integer('sort_order').notNull().default(0),
  targetSets: integer('target_sets').notNull(),
  targetRepsMin: integer('target_reps_min').notNull(),
  targetRepsMax: integer('target_reps_max').notNull(),
  restSeconds: integer('rest_seconds').notNull().default(120),
});

/** SesjaTreningowa: one performed workout. */
export const workoutSessions = sqliteTable(
  'workout_sessions',
  {
    ...syncColumns(),
    date: text('date').notNull(),
    planDayId: text('plan_day_id').references(() => workoutPlanDays.id),
    title: text('title').notNull(),
    startedAt: text('started_at').notNull(),
    finishedAt: text('finished_at'),
    notes: text('notes'),
  },
  (t) => [index('workout_sessions_user_date_idx').on(t.userId, t.date)],
);

/** A single logged set: reps × weight, with optional RPE/RIR. */
export const workoutSets = sqliteTable(
  'workout_sets',
  {
    ...syncColumns(),
    sessionId: text('session_id')
      .notNull()
      .references(() => workoutSessions.id),
    exerciseId: text('exercise_id')
      .notNull()
      .references(() => exercises.id),
    setIndex: integer('set_index').notNull(),
    reps: integer('reps').notNull(),
    weightKg: real('weight_kg').notNull(),
    rpe: real('rpe'),
    rir: integer('rir'),
    isWarmup: integer('is_warmup', { mode: 'boolean' }).notNull().default(false),
    completedAt: text('completed_at'),
  },
  (t) => [index('workout_sets_session_idx').on(t.sessionId)],
);
