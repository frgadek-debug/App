import type { TFunction } from 'i18next';
import type { z } from 'zod';

import type { pl } from '@/shared/i18n/locales/pl';

/** Zod schemas use i18n keys as messages, e.g. "validation.required". */
export type ValidationMessageKey = `validation.${keyof typeof pl.validation}`;

const isValidationKey = (message: string): message is ValidationMessageKey =>
  message.startsWith('validation.');

/** First error per top-level field, as i18n keys (unknown messages fall back to "required"). */
export function fieldErrors<TField extends string>(
  error: z.ZodError,
): Partial<Record<TField, ValidationMessageKey>> {
  const result: Partial<Record<TField, ValidationMessageKey>> = {};
  for (const issue of error.issues) {
    const field = issue.path[0];
    if (typeof field !== 'string') continue;
    const key = field as TField;
    if (result[key] === undefined) {
      result[key] = isValidationKey(issue.message) ? issue.message : 'validation.required';
    }
  }
  return result;
}

/** Translates a validation key; `min`/`max` fill the length placeholders where the message has them. */
export function validationMessage(
  t: TFunction,
  key: ValidationMessageKey | undefined,
  limits: { min?: number; max?: number } = {},
): string | undefined {
  if (!key) return undefined;
  return t(key, { min: limits.min ?? 0, max: limits.max ?? 0 });
}
