import { z } from 'zod';

/**
 * Public runtime configuration. Expo inlines `EXPO_PUBLIC_*` variables at build time.
 * Missing Supabase values are allowed: the app then runs in local-only mode.
 */
const envSchema = z.object({
  supabaseUrl: z.url().optional(),
  supabaseAnonKey: z.string().min(1).optional(),
});

const emptyToUndefined = (value: string | undefined) => (value ? value : undefined);

const parsed = envSchema.safeParse({
  supabaseUrl: emptyToUndefined(process.env.EXPO_PUBLIC_SUPABASE_URL),
  supabaseAnonKey: emptyToUndefined(process.env.EXPO_PUBLIC_SUPABASE_ANON_KEY),
});

if (!parsed.success) {
  console.warn('Invalid public env configuration, running without Supabase.', parsed.error.issues);
}

export const env = parsed.success ? parsed.data : {};

export const isSupabaseConfigured = Boolean(env.supabaseUrl && env.supabaseAnonKey);
