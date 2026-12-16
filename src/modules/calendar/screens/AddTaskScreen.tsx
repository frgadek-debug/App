import { useLocalSearchParams, useRouter } from 'expo-router';
import { X } from 'lucide-react-native';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';

import { useUserId } from '@/shared/auth';
import { isDateKey, todayKey } from '@/shared/lib/date';
import { fieldErrors, type ValidationMessageKey, validationMessage } from '@/shared/lib/validation';
import { AppText, Button, Screen, ScreenHeader, TextField, useToast } from '@/shared/ui';

import { createTask } from '../data/dayItems.repository';
import { TASK_TITLE_MAX_LENGTH, type TaskFormInput, taskFormSchema } from '../data/taskForm';

type FormErrors = Partial<Record<keyof TaskFormInput, ValidationMessageKey>>;

/** Adds a one-off task to a day. Other item types arrive with their modules. */
export function AddTaskScreen() {
  const { t } = useTranslation();
  const router = useRouter();
  const toast = useToast();
  const userId = useUserId();
  const params = useLocalSearchParams<{ date?: string }>();
  const date = isDateKey(params.date) ? params.date : todayKey();

  const [form, setForm] = useState<TaskFormInput>({ title: '', time: '' });
  const [errors, setErrors] = useState<FormErrors>({});
  const [saving, setSaving] = useState(false);

  const close = () => (router.canGoBack() ? router.back() : router.replace('/'));

  const submit = async () => {
    const parsed = taskFormSchema.safeParse(form);
    if (!parsed.success) {
      setErrors(fieldErrors<keyof TaskFormInput>(parsed.error));
      return;
    }
    setErrors({});
    setSaving(true);
    try {
      await createTask(userId, { date, title: parsed.data.title, startTime: parsed.data.time });
      toast.show('success', t('addTask.saved'));
      close();
    } catch (cause) {
      console.error('Could not create task', cause);
      toast.show('error', t('errors.saveFailed'));
    } finally {
      setSaving(false);
    }
  };

  const errorText = (key: ValidationMessageKey | undefined) =>
    validationMessage(t, key, { max: TASK_TITLE_MAX_LENGTH });

  return (
    <Screen
      edges="top-bottom"
      header={
        <ScreenHeader
          title={t('addTask.title')}
          leading={{ icon: X, label: t('common.close'), onPress: close }}
        />
      }
      footer={<Button label={t('addTask.submit')} onPress={submit} loading={saving} testID="add-task-submit" />}
    >
      <TextField
        label={t('addTask.name')}
        placeholder={t('addTask.namePlaceholder')}
        value={form.title}
        onChangeText={(title) => setForm((current) => ({ ...current, title }))}
        error={errorText(errors.title)}
        maxLength={TASK_TITLE_MAX_LENGTH + 20}
        autoFocus
        returnKeyType="next"
        testID="add-task-title"
      />
      <TextField
        label={`${t('addTask.time')} (${t('common.optional')})`}
        placeholder={t('addTask.timePlaceholder')}
        value={form.time}
        onChangeText={(time) => setForm((current) => ({ ...current, time }))}
        error={errorText(errors.time)}
        keyboardType="numbers-and-punctuation"
        maxLength={5}
        testID="add-task-time"
      />
      <AppText variant="caption" tone="secondary">
        {t('addTask.otherTypesSoon')}
      </AppText>
    </Screen>
  );
}
