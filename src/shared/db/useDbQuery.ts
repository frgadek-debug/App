import { getTableName, type Table } from 'drizzle-orm';
import { addDatabaseChangeListener } from 'expo-sqlite';
import { useEffect, useRef, useState } from 'react';

export interface DbQueryState<T> {
  data: T | undefined;
  error: Error | undefined;
  /** True until the first result for the current `key` arrives (previous data stays visible). */
  isLoading: boolean;
}

interface QueryResult<T> {
  key: string | null;
  data: T | undefined;
  error: Error | undefined;
}

/**
 * Runs an async database read and re-runs it whenever one of `tables` changes
 * (insert/update/delete from any module) or when `key` changes.
 *
 * @param key     Identifies the query inputs (e.g. `day:2026-12-14:user-1`); a new key refetches.
 * @param fetcher Async read; its latest version is always used.
 * @param tables  Tables the read depends on.
 */
export function useDbQuery<T>(
  key: string,
  fetcher: () => Promise<T>,
  tables: readonly Table[],
): DbQueryState<T> {
  const [result, setResult] = useState<QueryResult<T>>({ key: null, data: undefined, error: undefined });
  const fetcherRef = useRef(fetcher);
  const tableNames = tables.map((table) => getTableName(table)).join(',');

  useEffect(() => {
    fetcherRef.current = fetcher;
  });

  useEffect(() => {
    let cancelled = false;
    const watched = new Set(tableNames.split(','));

    const run = () => {
      fetcherRef
        .current()
        .then((data) => {
          if (!cancelled) setResult({ key, data, error: undefined });
        })
        .catch((cause: unknown) => {
          if (cancelled) return;
          const error = cause instanceof Error ? cause : new Error(String(cause));
          setResult((previous) => ({ key, data: previous.data, error }));
        });
    };

    run();
    const subscription = addDatabaseChangeListener(({ tableName }) => {
      if (watched.has(tableName)) run();
    });

    return () => {
      cancelled = true;
      subscription.remove();
    };
  }, [key, tableNames]);

  return { data: result.data, error: result.error, isLoading: result.key !== key };
}
