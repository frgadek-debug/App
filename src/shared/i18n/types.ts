import type { pl } from './locales/pl';

/** Same shape as the source language, with any string values (tuples keep their length). */
type Stringify<T> = T extends string
  ? string
  : { readonly [K in keyof T]: Stringify<T[K]> };

export type Translation = Stringify<typeof pl>;
