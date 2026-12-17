"""Calorie target rules ("Zdrowe granice" in the concept document).

- Mifflin-St Jeor BMR times an activity multiplier
- weight change at most 0.5 kg per week
- a hard minimum that can never be undercut
- under 18: no weight-loss targets (maintenance only)
"""

from __future__ import annotations

from dataclasses import dataclass

from dzien.shared.body import ActivityLevel, Goal, Sex

ACTIVITY_MULTIPLIERS: dict[ActivityLevel, float] = {
    ActivityLevel.SEDENTARY: 1.2,
    ActivityLevel.LIGHT: 1.375,
    ActivityLevel.MODERATE: 1.55,
    ActivityLevel.ACTIVE: 1.725,
    ActivityLevel.VERY_ACTIVE: 1.9,
}

KCAL_PER_KG = 7700
"""Approximate energy in 1 kg of body weight."""
MAX_WEEKLY_CHANGE_KG = 0.5
MAX_DAILY_ENERGY_DELTA = round(MAX_WEEKLY_CHANGE_KG * KCAL_PER_KG / 7)
"""About 550 kcal a day: the deficit or surplus that equals 0.5 kg per week."""
MIN_DAILY_KCAL: dict[Sex, int] = {Sex.FEMALE: 1200, Sex.MALE: 1500}
ADULT_AGE = 18
MUSCLE_GAIN_SURPLUS = 250
"""Gentle surplus for muscle gain (well under the 0.5 kg per week cap)."""
FAT_LOSS_DEFICIT_SHARE = 0.2
"""Deficit for fat loss as a share of TDEE, capped by MAX_DAILY_ENERGY_DELTA."""


@dataclass(frozen=True, slots=True)
class BodyData:
    sex: Sex
    age_years: int
    height_cm: float
    weight_kg: float


def basal_metabolic_rate(body: BodyData) -> float:
    base = 10 * body.weight_kg + 6.25 * body.height_cm - 5 * body.age_years
    return base + 5 if body.sex is Sex.MALE else base - 161


def total_daily_energy_expenditure(body: BodyData, activity: ActivityLevel) -> float:
    return basal_metabolic_rate(body) * ACTIVITY_MULTIPLIERS[activity]


def daily_calorie_target(body: BodyData, activity: ActivityLevel, goal: Goal) -> int:
    """Daily calorie target for a goal, always within the healthy limits above."""
    tdee = total_daily_energy_expenditure(body, activity)
    target = tdee
    if goal is Goal.FAT_LOSS and body.age_years >= ADULT_AGE:
        target = tdee - min(tdee * FAT_LOSS_DEFICIT_SHARE, MAX_DAILY_ENERGY_DELTA)
    elif goal is Goal.MUSCLE:
        target = tdee + min(MUSCLE_GAIN_SURPLUS, MAX_DAILY_ENERGY_DELTA)
    return _round_to_10(max(target, MIN_DAILY_KCAL[body.sex]))


def _round_to_10(value: float) -> int:
    return int(round(value / 10) * 10)
