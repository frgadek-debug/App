import Constants from 'expo-constants';
import { useRouter } from 'expo-router';
import { Target, X } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';

import { AppText, Button, Card, Screen, ScreenHeader } from '@/shared/ui';

import { AccountSettings } from '../components/AccountSettings';
import { AppearanceSettings } from '../components/AppearanceSettings';

/** Profile & settings, opened from the header icon (no fifth tab). */
export function ProfileScreen() {
  const { t } = useTranslation();
  const router = useRouter();
  const close = () => (router.canGoBack() ? router.back() : router.replace('/'));

  return (
    <Screen
      edges="top-bottom"
      testID="profile-screen"
      header={<ScreenHeader title={t('profile.title')} leading={{ icon: X, label: t('common.close'), onPress: close }} />}
    >
      <AppearanceSettings />
      <Card title={t('profile.personalization')}>
        <Button
          label={t('profile.openOnboarding')}
          icon={Target}
          variant="secondary"
          onPress={() => router.push('/onboarding')}
        />
      </Card>
      <AccountSettings />
      <AppText variant="caption" tone="secondary" align="center">
        {t('profile.version', { version: Constants.expoConfig?.version ?? '—' })}
      </AppText>
    </Screen>
  );
}
