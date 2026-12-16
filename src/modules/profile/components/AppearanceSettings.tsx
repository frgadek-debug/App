import { useTranslation } from 'react-i18next';

import type { ColorSchemePreference, Language, StyleVariant } from '@/shared/db/schema/enums';
import { type PreferencesPatch, usePreferences } from '@/shared/preferences';
import { Card, SegmentedControl, useToast } from '@/shared/ui';

import { SettingsRow } from './SettingsRow';

/** Theme, style variant (mono vs colorful) and language. Changes apply instantly. */
export function AppearanceSettings() {
  const { t } = useTranslation();
  const toast = useToast();
  const { preferences, update } = usePreferences();

  const save = (patch: PreferencesPatch) => {
    update(patch).catch((cause: unknown) => {
      console.error('Could not update preferences', cause);
      toast.show('error', t('errors.saveFailed'));
    });
  };

  return (
    <Card title={t('profile.appearance')}>
      <SettingsRow label={t('profile.theme')}>
        <SegmentedControl<ColorSchemePreference>
          options={[
            { value: 'dark', label: t('profile.themeDark') },
            { value: 'light', label: t('profile.themeLight') },
            { value: 'system', label: t('profile.themeSystem') },
          ]}
          value={preferences.colorScheme}
          onChange={(colorScheme) => save({ colorScheme })}
          accessibilityLabel={t('profile.theme')}
        />
      </SettingsRow>
      <SettingsRow label={t('profile.style')} hint={t('profile.styleHint')}>
        <SegmentedControl<StyleVariant>
          options={[
            { value: 'mono', label: t('profile.styleMono') },
            { value: 'vivid', label: t('profile.styleVivid') },
          ]}
          value={preferences.styleVariant}
          onChange={(styleVariant) => save({ styleVariant })}
          accessibilityLabel={t('profile.style')}
        />
      </SettingsRow>
      <SettingsRow label={t('profile.language')}>
        <SegmentedControl<Language>
          options={[
            { value: 'pl', label: 'Polski' },
            { value: 'en', label: 'English' },
          ]}
          value={preferences.language}
          onChange={(language) => save({ language })}
          accessibilityLabel={t('profile.language')}
        />
      </SettingsRow>
    </Card>
  );
}
