import { useRouter } from 'expo-router';
import { ListChecks } from 'lucide-react-native';
import { useTranslation } from 'react-i18next';
import { StyleSheet, View } from 'react-native';

import { useUserId } from '@/shared/auth';
import type { DateKey } from '@/shared/lib/date';
import { AppText, Card, Checkbox, EmptyState, ListRow, SectionHeader, Skeleton, useToast } from '@/shared/ui';

import { type DayItem, setDayItemStatus } from '../data/dayItems.repository';
import { useDayItems } from '../hooks/useDayItems';

/** The day's timeline (ElementyDnia), shared by the Today screen and any calendar day. */
export function DayTimeline({ date }: { date: DateKey }) {
  const { t } = useTranslation();
  const router = useRouter();
  const userId = useUserId();
  const toast = useToast();
  const { data: items, error, isLoading } = useDayItems(date);

  const toggle = (item: DayItem) => {
    const next = item.status === 'done' ? 'planned' : 'done';
    setDayItemStatus(userId, item.id, next).catch((cause: unknown) => {
      console.error('Could not update day item', cause);
      toast.show('error', t('errors.saveFailed'));
    });
  };

  const addTask = () => router.push({ pathname: '/add-task', params: { date } });

  let content;
  if (isLoading && !items) {
    content = (
      <View style={styles.skeletons}>
        <Skeleton height={48} />
        <Skeleton height={48} />
      </View>
    );
  } else if (error) {
    content = <AppText tone="danger">{t('errors.loadFailed')}</AppText>;
  } else if (!items || items.length === 0) {
    content = (
      <EmptyState
        icon={ListChecks}
        message={t('today.timelineEmpty')}
        action={{ label: t('common.add'), onPress: addTask }}
        testID="timeline-empty"
      />
    );
  } else {
    content = (
      <Card>
        {items.map((item) => {
          const done = item.status === 'done';
          return (
            <ListRow
              key={item.id}
              testID={`day-item-${item.id}`}
              leading={item.startTime ?? '—'}
              title={item.title}
              subtitle={t(`dayItemTypes.${item.type}`)}
              muted={done}
              trailing={
                <Checkbox
                  checked={done}
                  onToggle={() => toggle(item)}
                  accessibilityLabel={`${item.title}: ${done ? t('today.markPlanned') : t('today.markDone')}`}
                />
              }
            />
          );
        })}
      </Card>
    );
  }

  return (
    <View style={styles.root}>
      <SectionHeader title={t('today.timelineTitle')} />
      {content}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { gap: 12 },
  skeletons: { gap: 8 },
});
