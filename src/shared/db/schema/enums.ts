/** Enumerations stored as text columns. Kept in one place so modules and validation share them. */

export const DAY_ITEM_TYPES = ['workout', 'meal', 'prep', 'habit', 'task'] as const;
export type DayItemType = (typeof DAY_ITEM_TYPES)[number];

export const DAY_ITEM_STATUSES = ['planned', 'done', 'skipped'] as const;
export type DayItemStatus = (typeof DAY_ITEM_STATUSES)[number];

/** What a day item points to (its details live in the owning module's tables). */
export const DAY_ITEM_REF_TYPES = [
  'workout_plan_day',
  'workout_session',
  'meal_entry',
  'recipe',
  'habit',
] as const;
export type DayItemRefType = (typeof DAY_ITEM_REF_TYPES)[number];

export const GOALS = ['strength', 'muscle', 'fat_loss', 'fitness', 'habits'] as const;
export type Goal = (typeof GOALS)[number];

export const ACTIVITY_LEVELS = ['sedentary', 'light', 'moderate', 'active', 'very_active'] as const;
export type ActivityLevel = (typeof ACTIVITY_LEVELS)[number];

export const SEXES = ['female', 'male'] as const;
export type Sex = (typeof SEXES)[number];

export const MEAL_SLOTS = ['breakfast', 'lunch', 'dinner', 'snack'] as const;
export type MealSlot = (typeof MEAL_SLOTS)[number];

export const PRODUCT_SOURCES = ['base', 'open_food_facts', 'custom'] as const;
export type ProductSource = (typeof PRODUCT_SOURCES)[number];

export const EXERCISE_SOURCES = ['free_exercise_db', 'custom'] as const;
export type ExerciseSource = (typeof EXERCISE_SOURCES)[number];

export const HABIT_AUTO_SOURCES = ['workout', 'water'] as const;
export type HabitAutoSource = (typeof HABIT_AUTO_SOURCES)[number];

export const APP_MODULES = ['workouts', 'nutrition', 'habits'] as const;
export type AppModule = (typeof APP_MODULES)[number];

export const LANGUAGES = ['pl', 'en'] as const;
export type Language = (typeof LANGUAGES)[number];

export const COLOR_SCHEME_PREFERENCES = ['dark', 'light', 'system'] as const;
export type ColorSchemePreference = (typeof COLOR_SCHEME_PREFERENCES)[number];

export const STYLE_VARIANTS = ['mono', 'vivid'] as const;
export type StyleVariant = (typeof STYLE_VARIANTS)[number];

export const UNIT_SYSTEMS = ['metric', 'imperial'] as const;
export type UnitSystem = (typeof UNIT_SYSTEMS)[number];
