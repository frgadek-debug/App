import { nowIso } from '@/shared/lib/date';
import { createId } from '@/shared/lib/id';

/** Owner of records created before the user signs in. Claimed by the account on first sync. */
export const LOCAL_USER_ID = 'local';

export interface SyncFields {
  id: string;
  userId: string;
  createdAt: string;
  updatedAt: string;
  deletedAt: string | null;
}

/** Fields every new record needs (id, owner, timestamps). */
export function newRecordFields(userId: string, now: Date = new Date()): SyncFields {
  const timestamp = nowIso(now);
  return { id: createId(), userId, createdAt: timestamp, updatedAt: timestamp, deletedAt: null };
}

/** Fields to set on every update, so the newest change wins during sync. */
export function touchFields(now: Date = new Date()): Pick<SyncFields, 'updatedAt'> {
  return { updatedAt: nowIso(now) };
}

/** Soft delete: the row stays so the deletion can sync to other devices. */
export function softDeleteFields(now: Date = new Date()): Pick<SyncFields, 'updatedAt' | 'deletedAt'> {
  const timestamp = nowIso(now);
  return { updatedAt: timestamp, deletedAt: timestamp };
}
