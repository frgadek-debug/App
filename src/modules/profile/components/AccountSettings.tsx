import { useRouter } from 'expo-router';
import { LogIn, LogOut } from 'lucide-react-native';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';

import { useAuth } from '@/shared/auth';
import { AppText, Button, Card, useToast } from '@/shared/ui';

export function AccountSettings() {
  const { t } = useTranslation();
  const router = useRouter();
  const toast = useToast();
  const { session, status, isConfigured, signOut } = useAuth();
  const [busy, setBusy] = useState(false);

  const handleSignOut = async () => {
    setBusy(true);
    try {
      await signOut();
      toast.show('info', t('auth.signedOut'));
    } catch (cause) {
      console.error('Sign out failed', cause);
      toast.show('error', t('errors.generic'));
    } finally {
      setBusy(false);
    }
  };

  if (status === 'signedIn' && session) {
    return (
      <Card title={t('profile.account')}>
        <AppText tone="secondary">{t('profile.signedInAs', { email: session.user.email ?? '' })}</AppText>
        <Button label={t('profile.signOut')} icon={LogOut} variant="secondary" onPress={handleSignOut} loading={busy} />
      </Card>
    );
  }

  return (
    <Card title={t('profile.account')}>
      <AppText tone="secondary">{isConfigured ? t('profile.localMode') : t('auth.notConfigured')}</AppText>
      {isConfigured && (
        <Button label={t('profile.signIn')} icon={LogIn} variant="secondary" onPress={() => router.push('/sign-in')} />
      )}
    </Card>
  );
}
