import { Redirect, useLocalSearchParams, useRouter } from 'expo-router';
import { ChevronLeft } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';

import { type DateKey, isDateKey } from '@/shared/lib/date';

import { DayView } from '../components/DayView';

/** Any date opened from the calendar: the same view as Today. */
export function DayScreen() {
  const { t } = useTranslation();
  const router = useRouter();
  const { date } = useLocalSearchParams<{ date: string }>();

  if (!isDateKey(date)) return <Redirect href="/" />;

  const selectDate = (next: DateKey) => router.setParams({ date: next });

  return (
    <DayView
      date={date}
      onSelectDate={selectDate}
      leading={{
        icon: ChevronLeft,
        label: t('tabs.calendar'),
        onPress: () => (router.canGoBack() ? router.back() : router.replace('/calendar')),
      }}
    />
  );
}
