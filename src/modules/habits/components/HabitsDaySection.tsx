import { Repeat } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';

import { useUserId } from '@/shared/auth';
import type { DateKey } from '@/shared/lib/date';
import { AppText, Badge, Card, EmptyState, SectionHeader, Skeleton, useToast } from '@/shared/ui';

import { setHabitCompleted } from '../data/habits.repository';
import { useHabitsForDay } from '../hooks/useHabitsForDay';
import { HabitTile } from './HabitTile';

/** Habits due on `date`, ticked with one tap. Lives on the Today screen (no separate tab). */
export function HabitsDaySection({ date }: { date: DateKey }) {
  const { t } = useTranslation();
  const userId = useUserId();
  const toast = useToast();
  const { data, error, isLoading } = useHabitsForDay(date);

  const toggle = (habitId: string, completed: boolean) => {
    setHabitCompleted(userId, habitId, date, completed).catch((cause: unknown) => {
      console.error('Could not toggle habit', cause);
      toast.show('error', t('errors.saveFailed'));
    });
  };

  let content;
  if (isLoading && !data) {
    content = <Skeleton height={56} />;
  } else if (error) {
    content = <AppText tone="danger">{t('errors.loadFailed')}</AppText>;
  } else if (!data || data.length === 0) {
    content = (
      <Card>
        <EmptyState icon={Repeat} message={t('habitsSection.empty')} badge={t('common.soon')} />
      </Card>
    );
  } else {
    content = (
      <View style={styles.list}>
        {data.map(({ habit, completed }) => (
          <HabitTile
            key={habit.id}
            habit={habit}
            completed={completed}
            onToggle={() => toggle(habit.id, !completed)}
            checkLabel={`${habit.name}: ${completed ? t('today.markPlanned') : t('today.markDone')}`}
          />
        ))}
      </View>
    );
  }

  return (
    <View style={styles.root}>
      <SectionHeader
        title={t('habitsSection.title')}
        trailing={data && data.length > 0 ? <Badge label={`${data.filter((h) => h.completed).length} / ${data.length}`} /> : undefined}
      />
      {content}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { gap: 12 },
  list: { gap: 8 },
});
