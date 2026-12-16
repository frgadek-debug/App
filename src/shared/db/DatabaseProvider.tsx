import { migrate } from 'drizzle-orm/expo-sqlite/migrator';
import { type PropsWithChildren, type ReactNode, useEffect, useState } from 'react';

import { errorMessage } from '@/shared/lib/errors';

import { openDatabase } from './client';
import { migrations } from './migrations.generated';

type MigrationState = { status: 'pending' } | { status: 'ready' } | { status: 'failed'; message: string };

interface DatabaseProviderProps extends PropsWithChildren {
  /** Shown while migrations run (the native splash screen usually covers this). */
  fallback?: ReactNode;
  renderError: (message: string) => ReactNode;
}

/** Opens the database and applies pending migrations before any screen reads it. */
export function DatabaseProvider({ children, fallback = null, renderError }: DatabaseProviderProps) {
  const [state, setState] = useState<MigrationState>({ status: 'pending' });

  useEffect(() => {
    let cancelled = false;
    openDatabase()
      .then((db) => migrate(db, migrations))
      .then(() => {
        if (!cancelled) setState({ status: 'ready' });
      })
      .catch((error: unknown) => {
        console.error('Database migration failed', error);
        if (!cancelled) setState({ status: 'failed', message: errorMessage(error) });
      });
    return () => {
      cancelled = true;
    };
  }, []);

  if (state.status === 'failed') return renderError(state.message);
  if (state.status === 'pending') return fallback;
  return children;
}
