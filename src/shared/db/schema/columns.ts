import { text } from 'drizzle-orm/sqlite-core';

/**
 * Columns shared by every synced record.
 * - `userId`: owner ("local" until the user signs in, then the Supabase user id)
 * - `createdAt` / `updatedAt`: ISO 8601 UTC timestamps, used for sync conflict resolution
 * - `deletedAt`: soft-delete marker, so deletions also sync between devices
 *
 * A factory (not a shared object) because Drizzle column builders must not be reused across tables.
 */
export const syncColumns = () => ({
  id: text('id').primaryKey().notNull(),
  userId: text('user_id').notNull(),
  createdAt: text('created_at').notNull(),
  updatedAt: text('updated_at').notNull(),
  deletedAt: text('deleted_at'),
});

/** Same as `syncColumns`, for catalog tables where built-in rows have no owner (userId = null). */
export const catalogColumns = () => ({
  id: text('id').primaryKey().notNull(),
  userId: text('user_id'),
  createdAt: text('created_at').notNull(),
  updatedAt: text('updated_at').notNull(),
  deletedAt: text('deleted_at'),
});
