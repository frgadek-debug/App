/**
 * @jest-environment node
 */
import { DatabaseSync } from 'node:sqlite';

import { migrations } from './migrations.generated';

const EXPECTED_TABLES = [
  'daily_goals',
  'day_items',
  'exercises',
  'habit_completions',
  'habits',
  'meal_entries',
  'preferences',
  'products',
  'profiles',
  'recipe_ingredients',
  'recipes',
  'water_entries',
  'weight_entries',
  'workout_plan_days',
  'workout_plan_exercises',
  'workout_plans',
  'workout_sessions',
  'workout_sets',
];

describe('database migrations', () => {
  it('apply cleanly to an empty SQLite database', () => {
    const database = new DatabaseSync(':memory:');
    database.exec('PRAGMA foreign_keys = ON;');

    for (const entry of migrations.journal.entries) {
      const key = `m${String(entry.idx).padStart(4, '0')}` as keyof typeof migrations.migrations;
      const statements = migrations.migrations[key].split('--> statement-breakpoint');
      statements.forEach((statement) => database.exec(statement));
    }

    const tables = database
      .prepare("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")
      .all()
      .map((row) => String(row.name));
    expect(tables).toEqual(EXPECTED_TABLES);

    const syncColumns = ['id', 'user_id', 'created_at', 'updated_at', 'deleted_at'];
    for (const table of EXPECTED_TABLES) {
      const columns = database
        .prepare(`PRAGMA table_info(${table})`)
        .all()
        .map((row) => String(row.name));
      expect(columns).toEqual(expect.arrayContaining(syncColumns));
    }
    database.close();
  });
});
