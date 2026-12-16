import { index, sqliteTable, text } from 'drizzle-orm/sqlite-core';

import { syncColumns } from './columns';
import { DAY_ITEM_REF_TYPES, DAY_ITEM_STATUSES, DAY_ITEM_TYPES } from './enums';
import type { IsoWeekdayList } from './types';

/**
 * ElementDnia: the single timeline entity behind the Today screen and the calendar.
 * Modules attach their details through (refType, refId) and never through each other.
 */
export const dayItems = sqliteTable(
  'day_items',
  {
    ...syncColumns(),
    date: text('date').notNull(),
    startTime: text('start_time'),
    endTime: text('end_time'),
    type: text('type', { enum: DAY_ITEM_TYPES }).notNull(),
    title: text('title').notNull(),
    status: text('status', { enum: DAY_ITEM_STATUSES }).notNull().default('planned'),
    /** Weekly repetition: ISO weekdays (1 = Monday). Null = one-off item. */
    repeatWeekdays: text('repeat_weekdays', { mode: 'json' }).$type<IsoWeekdayList>(),
    refType: text('ref_type', { enum: DAY_ITEM_REF_TYPES }),
    refId: text('ref_id'),
    notes: text('notes'),
    completedAt: text('completed_at'),
  },
  (t) => [index('day_items_user_date_idx').on(t.userId, t.date)],
);
