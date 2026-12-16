import { index, integer, real, sqliteTable, text, uniqueIndex } from 'drizzle-orm/sqlite-core';

import { syncColumns } from './columns';
import { HABIT_AUTO_SOURCES } from './enums';
import type { IsoWeekdayList } from './types';

/** Nawyk: daily or on selected weekdays. */
export const habits = sqliteTable(
  'habits',
  {
    ...syncColumns(),
    name: text('name').notNull(),
    icon: text('icon').notNull(),
    /** Key from the theme's habit palette, so colors follow the active style. */
    colorKey: text('color_key').notNull(),
    /** Scheduled ISO weekdays. All 7 = daily. */
    weekdays: text('weekdays', { mode: 'json' }).$type<IsoWeekdayList>().notNull(),
    /** Optional numeric target per day, e.g. 2 (l of water). Null = simple yes/no habit. */
    targetValue: real('target_value'),
    targetUnit: text('target_unit'),
    /** Ticks itself automatically from another module (finished workout, water logged). */
    autoSource: text('auto_source', { enum: HABIT_AUTO_SOURCES }),
    sortOrder: integer('sort_order').notNull().default(0),
    archivedAt: text('archived_at'),
  },
  (t) => [index('habits_user_idx').on(t.userId)],
);

/** One row per habit per day it was completed (soft-deleted when un-ticked). */
export const habitCompletions = sqliteTable(
  'habit_completions',
  {
    ...syncColumns(),
    habitId: text('habit_id')
      .notNull()
      .references(() => habits.id),
    date: text('date').notNull(),
    value: real('value').notNull().default(1),
  },
  (t) => [
    uniqueIndex('habit_completions_habit_date_idx').on(t.habitId, t.date),
    index('habit_completions_user_date_idx').on(t.userId, t.date),
  ],
);
