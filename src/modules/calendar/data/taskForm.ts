import { z } from 'zod';

import { isTimeOfDay, type TimeOfDay } from '@/shared/lib/date';

export const TASK_TITLE_MAX_LENGTH = 80;

/** Messages are i18n keys; the form translates them. */
export const taskFormSchema = z.object({
  title: z
    .string()
    .trim()
    .min(1, 'validation.required')
    .max(TASK_TITLE_MAX_LENGTH, 'validation.maxLength'),
  time: z
    .string()
    .trim()
    .refine((value) => value === '' || isTimeOfDay(value), 'validation.time')
    .transform((value): TimeOfDay | null => (value === '' ? null : (value as TimeOfDay))),
});

export type TaskFormInput = z.input<typeof taskFormSchema>;
export type TaskFormValues = z.output<typeof taskFormSchema>;
