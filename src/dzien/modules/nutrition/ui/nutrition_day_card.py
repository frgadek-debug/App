"""Kalorie card on the day view: calorie ring and macro bars, or a prompt to set a goal."""

from __future__ import annotations

from datetime import date

import flet as ft

from dzien.modules.nutrition.data.nutrition_repository import NutritionDay, nutrition_day
from dzien.shared.data import use_query
from dzien.shared.i18n import Strings, use_strings
from dzien.shared.navigation import Paths, use_navigator
from dzien.shared.theme import Font, Palette, Space, TypeVariant, use_palette
from dzien.shared.ui import AppText, Card, PrimaryButton, ProgressBar, ProgressRing, Skeleton


@ft.component
def NutritionDayCard(day: date) -> ft.Control:
    s = use_strings()
    palette = use_palette()
    nav = use_navigator()
    result = use_query(lambda db, user_id: nutrition_day(db, user_id, day), [day])

    if result.error is not None:
        return Card(AppText(s.errors.load_failed, secondary=True))
    if result.data is None:
        return Skeleton(160, radius=20)
    data = result.data
    if data.goal is None:
        return Card(
            ft.Column(
                [
                    AppText(s.nutrition_card.title, TypeVariant.BODY_STRONG),
                    AppText(s.nutrition_card.no_goal, secondary=True),
                    ft.Container(height=Space.XXS),
                    PrimaryButton(
                        s.nutrition_card.set_goal, lambda: nav.go(Paths.ONBOARDING), secondary=True
                    ),
                ],
                spacing=Space.XS,
            )
        )
    return Card(_goal_body(s, palette, data))


def _goal_body(s: Strings, palette: Palette, data: NutritionDay) -> ft.Control:
    assert data.goal is not None
    goal, totals = data.goal, data.totals
    left = round(goal.kcal - totals.kcal)
    ring_center = ft.Column(
        [
            ft.Text(
                str(abs(left)), font_family=Font.MONO_BOLD, size=28, color=palette.text_primary
            ),
            AppText(
                s.nutrition_card.left if left >= 0 else s.nutrition_card.over,
                TypeVariant.CAPTION,
                secondary=True,
            ),
        ],
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    def macro(label: str, eaten: float, target: int, color: str) -> ft.Control:
        return ft.Column(
            [
                ft.Row(
                    [
                        AppText(label, TypeVariant.CAPTION, expand=True),
                        AppText(
                            f"{round(eaten)} / {target} g", TypeVariant.CAPTION, secondary=True
                        ),
                    ]
                ),
                ProgressBar(eaten / target if target else 0.0, color=color),
            ],
            spacing=4,
        )

    return ft.Column(
        [
            AppText(s.nutrition_card.title, TypeVariant.BODY_STRONG),
            ft.Row(
                [
                    ProgressRing(totals.kcal / goal.kcal, ring_center, size=112),
                    ft.Column(
                        [
                            macro(
                                s.nutrition_card.protein,
                                totals.protein_g,
                                goal.protein_g,
                                palette.macro.protein,
                            ),
                            macro(
                                s.nutrition_card.carbs,
                                totals.carbs_g,
                                goal.carbs_g,
                                palette.macro.carbs,
                            ),
                            macro(
                                s.nutrition_card.fat, totals.fat_g, goal.fat_g, palette.macro.fat
                            ),
                        ],
                        spacing=Space.SM,
                        expand=True,
                    ),
                ],
                spacing=Space.LG,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            AppText(
                s.nutrition_card.eaten_of_goal.format(eaten=round(totals.kcal), goal=goal.kcal),
                TypeVariant.CAPTION,
                secondary=True,
            ),
        ],
        spacing=Space.SM,
    )
