import { useRouter } from 'expo-router';
import { CircleUserRound, type LucideIcon } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';

import { type Theme, useThemedStyles } from '@/shared/theme';

import { IconButton } from './IconButton';
import { Pill } from './Pill';

export interface HeaderAction {
  icon: LucideIcon;
  label: string;
  onPress: () => void;
}

export interface ScreenHeaderProps {
  title: string;
  /** One action related to the screen, on the right. */
  action?: HeaderAction;
  /** Replaces the profile button (e.g. "close" on modal screens). */
  leading?: HeaderAction;
}

/** Profile icon on the left, the screen name in an accent pill, one optional action on the right. */
export function ScreenHeader({ title, action, leading }: ScreenHeaderProps) {
  const router = useRouter();
  const { t } = useTranslation();
  const styles = useThemedStyles(createStyles);

  const left = leading ?? {
    icon: CircleUserRound,
    label: t('common.profile'),
    onPress: () => router.push('/profile'),
  };

  return (
    <View style={styles.row}>
      <IconButton icon={left.icon} accessibilityLabel={left.label} onPress={left.onPress} variant="ghost" />
      <View style={styles.center}>
        <Pill label={title} active />
      </View>
      {action ? (
        <IconButton icon={action.icon} accessibilityLabel={action.label} onPress={action.onPress} variant="ghost" />
      ) : (
        <View style={styles.placeholder} />
      )}
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    row: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between' },
    center: { flex: 1, alignItems: 'center' },
    placeholder: { width: t.touchTarget, height: t.touchTarget },
  });
