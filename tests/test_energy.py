import pytest

from dzien.modules.nutrition.domain.energy import (
    MAX_DAILY_ENERGY_DELTA,
    MIN_DAILY_KCAL,
    BodyData,
    basal_metabolic_rate,
    daily_calorie_target,
    total_daily_energy_expenditure,
)
from dzien.shared.body import ActivityLevel, Goal, Sex

ADULT_MAN = BodyData(sex=Sex.MALE, age_years=30, height_cm=180, weight_kg=80)


def test_mifflin_st_jeor():
    assert basal_metabolic_rate(ADULT_MAN) == pytest.approx(1780)
    woman = BodyData(sex=Sex.FEMALE, age_years=30, height_cm=165, weight_kg=60)
    assert basal_metabolic_rate(woman) == pytest.approx(1320.25)


def test_fat_loss_deficit_is_capped_at_half_a_kilo_per_week():
    tdee = total_daily_energy_expenditure(ADULT_MAN, ActivityLevel.VERY_ACTIVE)
    target = daily_calorie_target(ADULT_MAN, ActivityLevel.VERY_ACTIVE, Goal.FAT_LOSS)
    assert tdee - target <= MAX_DAILY_ENERGY_DELTA + 5


def test_never_below_hard_minimum():
    small = BodyData(sex=Sex.FEMALE, age_years=60, height_cm=150, weight_kg=40)
    target = daily_calorie_target(small, ActivityLevel.SEDENTARY, Goal.FAT_LOSS)
    assert target >= MIN_DAILY_KCAL[Sex.FEMALE]


def test_no_weight_loss_target_under_18():
    teen = BodyData(sex=Sex.MALE, age_years=16, height_cm=175, weight_kg=70)
    maintain = daily_calorie_target(teen, ActivityLevel.MODERATE, Goal.FITNESS)
    assert daily_calorie_target(teen, ActivityLevel.MODERATE, Goal.FAT_LOSS) == maintain


def test_targets_are_rounded_to_ten():
    for goal in Goal:
        assert daily_calorie_target(ADULT_MAN, ActivityLevel.LIGHT, goal) % 10 == 0
