"""Schema version 1: the whole data model from the concept document.

Day keys ("date", "effective_from") are local "YYYY-MM-DD" strings; moments are ISO 8601
UTC strings. CHECK constraints guard enums and value ranges as a last line of defence
behind the Pydantic validation in each module.
"""

# Columns every synced table starts with (see records.py).
_SYNC = """
    id          TEXT PRIMARY KEY NOT NULL,
    user_id     TEXT NOT NULL,
    created_at  TEXT NOT NULL,
    updated_at  TEXT NOT NULL,
    deleted_at  TEXT"""

# Catalog tables: built-in rows have no owner (user_id IS NULL).
_CATALOG = """
    id          TEXT PRIMARY KEY NOT NULL,
    user_id     TEXT,
    created_at  TEXT NOT NULL,
    updated_at  TEXT NOT NULL,
    deleted_at  TEXT"""

SCHEMA_V1 = f"""
-- ElementDnia: the single timeline entity behind the Today screen and the calendar.
CREATE TABLE day_items ({_SYNC},
    date            TEXT NOT NULL,
    start_time      TEXT,
    end_time        TEXT,
    type            TEXT NOT NULL CHECK (type IN ('workout', 'meal', 'prep', 'habit', 'task')),
    title           TEXT NOT NULL CHECK (length(trim(title)) > 0),
    status          TEXT NOT NULL DEFAULT 'planned'
                    CHECK (status IN ('planned', 'done', 'skipped')),
    repeat_weekdays TEXT,
    ref_type        TEXT CHECK (ref_type IN
                    ('workout_plan_day', 'workout_session', 'meal_entry', 'recipe', 'habit')),
    ref_id          TEXT,
    notes           TEXT,
    completed_at    TEXT
);
CREATE INDEX day_items_user_date_idx ON day_items (user_id, date);

CREATE TABLE habits ({_SYNC},
    name          TEXT NOT NULL CHECK (length(trim(name)) > 0),
    icon          TEXT NOT NULL,
    color_key     TEXT NOT NULL,
    weekdays      TEXT NOT NULL,
    target_value  REAL CHECK (target_value IS NULL OR target_value > 0),
    target_unit   TEXT,
    auto_source   TEXT CHECK (auto_source IN ('workout', 'water')),
    sort_order    INTEGER NOT NULL DEFAULT 0,
    archived_at   TEXT
);
CREATE INDEX habits_user_idx ON habits (user_id);

CREATE TABLE habit_completions ({_SYNC},
    habit_id  TEXT NOT NULL REFERENCES habits (id),
    date      TEXT NOT NULL,
    value     REAL NOT NULL DEFAULT 1 CHECK (value >= 0)
);
CREATE UNIQUE INDEX habit_completions_habit_date_idx ON habit_completions (habit_id, date);
CREATE INDEX habit_completions_user_date_idx ON habit_completions (user_id, date);

CREATE TABLE exercises ({_CATALOG},
    name               TEXT NOT NULL,
    name_pl            TEXT,
    primary_muscles    TEXT NOT NULL,
    secondary_muscles  TEXT NOT NULL,
    equipment          TEXT,
    image_url          TEXT,
    source             TEXT NOT NULL CHECK (source IN ('free_exercise_db', 'custom')),
    source_id          TEXT
);

CREATE TABLE workout_plans ({_SYNC},
    name       TEXT NOT NULL,
    weekdays   TEXT NOT NULL,
    is_active  INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE workout_plan_days ({_SYNC},
    plan_id     TEXT NOT NULL REFERENCES workout_plans (id),
    name        TEXT NOT NULL,
    weekday     INTEGER CHECK (weekday BETWEEN 1 AND 7),
    sort_order  INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE workout_plan_exercises ({_SYNC},
    plan_day_id      TEXT NOT NULL REFERENCES workout_plan_days (id),
    exercise_id      TEXT NOT NULL REFERENCES exercises (id),
    sort_order       INTEGER NOT NULL DEFAULT 0,
    target_sets      INTEGER NOT NULL CHECK (target_sets > 0),
    target_reps_min  INTEGER NOT NULL CHECK (target_reps_min > 0),
    target_reps_max  INTEGER NOT NULL CHECK (target_reps_max >= target_reps_min),
    rest_seconds     INTEGER NOT NULL DEFAULT 120 CHECK (rest_seconds >= 0)
);

CREATE TABLE workout_sessions ({_SYNC},
    date         TEXT NOT NULL,
    plan_day_id  TEXT REFERENCES workout_plan_days (id),
    title        TEXT NOT NULL,
    started_at   TEXT NOT NULL,
    finished_at  TEXT,
    notes        TEXT
);
CREATE INDEX workout_sessions_user_date_idx ON workout_sessions (user_id, date);

CREATE TABLE workout_sets ({_SYNC},
    session_id    TEXT NOT NULL REFERENCES workout_sessions (id),
    exercise_id   TEXT NOT NULL REFERENCES exercises (id),
    set_index     INTEGER NOT NULL CHECK (set_index >= 0),
    reps          INTEGER NOT NULL CHECK (reps >= 0),
    weight_kg     REAL NOT NULL CHECK (weight_kg >= 0),
    rpe           REAL CHECK (rpe IS NULL OR rpe BETWEEN 1 AND 10),
    rir           INTEGER CHECK (rir IS NULL OR rir >= 0),
    is_warmup     INTEGER NOT NULL DEFAULT 0,
    completed_at  TEXT
);
CREATE INDEX workout_sets_session_idx ON workout_sets (session_id);

-- Produkt: nutrition values per 100 g.
CREATE TABLE products ({_CATALOG},
    name              TEXT NOT NULL,
    brand             TEXT,
    barcode           TEXT,
    kcal_per_100g     REAL NOT NULL CHECK (kcal_per_100g >= 0),
    protein_per_100g  REAL NOT NULL CHECK (protein_per_100g >= 0),
    fat_per_100g      REAL NOT NULL CHECK (fat_per_100g >= 0),
    carbs_per_100g    REAL NOT NULL CHECK (carbs_per_100g >= 0),
    fiber_per_100g    REAL CHECK (fiber_per_100g IS NULL OR fiber_per_100g >= 0),
    serving_g         REAL CHECK (serving_g IS NULL OR serving_g > 0),
    source            TEXT NOT NULL CHECK (source IN ('base', 'open_food_facts', 'custom')),
    is_favorite       INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX products_barcode_idx ON products (barcode);

CREATE TABLE recipes ({_SYNC},
    name             TEXT NOT NULL,
    servings         INTEGER NOT NULL DEFAULT 1 CHECK (servings > 0),
    prep_minutes     INTEGER CHECK (prep_minutes IS NULL OR prep_minutes >= 0),
    prep_day_before  INTEGER NOT NULL DEFAULT 0,
    instructions     TEXT,
    is_favorite      INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE recipe_ingredients ({_SYNC},
    recipe_id   TEXT NOT NULL REFERENCES recipes (id),
    product_id  TEXT NOT NULL REFERENCES products (id),
    grams       REAL NOT NULL CHECK (grams > 0)
);

-- WpisPosiłku: values are snapshotted, so editing a product never rewrites past days.
CREATE TABLE meal_entries ({_SYNC},
    date        TEXT NOT NULL,
    meal_slot   TEXT NOT NULL CHECK (meal_slot IN ('breakfast', 'lunch', 'dinner', 'snack')),
    product_id  TEXT REFERENCES products (id),
    recipe_id   TEXT REFERENCES recipes (id),
    name        TEXT NOT NULL,
    grams       REAL NOT NULL CHECK (grams > 0),
    kcal        REAL NOT NULL CHECK (kcal >= 0),
    protein_g   REAL NOT NULL CHECK (protein_g >= 0),
    fat_g       REAL NOT NULL CHECK (fat_g >= 0),
    carbs_g     REAL NOT NULL CHECK (carbs_g >= 0),
    fiber_g     REAL CHECK (fiber_g IS NULL OR fiber_g >= 0)
);
CREATE INDEX meal_entries_user_date_idx ON meal_entries (user_id, date);

CREATE TABLE water_entries ({_SYNC},
    date       TEXT NOT NULL,
    amount_ml  INTEGER NOT NULL CHECK (amount_ml > 0)
);
CREATE INDEX water_entries_user_date_idx ON water_entries (user_id, date);

-- Profil: body data behind the calorie targets. One row per user.
CREATE TABLE profiles ({_SYNC},
    birth_year      INTEGER CHECK (birth_year IS NULL OR birth_year BETWEEN 1900 AND 2100),
    sex             TEXT CHECK (sex IN ('female', 'male')),
    height_cm       REAL CHECK (height_cm IS NULL OR height_cm BETWEEN 50 AND 260),
    weight_kg       REAL CHECK (weight_kg IS NULL OR weight_kg BETWEEN 20 AND 400),
    activity_level  TEXT CHECK (activity_level IN
                    ('sedentary', 'light', 'moderate', 'active', 'very_active')),
    goal            TEXT CHECK (goal IN ('strength', 'muscle', 'fat_loss', 'fitness', 'habits'))
);
CREATE UNIQUE INDEX profiles_user_idx ON profiles (user_id);

-- Preferencje: app settings and onboarding answers. One row per user.
CREATE TABLE preferences ({_SYNC},
    language                 TEXT NOT NULL DEFAULT 'pl' CHECK (language IN ('pl', 'en')),
    color_scheme             TEXT NOT NULL DEFAULT 'dark'
                             CHECK (color_scheme IN ('dark', 'light', 'system')),
    style_variant            TEXT NOT NULL DEFAULT 'mono'
                             CHECK (style_variant IN ('mono', 'vivid')),
    unit_system              TEXT NOT NULL DEFAULT 'metric'
                             CHECK (unit_system IN ('metric', 'imperial')),
    time_zone                TEXT NOT NULL,
    enabled_modules          TEXT NOT NULL,
    onboarding_answers       TEXT,
    onboarding_completed_at  TEXT
);
CREATE UNIQUE INDEX preferences_user_idx ON preferences (user_id);

-- CeleDnia: a new row starts applying from effective_from.
CREATE TABLE daily_goals ({_SYNC},
    effective_from            TEXT NOT NULL,
    kcal                      INTEGER NOT NULL CHECK (kcal > 0),
    protein_g                 INTEGER NOT NULL CHECK (protein_g >= 0),
    fat_g                     INTEGER NOT NULL CHECK (fat_g >= 0),
    carbs_g                   INTEGER NOT NULL CHECK (carbs_g >= 0),
    fiber_g                   INTEGER CHECK (fiber_g IS NULL OR fiber_g >= 0),
    water_ml                  INTEGER NOT NULL CHECK (water_ml >= 0),
    training_day_kcal_delta   INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX daily_goals_user_from_idx ON daily_goals (user_id, effective_from);

CREATE TABLE weight_entries ({_SYNC},
    date       TEXT NOT NULL,
    weight_kg  REAL NOT NULL CHECK (weight_kg BETWEEN 20 AND 400)
);
CREATE INDEX weight_entries_user_date_idx ON weight_entries (user_id, date);
"""
