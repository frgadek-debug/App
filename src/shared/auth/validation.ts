import { z } from 'zod';

export const PASSWORD_MIN_LENGTH = 8;

/** Messages are i18n keys, translated by the form. */
export const credentialsSchema = z.object({
  email: z.string().trim().min(1, 'validation.required').pipe(z.email('validation.email')),
  password: z.string().min(PASSWORD_MIN_LENGTH, 'validation.passwordMin'),
});

export type Credentials = z.infer<typeof credentialsSchema>;
