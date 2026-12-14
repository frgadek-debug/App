import { StyleSheet, TextInput, type TextInputProps, View } from 'react-native';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

export interface TextFieldProps
  extends Pick<
    TextInputProps,
    | 'value'
    | 'onChangeText'
    | 'placeholder'
    | 'keyboardType'
    | 'secureTextEntry'
    | 'autoComplete'
    | 'autoCapitalize'
    | 'autoFocus'
    | 'maxLength'
    | 'onSubmitEditing'
    | 'returnKeyType'
    | 'textContentType'
  > {
  label: string;
  /** Translated validation message shown under the field. */
  error?: string;
  testID?: string;
}

export function TextField({ label, error, testID, ...inputProps }: TextFieldProps) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);

  return (
    <View style={styles.root}>
      <AppText variant="captionStrong" tone="secondary">
        {label}
      </AppText>
      <TextInput
        {...inputProps}
        testID={testID}
        accessibilityLabel={label}
        placeholderTextColor={theme.colors.textSecondary}
        selectionColor={theme.colors.accent}
        style={[styles.input, error ? styles.inputError : null]}
      />
      {error && (
        <AppText variant="caption" tone="danger" accessibilityLiveRegion="polite">
          {error}
        </AppText>
      )}
    </View>
  );
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    root: { gap: t.space.xxs },
    input: {
      ...t.type.body,
      color: t.colors.textPrimary,
      backgroundColor: t.colors.surface,
      borderRadius: t.radius.field,
      borderWidth: t.borderWidth,
      borderColor: t.colors.border,
      paddingHorizontal: t.space.md,
      minHeight: 48,
    },
    inputError: { borderColor: t.colors.danger },
  });
