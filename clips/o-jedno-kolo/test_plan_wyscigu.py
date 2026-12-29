# ABOUTME: Tests of the plan of "O jedno kolo": length, order and the turn of the story.
# ABOUTME: Run with pytest, without Blender.
import itertools

import plan_wyscigu as plan


def test_film_has_three_minutes():
    assert sum(plan.SHOTS.values()) * plan.BAR == 3 * 60 * 24


def test_shots_follow_each_other():
    spans = list(plan.spans().values())
    assert spans[0][0] == 1 and spans[-1][1] == 4320
    assert all(a[1] + 1 == b[0] for a, b in itertools.pairwise(spans))


def test_he_drives_back_in_the_middle_of_the_film():
    assert plan.spans()["wstecz"][0] == 2161
