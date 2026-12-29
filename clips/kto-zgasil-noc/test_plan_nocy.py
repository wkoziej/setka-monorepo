# ABOUTME: Unit tests of the plan: three minutes, the turn in the middle, the same shots as in the script.
# ABOUTME: Run with: uv run python -m pytest
import re
from pathlib import Path

import plan_nocy as plan


def test_film_has_three_minutes():
    assert sum(plan.SHOTS.values()) == 72
    assert plan.spans()["dyzur"][1] == 180 * 24


def test_the_turn_is_in_the_middle():
    assert plan.spans()["bezsennosc"][0] == 2161


def test_script_and_plan_agree():
    text = (Path(__file__).parent / "scenariusz.md").read_text()
    rows = re.findall(r"^\| \d+ \| (\w+) \| (\d+) \|", text, re.MULTILINE)
    assert {a: int(b) for a, b in rows} == plan.SHOTS
