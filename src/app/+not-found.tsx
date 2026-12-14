import { useRouter } from 'expo-router';
import { Compass } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';

import { EmptyState, Screen } from '@/shared/ui';

export default function NotFoundScreen() {
  const { t } = useTranslation();
  const router = useRouter();
  return (
    <Screen edges="top-bottom">
      <EmptyState
        icon={Compass}
        message={t('notFound.title')}
        action={{ label: t('notFound.back'), onPress: () => router.replace('/') }}
      />
    </Screen>
  );
}
