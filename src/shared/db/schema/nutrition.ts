import { index, integer, real, sqliteTable, text } from 'drizzle-orm/sqlite-core';

import { catalogColumns, syncColumns } from './columns';
import { MEAL_SLOTS, PRODUCT_SOURCES } from './enums';

/** Produkt: nutrition values per 100 g. Base/Open Food Facts rows have userId = null. */
export const products = sqliteTable(
  'products',
  {
    ...catalogColumns(),
    name: text('name').notNull(),
    brand: text('brand'),
    barcode: text('barcode'),
    kcalPer100g: real('kcal_per_100g').notNull(),
    proteinPer100g: real('protein_per_100g').notNull(),
    fatPer100g: real('fat_per_100g').notNull(),
    carbsPer100g: real('carbs_per_100g').notNull(),
    fiberPer100g: real('fiber_per_100g'),
    servingG: real('serving_g'),
    source: text('source', { enum: PRODUCT_SOURCES }).notNull(),
    isFavorite: integer('is_favorite', { mode: 'boolean' }).notNull().default(false),
  },
  (t) => [index('products_barcode_idx').on(t.barcode)],
);

/** Przepis: ingredients in grams, optional "prepare a day earlier". */
export const recipes = sqliteTable('recipes', {
  ...syncColumns(),
  name: text('name').notNull(),
  servings: integer('servings').notNull().default(1),
  prepMinutes: integer('prep_minutes'),
  prepDayBefore: integer('prep_day_before', { mode: 'boolean' }).notNull().default(false),
  instructions: text('instructions'),
  isFavorite: integer('is_favorite', { mode: 'boolean' }).notNull().default(false),
});

export const recipeIngredients = sqliteTable('recipe_ingredients', {
  ...syncColumns(),
  recipeId: text('recipe_id')
    .notNull()
    .references(() => recipes.id),
  productId: text('product_id')
    .notNull()
    .references(() => products.id),
  grams: real('grams').notNull(),
});

/**
 * WpisPosiłku. Nutrition values are snapshotted at logging time,
 * so editing a product later never rewrites past days.
 */
export const mealEntries = sqliteTable(
  'meal_entries',
  {
    ...syncColumns(),
    date: text('date').notNull(),
    mealSlot: text('meal_slot', { enum: MEAL_SLOTS }).notNull(),
    productId: text('product_id').references(() => products.id),
    recipeId: text('recipe_id').references(() => recipes.id),
    name: text('name').notNull(),
    grams: real('grams').notNull(),
    kcal: real('kcal').notNull(),
    proteinG: real('protein_g').notNull(),
    fatG: real('fat_g').notNull(),
    carbsG: real('carbs_g').notNull(),
    fiberG: real('fiber_g'),
  },
  (t) => [index('meal_entries_user_date_idx').on(t.userId, t.date)],
);

export const waterEntries = sqliteTable(
  'water_entries',
  {
    ...syncColumns(),
    date: text('date').notNull(),
    amountMl: integer('amount_ml').notNull(),
  },
  (t) => [index('water_entries_user_date_idx').on(t.userId, t.date)],
);
