import { useRouter } from 'expo-router';
import { X } from 'lucide-react-native';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';

import { type AuthResult, type Credentials, credentialsSchema, PASSWORD_MIN_LENGTH, useAuth } from '@/shared/auth';
import { fieldErrors, type ValidationMessageKey, validationMessage } from '@/shared/lib/validation';
import { AppText, Button, Screen, ScreenHeader, TextField, useToast } from '@/shared/ui';

type Mode = 'signIn' | 'signUp';
type FormErrors = Partial<Record<keyof Credentials, ValidationMessageKey>>;

/** E-mail sign-in / sign-up. The app stays fully usable without an account. */
export function SignInScreen() {
  const { t } = useTranslation();
  const router = useRouter();
  const toast = useToast();
  const { signIn, signUp, isConfigured } = useAuth();
  const [mode, setMode] = useState<Mode>('signIn');
  const [form, setForm] = useState<Credentials>({ email: '', password: '' });
  const [errors, setErrors] = useState<FormErrors>({});
  const [busy, setBusy] = useState(false);

  const close = () => (router.canGoBack() ? router.back() : router.replace('/'));

  const handleResult = (result: AuthResult) => {
    if (result.ok) {
      if (result.needsEmailConfirmation) toast.show('info', t('auth.checkEmail'));
      close();
      return;
    }
    const messages = {
      invalidCredentials: t('auth.invalidCredentials'),
      notConfigured: t('auth.notConfigured'),
      failed: t('auth.failed'),
    } as const;
    toast.show('error', messages[result.reason]);
  };

  const submit = async () => {
    const parsed = credentialsSchema.safeParse(form);
    if (!parsed.success) {
      setErrors(fieldErrors<keyof Credentials>(parsed.error));
      return;
    }
    setErrors({});
    setBusy(true);
    try {
      handleResult(await (mode === 'signIn' ? signIn(parsed.data) : signUp(parsed.data)));
    } finally {
      setBusy(false);
    }
  };

  const errorText = (key: ValidationMessageKey | undefined) =>
    validationMessage(t, key, { min: PASSWORD_MIN_LENGTH });

  return (
    <Screen
      edges="top-bottom"
      header={
        <ScreenHeader
          title={mode === 'signIn' ? t('auth.title') : t('auth.signUpTitle')}
          leading={{ icon: X, label: t('common.close'), onPress: close }}
        />
      }
      footer={
        <View style={styles.footer}>
          <Button
            label={mode === 'signIn' ? t('auth.submitSignIn') : t('auth.submitSignUp')}
            onPress={submit}
            loading={busy}
            disabled={!isConfigured}
          />
          <Button label={t('auth.continueLocal')} variant="ghost" onPress={close} />
        </View>
      }
    >
      <AppText tone="secondary">{isConfigured ? t('auth.subtitle') : t('auth.notConfigured')}</AppText>
      <TextField
        label={t('auth.email')}
        value={form.email}
        onChangeText={(email) => setForm((current) => ({ ...current, email }))}
        error={errorText(errors.email)}
        keyboardType="email-address"
        autoCapitalize="none"
        autoComplete="email"
        textContentType="emailAddress"
      />
      <TextField
        label={t('auth.password')}
        value={form.password}
        onChangeText={(password) => setForm((current) => ({ ...current, password }))}
        error={errorText(errors.password)}
        secureTextEntry
        autoCapitalize="none"
        autoComplete={mode === 'signIn' ? 'current-password' : 'new-password'}
        textContentType={mode === 'signIn' ? 'password' : 'newPassword'}
        onSubmitEditing={submit}
      />
      <Button
        label={mode === 'signIn' ? t('auth.toSignUp') : t('auth.toSignIn')}
        variant="ghost"
        onPress={() => setMode((current) => (current === 'signIn' ? 'signUp' : 'signIn'))}
      />
    </Screen>
  );
}

const styles = StyleSheet.create({
  footer: { gap: 4 },
});
