import { CircleAlert, CircleCheck, Info, type LucideIcon } from 'lucide-react-native';
import {
  createContext,
  type PropsWithChildren,
  use,
  useCallback,
  useEffect,
  useMemo,
  useRef,
  useState,
} from 'react';
import { StyleSheet, View } from 'react-native';
import Animated, { FadeInUp, FadeOutUp } from 'react-native-reanimated';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

import { type Theme, useTheme, useThemedStyles } from '@/shared/theme';

import { AppText } from './AppText';

export type ToastKind = 'success' | 'error' | 'info';

interface ToastMessage {
  id: number;
  kind: ToastKind;
  message: string;
}

interface ToastContextValue {
  show: (kind: ToastKind, message: string) => void;
}

const ToastContext = createContext<ToastContextValue | null>(null);

const TOAST_DURATION_MS = 3000;

const ICONS: Record<ToastKind, LucideIcon> = {
  success: CircleCheck,
  error: CircleAlert,
  info: Info,
};

/** Short, non-blocking feedback after async actions (saved, failed to save…). */
export function ToastProvider({ children }: PropsWithChildren) {
  const [toast, setToast] = useState<ToastMessage | null>(null);
  const nextId = useRef(0);

  const show = useCallback((kind: ToastKind, message: string) => {
    nextId.current += 1;
    setToast({ id: nextId.current, kind, message });
  }, []);

  useEffect(() => {
    if (!toast) return;
    const timer = setTimeout(() => setToast(null), TOAST_DURATION_MS);
    return () => clearTimeout(timer);
  }, [toast]);

  const value = useMemo(() => ({ show }), [show]);

  return (
    <ToastContext value={value}>
      {children}
      {toast && <ToastView key={toast.id} toast={toast} />}
    </ToastContext>
  );
}

function ToastView({ toast }: { toast: ToastMessage }) {
  const theme = useTheme();
  const styles = useThemedStyles(createStyles);
  const insets = useSafeAreaInsets();
  const Icon = ICONS[toast.kind];
  const iconColor = toast.kind === 'error' ? theme.colors.danger : theme.colors.textPrimary;

  return (
    <View pointerEvents="box-none" style={[styles.host, { top: insets.top + theme.space.xs }]}>
      <Animated.View
        entering={FadeInUp.duration(theme.motion.base)}
        exiting={FadeOutUp.duration(theme.motion.fast)}
        style={styles.toast}
        accessibilityRole="alert"
        accessibilityLiveRegion="polite"
      >
        <Icon size={20} color={iconColor} strokeWidth={theme.iconStroke} />
        <AppText variant="bodyStrong" style={styles.text}>
          {toast.message}
        </AppText>
      </Animated.View>
    </View>
  );
}

export function useToast(): ToastContextValue {
  const value = use(ToastContext);
  if (!value) throw new Error('useToast must be used inside ToastProvider');
  return value;
}

const createStyles = (t: Theme) =>
  StyleSheet.create({
    host: { position: 'absolute', left: t.space.md, right: t.space.md, alignItems: 'center' },
    toast: {
      flexDirection: 'row',
      alignItems: 'center',
      gap: t.space.xs,
      maxWidth: 480,
      paddingHorizontal: t.space.md,
      paddingVertical: t.space.sm,
      borderRadius: t.radius.pill,
      backgroundColor: t.colors.surface,
      borderWidth: t.borderWidth,
      borderColor: t.colors.border,
    },
    text: { flexShrink: 1 },
  });
