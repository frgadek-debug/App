import { Utensils } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';

import { EmptyState, Screen, ScreenHeader } from '@/shared/ui';

/** Food tab skeleton. Diary, product search, scanner and water arrive in stage 5. */
export function NutritionScreen() {
  const { t } = useTranslation();
  return (
    <Screen header={<ScreenHeader title={t('nutrition.title')} />}>
      <EmptyState
        icon={Utensils}
        title={t('nutrition.emptyTitle')}
        message={t('nutrition.emptyBody')}
        badge={t('common.soon')}
        testID="nutrition-empty"
      />
    </Screen>
  );
}
