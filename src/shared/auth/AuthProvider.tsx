import type { Session } from '@supabase/supabase-js';
import { AppState } from 'react-native';
import { createContext, type PropsWithChildren, use, useEffect, useMemo, useState } from 'react';

import { LOCAL_USER_ID } from '@/shared/db/sync';

import { supabase } from './supabase';
import type { Credentials } from './validation';

export type AuthStatus = 'loading' | 'signedIn' | 'signedOut';

export type AuthResult =
  | { ok: true; needsEmailConfirmation: boolean }
  | { ok: false; reason: 'invalidCredentials' | 'notConfigured' | 'failed' };

interface AuthContextValue {
  status: AuthStatus;
  session: Session | null;
  /** Owner id for local records: the account id when signed in, otherwise "local". */
  userId: string;
  isConfigured: boolean;
  signIn: (credentials: Credentials) => Promise<AuthResult>;
  signUp: (credentials: Credentials) => Promise<AuthResult>;
  signOut: () => Promise<void>;
}

const AuthContext = createContext<AuthContextValue | null>(null);

async function signIn({ email, password }: Credentials): Promise<AuthResult> {
  if (!supabase) return { ok: false, reason: 'notConfigured' };
  try {
    const { error } = await supabase.auth.signInWithPassword({ email, password });
    if (error) {
      return { ok: false, reason: error.status === 400 ? 'invalidCredentials' : 'failed' };
    }
    return { ok: true, needsEmailConfirmation: false };
  } catch (error) {
    console.error('Sign in failed', error);
    return { ok: false, reason: 'failed' };
  }
}

async function signUp({ email, password }: Credentials): Promise<AuthResult> {
  if (!supabase) return { ok: false, reason: 'notConfigured' };
  try {
    const { data, error } = await supabase.auth.signUp({ email, password });
    if (error) return { ok: false, reason: 'failed' };
    return { ok: true, needsEmailConfirmation: data.session === null };
  } catch (error) {
    console.error('Sign up failed', error);
    return { ok: false, reason: 'failed' };
  }
}

async function signOut(): Promise<void> {
  if (!supabase) return;
  const { error } = await supabase.auth.signOut();
  if (error) throw error;
}

export function AuthProvider({ children }: PropsWithChildren) {
  const [session, setSession] = useState<Session | null>(null);
  const [status, setStatus] = useState<AuthStatus>(supabase ? 'loading' : 'signedOut');

  useEffect(() => {
    if (!supabase) return;
    const client = supabase;

    client.auth
      .getSession()
      .then(({ data }) => {
        setSession(data.session);
        setStatus(data.session ? 'signedIn' : 'signedOut');
      })
      .catch((error: unknown) => {
        console.error('Could not restore session', error);
        setStatus('signedOut');
      });

    const { data } = client.auth.onAuthStateChange((_event, next) => {
      setSession(next);
      setStatus(next ? 'signedIn' : 'signedOut');
    });

    // Refresh tokens only while the app is in the foreground (Supabase recommendation for RN).
    const appState = AppState.addEventListener('change', (state) => {
      if (state === 'active') void client.auth.startAutoRefresh();
      else void client.auth.stopAutoRefresh();
    });

    return () => {
      data.subscription.unsubscribe();
      appState.remove();
    };
  }, []);

  const value = useMemo<AuthContextValue>(
    () => ({
      status,
      session,
      userId: session?.user.id ?? LOCAL_USER_ID,
      isConfigured: supabase !== null,
      signIn,
      signUp,
      signOut,
    }),
    [session, status],
  );

  return <AuthContext value={value}>{children}</AuthContext>;
}

export function useAuth(): AuthContextValue {
  const value = use(AuthContext);
  if (!value) throw new Error('useAuth must be used inside AuthProvider');
  return value;
}

export function useUserId(): string {
  return useAuth().userId;
}
