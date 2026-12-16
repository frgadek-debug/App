import { randomUUID } from 'expo-crypto';

/** Globally unique id for local records (safe to sync with the cloud later). */
export function createId(): string {
  return randomUUID();
}
