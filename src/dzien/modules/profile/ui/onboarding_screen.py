"""Onboarding, step 1 of 8: the main goal. Every question can be skipped."""

from __future__ import annotations

from typing import cast

import flet as ft

from dzien.modules.profile.data import profile_repository as repo
from dzien.shared.body import Goal
from dzien.shared.data import use_mutation, use_query
from dzien.shared.hooks import use_value
from dzien.shared.i18n import Strings, use_strings
from dzien.shared.navigation import use_navigator
from dzien.shared.theme import BORDER_WIDTH, Radius, Space, TypeVariant, use_palette
from dzien.shared.ui import AppText, PrimaryButton, ProgressBar

TOTAL_STEPS = 8


def goal_label(s: Strings, goal: Goal) -> str:
    goals = s.onboarding.goals
    match goal:
        case Goal.STRENGTH:
            return goals.strength
        case Goal.MUSCLE:
            return goals.muscle
        case Goal.FAT_LOSS:
            return goals.fat_loss
        case Goal.FITNESS:
            return goals.fitness
        case Goal.HABITS:
            return goals.habits


@ft.component
def OnboardingScreen() -> ft.Control:
    s = use_strings()
    palette = use_palette()
    nav = use_navigator()
    mutate = use_mutation()
    saved_goal = use_query(repo.get_goal, []).data
    selected, set_selected = use_value(cast("Goal | None", None))
    current = selected or saved_goal

    def save() -> None:
        goal = current
        if goal is None:
            nav.back()
            return
        if mutate(lambda db, user_id: repo.save_goal(db, user_id, goal), s.onboarding.saved):
            nav.back()

    def option(goal: Goal) -> ft.Control:
        active = goal == current
        return ft.Semantics(
            button=True,
            selected=active,
            label=goal_label(s, goal),
            content=ft.Container(
                content=ft.Row(
                    [
                        AppText(
                            goal_label(s, goal),
                            TypeVariant.BODY_STRONG,
                            color=palette.on_accent if active else None,
                            expand=True,
                        ),
                        ft.Icon(ft.Icons.CHECK, color=palette.on_accent, size=20)
                        if active
                        else ft.Container(),
                    ]
                ),
                height=56,
                padding=ft.Padding.symmetric(horizontal=Space.LG),
                bgcolor=palette.accent if active else palette.card,
                border=ft.Border.all(BORDER_WIDTH, palette.accent if active else palette.border),
                border_radius=Radius.TILE,
                animate=ft.Animation(150, ft.AnimationCurve.EASE_OUT),
                on_click=lambda _: set_selected(goal),
            ),
        )

    header = ft.Column(
        [
            ProgressBar(1 / TOTAL_STEPS),
            ft.Row(
                [
                    AppText(
                        s.onboarding.step.format(current=1, total=TOTAL_STEPS),
                        TypeVariant.CAPTION,
                        secondary=True,
                        expand=True,
                    ),
                    ft.TextButton(
                        content=AppText(
                            s.onboarding.skip, TypeVariant.CAPTION_STRONG, secondary=True
                        ),
                        on_click=lambda _: nav.back(),
                    ),
                ]
            ),
        ],
        spacing=Space.XS,
    )
    return ft.Container(
        content=ft.SafeArea(
            content=ft.Column(
                [
                    header,
                    ft.ListView(
                        controls=[
                            AppText(s.onboarding.title, TypeVariant.DISPLAY),
                            AppText(s.onboarding.subtitle, secondary=True),
                            ft.Container(height=Space.XS),
                            *[option(goal) for goal in Goal],
                        ],
                        spacing=Space.SM,
                        expand=True,
                    ),
                    PrimaryButton(s.onboarding.continue_, save),
                ],
                spacing=Space.MD,
                expand=True,
            ),
            expand=True,
        ),
        padding=ft.Padding.only(left=Space.MD, right=Space.MD, top=Space.SM, bottom=Space.SM),
        bgcolor=palette.background,
        expand=True,
    )
