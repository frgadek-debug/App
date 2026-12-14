import { useRouter } from 'expo-router';
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';

import type { DateKey } from '@/shared/lib/date';
import { useTheme } from '@/shared/theme';
import { AppText, Button, Card, ProgressRing, Skeleton } from '@/shared/ui';

import { useNutritionDay } from '../hooks/useNutritionDay';
import { MacroRow } from './MacroRow';

/** Calorie ring + macros for the day. Going over the goal is shown neutrally, never in red. */
export function NutritionDayCard({ date }: { date: DateKey }) {
  const { t } = useTranslation();
  const theme = useTheme();
  const router = useRouter();
  const { data, error, isLoading } = useNutritionDay(date);

  if (isLoading && !data) return <Skeleton height={180} radius={theme.radius.card} />;

  if (error || !data) {
    return (
      <Card title={t('nutritionCard.title')}>
        <AppText tone="danger">{t('errors.loadFailed')}</AppText>
      </Card>
    );
  }

  const { totals, goals } = data;

  if (!goals) {
    return (
      <Card title={t('nutritionCard.title')} testID="nutrition-card-no-goal">
        <AppText tone="secondary">{t('nutritionCard.noGoal')}</AppText>
        <Button label={t('nutritionCard.setGoal')} variant="secondary" onPress={() => router.push('/onboarding')} />
      </Card>
    );
  }

  const remaining = goals.kcal - totals.kcal;
  const isOver = remaining < 0;

  return (
    <Card title={t('nutritionCard.title')} onPress={() => router.push('/nutrition')}>
      <View style={styles.row}>
        <ProgressRing
          progress={totals.kcal / goals.kcal}
          color={theme.colors.macro.kcal}
          accessibilityLabel={t('nutritionCard.eatenOfGoal', { eaten: Math.round(totals.kcal), goal: goals.kcal })}
        >
          <AppText variant="caption" tone="secondary">
            {isOver ? t('nutritionCard.over') : t('nutritionCard.left')}
          </AppText>
          <AppText variant="numberSmall">{Math.abs(Math.round(remaining))}</AppText>
          <AppText variant="caption" tone="secondary">
            {t('nutritionCard.unit')}
          </AppText>
        </ProgressRing>
        <View style={styles.macros}>
          <MacroRow label={t('nutritionCard.protein')} value={totals.proteinG} goal={goals.proteinG} color={theme.colors.macro.protein} />
          <MacroRow label={t('nutritionCard.carbs')} value={totals.carbsG} goal={goals.carbsG} color={theme.colors.macro.carbs} />
          <MacroRow label={t('nutritionCard.fat')} value={totals.fatG} goal={goals.fatG} color={theme.colors.macro.fat} />
        </View>
      </View>
    </Card>
  );
}

const styles = StyleSheet.create({
  row: { flexDirection: 'row', alignItems: 'center', gap: 16 },
  macros: { flex: 1, gap: 10 },
});
