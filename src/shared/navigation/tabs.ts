import { CalendarDays, Dumbbell, House, type LucideIcon, Utensils } from 'lucide-react-native';

export interface TabItem {
  /** Route name inside src/app/(tabs). */
  name: 'index' | 'calendar' | 'workouts' | 'nutrition';
  href: '/' | '/calendar' | '/workouts' | '/nutrition';
  icon: LucideIcon;
  labelKey: 'tabs.today' | 'tabs.calendar' | 'tabs.workouts' | 'tabs.nutrition';
}

/** Max 4 tabs (product rule). Habits live on Today; profile sits behind the header icon. */
export const TAB_ITEMS: readonly TabItem[] = [
  { name: 'index', href: '/', icon: House, labelKey: 'tabs.today' },
  { name: 'calendar', href: '/calendar', icon: CalendarDays, labelKey: 'tabs.calendar' },
  { name: 'workouts', href: '/workouts', icon: Dumbbell, labelKey: 'tabs.workouts' },
  { name: 'nutrition', href: '/nutrition', icon: Utensils, labelKey: 'tabs.nutrition' },
];
