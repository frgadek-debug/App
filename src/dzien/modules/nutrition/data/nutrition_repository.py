"""Daily nutrition summary: the active goal and what was eaten."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from dzien.shared.dates import to_key
from dzien.shared.db import Database


@dataclass(frozen=True, slots=True)
class DailyGoal:
    kcal: int
    protein_g: int
    fat_g: int
    carbs_g: int


@dataclass(frozen=True, slots=True)
class DayTotals:
    kcal: float = 0
    protein_g: float = 0
    fat_g: float = 0
    carbs_g: float = 0


@dataclass(frozen=True, slots=True)
class NutritionDay:
    goal: DailyGoal | None
    totals: DayTotals


def nutrition_day(db: Database, user_id: str, day: date) -> NutritionDay:
    key = to_key(day)
    goal_row = db.query_one(
        """SELECT kcal, protein_g, fat_g, carbs_g FROM daily_goals
           WHERE user_id = ? AND effective_from <= ? AND deleted_at IS NULL
           ORDER BY effective_from DESC, created_at DESC LIMIT 1""",
        (user_id, key),
    )
    totals_row = db.query_one(
        """SELECT COALESCE(SUM(kcal), 0) AS kcal, COALESCE(SUM(protein_g), 0) AS protein_g,
                  COALESCE(SUM(fat_g), 0) AS fat_g, COALESCE(SUM(carbs_g), 0) AS carbs_g
           FROM meal_entries WHERE user_id = ? AND date = ? AND deleted_at IS NULL""",
        (user_id, key),
    )
    goal = (
        DailyGoal(
            kcal=int(goal_row["kcal"]),
            protein_g=int(goal_row["protein_g"]),
            fat_g=int(goal_row["fat_g"]),
            carbs_g=int(goal_row["carbs_g"]),
        )
        if goal_row is not None
        else None
    )
    totals = (
        DayTotals(
            kcal=float(totals_row["kcal"]),
            protein_g=float(totals_row["protein_g"]),
            fat_g=float(totals_row["fat_g"]),
            carbs_g=float(totals_row["carbs_g"]),
        )
        if totals_row is not None
        else DayTotals()
    )
    return NutritionDay(goal=goal, totals=totals)
