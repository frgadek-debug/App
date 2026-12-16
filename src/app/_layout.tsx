import '@/shared/i18n';

import {
  Geist_400Regular,
  Geist_500Medium,
  Geist_600SemiBold,
  Geist_700Bold,
  useFonts,
} from '@expo-google-fonts/geist';
import { GeistMono_500Medium, GeistMono_700Bold } from '@expo-google-fonts/geist-mono';
import { type ErrorBoundaryProps } from 'expo-router';
import * as SplashScreen from 'expo-splash-screen';
import { useTranslation } from 'react-i18next';
import { GestureHandlerRootView } from 'react-native-gesture-handler';

import { AppShell } from '@/shared/app/AppShell';
import { AuthProvider } from '@/shared/auth';
import { DatabaseProvider } from '@/shared/db/DatabaseProvider';
import { PreferencesProvider } from '@/shared/preferences';
import { FatalErrorView } from '@/shared/ui';

void SplashScreen.preventAutoHideAsync();

/**
 * Startup order: fonts → database migrations → session → preferences → themed app.
 * The native splash screen stays visible until the themed app has mounted.
 */
export default function RootLayout() {
  const { t } = useTranslation();
  const [fontsLoaded, fontError] = useFonts({
    Geist_400Regular,
    Geist_500Medium,
    Geist_600SemiBold,
    Geist_700Bold,
    GeistMono_500Medium,
    GeistMono_700Bold,
  });

  if (!fontsLoaded && !fontError) return null;

  return (
    <GestureHandlerRootView style={{ flex: 1 }}>
      <DatabaseProvider
        renderError={(message) => {
          void SplashScreen.hideAsync();
          return (
            <FatalErrorView title={t('errors.databaseTitle')} body={t('errors.databaseBody')} details={message} />
          );
        }}
      >
        <AuthProvider>
          <PreferencesProvider>
            <AppShell />
          </PreferencesProvider>
        </AuthProvider>
      </DatabaseProvider>
    </GestureHandlerRootView>
  );
}

/** Catches unexpected render errors anywhere below the root layout. */
export function ErrorBoundary({ error, retry }: ErrorBoundaryProps) {
  const { t } = useTranslation();
  return (
    <FatalErrorView
      title={t('errors.generic')}
      body={t('errors.crashBody')}
      details={error.message}
      retry={{ label: t('common.retry'), onPress: () => void retry() }}
    />
  );
}
