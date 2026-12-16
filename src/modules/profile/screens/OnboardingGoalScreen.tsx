import { useRouter } from 'expo-router';
import { Check } from 'lucide-react-native';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Pressable, StyleSheet, View } from 'react-native';

import { useUserId } from '@/shared/auth';
import { type Goal, GOALS } from '@/shared/db/schema/enums';
import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';
import { AppText, Button, ProgressBar, Screen, useToast } from '@/shared/ui';

import { saveGoal } from '../data/profile.repository';

/** Planned onboarding length (concept: ~8 short screens). */
const ONBOARDING_STEPS = 8;

/** Onboarding step 1: main goal. The remaining steps arrive with personalization. */
export function OnboardingGoalScreen() {
  const { t } = useTranslation();
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);
  const router = useRouter();
  const toast = useToast();
  const userId = useUserId();
  const [goal, setGoal] = useState<Goal | null>(null);
  const [saving, setSaving] = useState(false);

  const finish = () => (router.canGoBack() ? router.back() : router.replace('/'));

  const submit = async () => {
    if (!goal) return;
    setSaving(true);
    try {
      await saveGoal(userId, goal);
      toast.show('success', t('onboarding.saved'));
      finish();
    } catch (cause) {
      console.error('Could not save goal', cause);
      toast.show('error', t('errors.saveFailed'));
    } finally {
      setSaving(false);
    }
  };

  return (
    <Screen
      edges="top-bottom"
      testID="onboarding-goal"
      header={
        <View style={styles.header}>
          <ProgressBar progress={1 / ONBOARDING_STEPS} />
          <View style={styles.headerRow}>
            <AppText variant="caption" tone="secondary">
              {t('onboarding.step', { current: 1, total: ONBOARDING_STEPS })}
            </AppText>
            <Pressable onPress={finish} accessibilityRole="button" hitSlop={12}>
              <AppText variant="captionStrong" tone="secondary">
                {t('onboarding.skip')}
              </AppText>
            </Pressable>
          </View>
        </View>
      }
      footer={<Button label={t('onboarding.continue')} onPress={submit} disabled={!goal} loading={saving} />}
    >
      <AppText variant="display">{t('onboarding.title')}</AppText>
      <AppText tone="secondary">{t('onboarding.subtitle')}</AppText>
      <View style={styles.options} accessibilityRole="radiogroup">
        {GOALS.map((option) => {
          const selected = option === goal;
          return (
            <Pressable
              key={option}
              onPress={() => setGoal(option)}
              accessibilityRole="radio"
              accessibilityState={{ checked: selected }}
              style={[styles.option, selected && styles.optionSelected]}
            >
              <AppText variant="bodyStrong" tone={selected ? 'onAccent' : 'primary'} style={styles.optionLabel}>
                {t(`onboarding.goals.${option}`)}
              </AppText>
              {selected && <Check size={20} color={theme.colors.onAccent} strokeWidth={2} />}
            </Pressable>
          );
        })}
      </View>
    </Screen>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    header: { gap: t.space.sm },
    headerRow: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' },
    options: { gap: t.space.xs, marginTop: t.space.xs },
    option: {
      flexDirection: 'row',
      alignItems: 'center',
      minHeight: 56,
      paddingHorizontal: t.space.lg,
      borderRadius: t.radius.tile,
      borderWidth: t.borderWidth,
      borderColor: t.colors.border,
      backgroundColor: t.colors.card,
    },
    optionSelected: { backgroundColor: t.colors.accent, borderColor: t.colors.accent },
    optionLabel: { flex: 1 },
  });
