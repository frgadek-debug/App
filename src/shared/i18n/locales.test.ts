import { en } from './locales/en';
import { pl } from './locales/pl';

type Tree = { readonly [key: string]: Tree | string | readonly string[] };

function flatten(tree: Tree, prefix = ''): Record<string, string | number> {
  return Object.entries(tree).reduce<Record<string, string | number>>((acc, [key, value]) => {
    const path = prefix ? `${prefix}.${key}` : key;
    if (typeof value === 'string') acc[path] = 'string';
    else if (Array.isArray(value)) acc[path] = value.length;
    else Object.assign(acc, flatten(value as Tree, path));
    return acc;
  }, {});
}

describe('translations', () => {
  it('have the same keys (and list lengths) in Polish and English', () => {
    expect(flatten(en)).toEqual(flatten(pl));
  });

  it('have no empty strings', () => {
    const values = (tree: Tree): string[] =>
      Object.values(tree).flatMap((value) =>
        typeof value === 'string' ? [value] : Array.isArray(value) ? [...value] : values(value as Tree),
      );
    expect(values(pl).filter((value) => value.trim() === '')).toEqual([]);
    expect(values(en).filter((value) => value.trim() === '')).toEqual([]);
  });
});
