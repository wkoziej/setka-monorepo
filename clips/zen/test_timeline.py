"""Story invariants. They must hold at any tempo."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
sys.modules.pop("timeline", None)  # the snail clip has a module with the same name
from timeline import (  # noqa: E402
    BARS,
    BREATH_BARS,
    BURST,
    CAMERA,
    CHORUS,
    CHORUSES,
    CUTS,
    DUCK_LANDS,
    HOLD,
    EVENTS,
    EXHALES,
    FINALE,
    LYRICS,
    THOUGHTS,
    VERSE,
    Timeline,
    breath_keys,
    song_text,
)


@pytest.mark.parametrize("bpm", [60, 70, 120])
def test_frames_follow_tempo(bpm):
    t = Timeline(bpm=bpm, fps=24)
    assert t.frame(0) == 1
    assert t.frame(1) == 1 + round(4 * 60 / bpm * 24)
    assert t.end == t.frame(BARS) - 1


def test_lyrics_fill_the_verse_and_the_chorus_without_gaps():
    assert LYRICS[0][0] == VERSE and LYRICS[-1][1] == CHORUSES[-1] + 8
    assert all(a[1] == b[0] for a, b in zip(LYRICS, LYRICS[1:]))
    assert CHORUS in [start for start, _, _ in LYRICS]


def test_scream_is_already_in_the_dream():
    sung = {text: start for start, _, text in LYRICS}
    assert EVENTS["asleep"] < EVENTS["under_water"] <= EVENTS["scream"][0]
    assert sung["głośno krzyczę: nie!"] <= EVENTS["scream"][0]
    assert EVENTS["scream"][1] <= sung["ale już we śnie"] + 0.5


def test_whale_belongs_to_the_dream():
    assert EVENTS["scream"][0] < EVENTS["whale"][0] < EVENTS["whale"][1] <= CHORUS


def test_chorus_events_are_a_chain_of_causes():
    order = ["mind_out", "mind_back", "asks", "drop", "drop_falls", "splash"]
    order += ["fish_up", "question", "eye_opens", "question_pops", "eye_closes"]
    bars = [EVENTS[name] for name in order]
    assert bars == sorted(bars) and len(set(bars)) == len(bars)
    assert CHORUS < bars[0] and bars[-1] < CHORUS + 8


def test_chorus_holds_whole_breaths():
    assert (8 / BREATH_BARS).is_integer()
    keys = breath_keys(CHORUS, CHORUS + 8, 0.0, 1.0)
    assert keys[0] == (CHORUS, 0.0) and keys[-1] == (CHORUS + 8, 0.0)
    assert [v for _, v in keys] == [0.0, 1.0] * 4 + [0.0]


def test_camera_covers_the_clip_and_cuts_back_to_the_room():
    bars = [k[0] for k in CAMERA]
    assert bars[0] == 0 and bars == sorted(bars) and bars[-1] <= BARS
    assert max(w for _, w, _, _ in CAMERA) > 2 * CAMERA[0][1]


def test_each_exhale_ends_when_the_body_is_empty():
    empty = {b for b, v in breath_keys(0, BARS, 0.0, 1.0) if v == 1.0}
    assert all(start + BREATH_BARS / 2 in empty for start, _ in EXHALES)
    for c in CHORUSES:
        assert {c, c + 2, c + 4, c + 6} <= {b for b, _ in EXHALES}


def test_nobody_breathes_visibly_in_the_dream():
    assert not [b for b, _ in EXHALES if EVENTS["first_nod"] - 1 < b < CHORUS]


def test_the_big_no_grows_during_the_scream_and_leaves_before_its_end():
    start, end = EVENTS["scream"]
    assert EVENTS["scream_windup"] < start < EVENTS["no_leaves"] < end
    assert end < EVENTS["last_no"] < EVENTS["no_pops"] < CHORUS


def test_every_verse_is_followed_by_a_chorus():
    assert CHORUSES == [10, 26, 42, 58]
    first = [text for start, _, text in LYRICS if start in CHORUSES]
    assert first == ["a oddech płynie"] * 4
    # After verse 3 we follow the falling duck, and verse 4 ends in the room: no cuts.
    assert CUTS == CHORUSES[:2]


def test_breath_stops_only_in_the_last_verse():
    start, end = HOLD
    assert CHORUSES[2] + 8 < start < end == CHORUSES[3]
    assert not [b for b, _ in EXHALES if start - 1 < b < end]


def test_camera_jumps_only_at_the_cuts():
    for a, b in zip(CAMERA, CAMERA[1:]):
        if b[0] - a[0] < 0.05:
            assert b[0] in CUTS


def test_mind_leaves_with_the_exhale_and_returns_with_the_inhale():
    middle = CHORUS + 3
    assert CHORUS + 2 <= EVENTS["mind_out"] < middle < EVENTS["mind_back"]
    assert EVENTS["mind_back"] <= CHORUS + 4


@pytest.mark.parametrize("bpm", [60, 70, 90, 120])
def test_camera_keys_do_not_share_a_frame(bpm):
    t = Timeline(bpm=bpm)
    frames = [t.frame(k[0]) for k in CAMERA]
    assert len(set(frames)) == len(frames)


def test_duck_comes_first_and_always_returns():
    visits = THOUGHTS["duck"]
    others = [start for name, start in THOUGHTS.items() if name != "duck"]
    assert len(visits) == 3 and visits[0][0] < visits[1][0] < min(others)
    assert all(a[1] < b[0] for a, b in zip(visits, visits[1:]))
    assert visits[-1][1] == BURST
    assert max(others) < 40  # "about nothing": then the head is empty


def test_they_look_at_each_other_before_the_room_gets_colours():
    order = ["sitter_wakes", "duck_wakes", "eyes_meet", "smile", "duck_colour", "room"]
    bars = [FINALE[name] for name in order]
    assert bars == sorted(bars) and len(set(bars)) == len(bars)
    assert HOLD[0] < bars[0] and bars[-1] < HOLD[1]
    assert FINALE["room"] - FINALE["eyes_meet"] >= 1.5


def test_hand_gives_up_before_the_last_drop_falls():
    start, lowers = FINALE["hand"]
    shift = CHORUSES[3] - CHORUS
    assert start == pytest.approx(EVENTS["asks"] + shift)
    assert start < lowers < EVENTS["drop_falls"] + shift


def test_last_chorus_has_a_still_camera():
    assert len({k[1:] for k in CAMERA if CHORUSES[3] + 1 <= k[0] <= 66}) == 1


def test_head_bursts_and_the_duck_lands_when_the_chorus_starts():
    assert 41 < BURST < DUCK_LANDS
    assert DUCK_LANDS == pytest.approx(CHORUSES[2], abs=0.15)
    # The camera sees the whole fall, then it is back at the usual distance.
    wide = max(w for b, w, _, _ in CAMERA if 40 < b <= BURST)
    near = next(w for b, w, _, _ in CAMERA if b > DUCK_LANDS)
    assert wide > 20 > near


def test_song_text_has_four_verses_each_with_the_refrain():
    blocks = song_text().strip().split("\n\n")
    assert [b.splitlines()[0] for b in blocks] == [
        x for i in range(1, 5) for x in (f"Zwrotka {i}", "Refren")
    ]
    sung = [line for b in blocks for line in b.splitlines()[1:]]
    assert sung == [line for _, _, line in LYRICS]
