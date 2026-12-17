"""Typed shape of all UI copy.

Every locale builds one `Strings` instance, so a missing translation is a type error.
Placeholders use `str.format` syntax: "{name}". A test checks that both locales use the
same placeholders.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class CommonStrings:
    app_name: str
    add: str
    cancel: str
    save: str
    close: str
    back: str
    retry: str
    soon: str
    optional: str
    today: str
    profile: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TabStrings:
    today: str
    calendar: str
    workouts: str
    nutrition: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DateStrings:
    weekdays_short: tuple[str, str, str, str, str, str, str]
    weekdays_long: tuple[str, str, str, str, str, str, str]
    months: tuple[str, ...]
    """Nominative month names (calendar header), January first."""
    months_genitive: tuple[str, ...]
    """Month names inside a date ("14 grudnia")."""
    day_long: str
    """Placeholders: {weekday}, {day}, {month}."""
    month_title: str
    """Placeholders: {month}, {year}."""


@dataclass(frozen=True, slots=True, kw_only=True)
class GreetingStrings:
    morning: str
    afternoon: str
    evening: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DayItemTypeStrings:
    workout: str
    meal: str
    prep: str
    habit: str
    task: str


@dataclass(frozen=True, slots=True, kw_only=True)
class TodayStrings:
    timeline_title: str
    timeline_empty: str
    anytime: str
    mark_done: str
    mark_planned: str
    open_calendar: str


@dataclass(frozen=True, slots=True, kw_only=True)
class NutritionCardStrings:
    title: str
    left: str
    over: str
    unit: str
    eaten_of_goal: str
    """Placeholders: {eaten}, {goal}."""
    no_goal: str
    set_goal: str
    protein: str
    fat: str
    carbs: str


@dataclass(frozen=True, slots=True, kw_only=True)
class WorkoutCardStrings:
    title: str
    none: str
    planned: str
    """Placeholder: {count}."""


@dataclass(frozen=True, slots=True, kw_only=True)
class HabitsSectionStrings:
    title: str
    empty: str
    done_count: str
    """Placeholders: {done}, {total}."""


@dataclass(frozen=True, slots=True, kw_only=True)
class CalendarStrings:
    title: str
    week: str
    month: str
    previous_month: str
    next_month: str
    previous_week: str
    next_week: str
    items_count: str
    """Placeholder: {count}."""
    day_empty: str
    day_title: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ComingSoonStrings:
    title: str
    empty_title: str
    empty_body: str


@dataclass(frozen=True, slots=True, kw_only=True)
class AddTaskStrings:
    title: str
    name: str
    name_placeholder: str
    time: str
    time_placeholder: str
    submit: str
    saved: str
    other_types_soon: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ProfileStrings:
    title: str
    appearance: str
    theme: str
    theme_dark: str
    theme_light: str
    theme_system: str
    style: str
    style_mono: str
    style_vivid: str
    style_hint: str
    language: str
    account: str
    sign_in: str
    sign_out: str
    signed_in_as: str
    """Placeholder: {email}."""
    local_mode: str
    personalization: str
    open_onboarding: str
    version: str
    """Placeholder: {version}."""


@dataclass(frozen=True, slots=True, kw_only=True)
class GoalStrings:
    strength: str
    muscle: str
    fat_loss: str
    fitness: str
    habits: str


@dataclass(frozen=True, slots=True, kw_only=True)
class OnboardingStrings:
    step: str
    """Placeholders: {current}, {total}."""
    title: str
    subtitle: str
    goals: GoalStrings
    continue_: str
    skip: str
    saved: str


@dataclass(frozen=True, slots=True, kw_only=True)
class AuthStrings:
    title: str
    sign_up_title: str
    subtitle: str
    email: str
    password: str
    submit_sign_in: str
    submit_sign_up: str
    to_sign_up: str
    to_sign_in: str
    continue_local: str
    not_configured: str
    check_email: str
    invalid_credentials: str
    failed: str
    signed_in: str
    signed_out: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ValidationStrings:
    required: str
    email: str
    password_min: str
    """Placeholder: {min}."""
    max_length: str
    """Placeholder: {max}."""
    time: str


@dataclass(frozen=True, slots=True, kw_only=True)
class ErrorStrings:
    generic: str
    load_failed: str
    save_failed: str
    database_title: str
    database_body: str


@dataclass(frozen=True, slots=True, kw_only=True)
class NotFoundStrings:
    title: str
    back: str


@dataclass(frozen=True, slots=True, kw_only=True)
class Strings:
    common: CommonStrings
    tabs: TabStrings
    date: DateStrings
    greeting: GreetingStrings
    day_item_types: DayItemTypeStrings
    today: TodayStrings
    nutrition_card: NutritionCardStrings
    workout_card: WorkoutCardStrings
    habits_section: HabitsSectionStrings
    calendar: CalendarStrings
    workouts: ComingSoonStrings
    nutrition: ComingSoonStrings
    add_task: AddTaskStrings
    profile: ProfileStrings
    onboarding: OnboardingStrings
    auth: AuthStrings
    validation: ValidationStrings
    errors: ErrorStrings
    not_found: NotFoundStrings
