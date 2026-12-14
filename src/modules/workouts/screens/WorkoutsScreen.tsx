import { Dumbbell } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';

import { EmptyState, Screen, ScreenHeader } from '@/shared/ui';

/** Training tab skeleton. Plans, session logging and progression arrive in stage 4. */
export function WorkoutsScreen() {
  const { t } = useTranslation();
  return (
    <Screen header={<ScreenHeader title={t('workouts.title')} />}>
      <EmptyState
        icon={Dumbbell}
        title={t('workouts.emptyTitle')}
        message={t('workouts.emptyBody')}
        badge={t('common.soon')}
        testID="workouts-empty"
      />
    </Screen>
  );
}
