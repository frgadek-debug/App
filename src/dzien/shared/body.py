"""Body and goal enums shared by the profile and nutrition modules."""

from __future__ import annotations

from enum import StrEnum


class Goal(StrEnum):
    STRENGTH = "strength"
    MUSCLE = "muscle"
    FAT_LOSS = "fat_loss"
    FITNESS = "fitness"
    HABITS = "habits"


class Sex(StrEnum):
    FEMALE = "female"
    MALE = "male"


class ActivityLevel(StrEnum):
    SEDENTARY = "sedentary"
    LIGHT = "light"
    MODERATE = "moderate"
    ACTIVE = "active"
    VERY_ACTIVE = "very_active"
