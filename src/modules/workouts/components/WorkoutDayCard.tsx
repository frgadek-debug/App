import { useRouter } from 'expo-router';
import { Dumbbell } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';

import type { DateKey } from '@/shared/lib/date';
import { useTheme } from '@/shared/theme';
import { AppText, Card, Skeleton } from '@/shared/ui';

import { useWorkoutsForDay } from '../hooks/useWorkoutsForDay';

/** Today's workout at a glance; tapping opens the Training tab. */
export function WorkoutDayCard({ date }: { date: DateKey }) {
  const { t } = useTranslation();
  const theme = useTheme();
  const router = useRouter();
  const { data, error, isLoading } = useWorkoutsForDay(date);

  if (isLoading && !data) return <Skeleton height={88} radius={theme.radius.card} />;

  const workout = data?.[0];
  let body;
  if (error) body = <AppText tone="danger">{t('errors.loadFailed')}</AppText>;
  else if (!workout) body = <AppText tone="secondary">{t('workoutCard.none')}</AppText>;
  else
    body = (
      <AppText variant="bodyStrong">
        {workout.startTime ? `${workout.startTime} · ${workout.title}` : workout.title}
      </AppText>
    );

  return (
    <Card title={t('workoutCard.title')} onPress={() => router.push('/workouts')} testID="workout-card">
      <View style={styles.row}>
        <Dumbbell size={20} color={theme.colors.textSecondary} strokeWidth={theme.iconStroke} />
        <View style={styles.text}>{body}</View>
      </View>
    </Card>
  );
}

const styles = StyleSheet.create({
  row: { flexDirection: 'row', alignItems: 'center', gap: 12 },
  text: { flex: 1 },
});
