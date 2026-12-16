import { CircleAlert } from 'lucide-react-native';
import { StyleSheet, View } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

import { defaultTheme } from '@/shared/theme';

import { AppText } from './AppText';
import { Button } from './Button';

export interface FatalErrorViewProps {
  title: string;
  body: string;
  /** Technical details the user can copy into a bug report. */
  details?: string;
  retry?: { label: string; onPress: () => void };
}

/** Last-resort screen (database failure, unexpected crash). Uses the default theme on purpose. */
export function FatalErrorView({ title, body, details, retry }: FatalErrorViewProps) {
  return (
    <SafeAreaView style={styles.root}>
      <View style={styles.content}>
        <CircleAlert size={32} color={defaultTheme.colors.danger} strokeWidth={defaultTheme.iconStroke} />
        <AppText variant="title" align="center">
          {title}
        </AppText>
        <AppText tone="secondary" align="center">
          {body}
        </AppText>
        {details && (
          <AppText variant="caption" tone="secondary" align="center" selectable>
            {details}
          </AppText>
        )}
        {retry && <Button label={retry.label} onPress={retry.onPress} variant="secondary" />}
      </View>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1, backgroundColor: defaultTheme.colors.background },
  content: { flex: 1, alignItems: 'center', justifyContent: 'center', gap: 12, padding: 24 },
});
