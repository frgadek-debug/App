import { drizzle } from 'drizzle-orm/expo-sqlite';
import { openDatabaseAsync } from 'expo-sqlite';
import { Platform } from 'react-native';

import * as schema from './schema';

export const DATABASE_NAME = 'dzien.db';

function createDatabase(sqlite: Parameters<typeof drizzle>[0]) {
  return drizzle(sqlite, { schema });
}

export type Database = ReturnType<typeof createDatabase>;

let database: Database | null = null;
let opening: Promise<Database> | null = null;

/**
 * Opens the local database once (async, so the web worker can load first).
 * The change listener powers `useDbQuery`: screens refresh when any module writes to a table they read.
 */
export function openDatabase(): Promise<Database> {
  if (database) return Promise.resolve(database);
  opening ??= (async () => {
    const sqlite = await openDatabaseAsync(DATABASE_NAME, { enableChangeListener: true });
    await sqlite.execAsync('PRAGMA foreign_keys = ON;');
    if (Platform.OS !== 'web') {
      await sqlite.execAsync('PRAGMA journal_mode = WAL;');
    }
    database = createDatabase(sqlite);
    return database;
  })();
  return opening;
}

/** The opened database. Screens render only after `DatabaseProvider` has opened and migrated it. */
export function getDb(): Database {
  if (!database) throw new Error('Database is not open yet. Render inside <DatabaseProvider>.');
  return database;
}
