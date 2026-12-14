import { type ColorTokens, palettes } from './tokens';

/** WCAG 2.1 relative luminance / contrast ratio. */
function luminance(hex: string): number {
  const channels = [1, 3, 5].map((start) => parseInt(hex.slice(start, start + 2), 16) / 255);
  const [r, g, b] = channels.map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)) as [
    number,
    number,
    number,
  ];
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

function contrast(a: string, b: string): number {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x) as [number, number];
  return (hi + 0.05) / (lo + 0.05);
}

const allPalettes: [string, ColorTokens][] = Object.entries(palettes).flatMap(([variant, schemes]) =>
  Object.entries(schemes).map(([scheme, colors]): [string, ColorTokens] => [`${variant}/${scheme}`, colors]),
);

describe('color tokens', () => {
  it.each(allPalettes)('%s: body text is readable (AA, 4.5:1)', (_name, colors) => {
    expect(contrast(colors.textPrimary, colors.background)).toBeGreaterThanOrEqual(7);
    expect(contrast(colors.textSecondary, colors.background)).toBeGreaterThanOrEqual(4.5);
    expect(contrast(colors.textPrimary, colors.surface)).toBeGreaterThanOrEqual(4.5);
  });

  it.each(allPalettes)('%s: text on the accent color is readable', (_name, colors) => {
    expect(contrast(colors.onAccent, colors.accent)).toBeGreaterThanOrEqual(4.5);
  });

  it('defines the same tokens in every palette', () => {
    const shapes = allPalettes.map(([, colors]) => Object.keys(colors).sort().join());
    expect(new Set(shapes).size).toBe(1);
  });
});
