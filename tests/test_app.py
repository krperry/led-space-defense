"""Keys, sounds and words of LED Space Defense."""
import numpy as np
import pygame
import pytest
from helpers import heard, make_app, run_for

import sounds
from game import (BANDS, DRONE, METEOR, OVER, PLAY, POD, READY, Rules, Thing)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def begin(app, level="standard", record="", **more):
    app.start(Rules(level, **more), "", record, 1)
    press(app, pygame.K_RETURN)
    app.game.next = 10 ** 9
    app.played.clear()


def put(app, kind, sector, height):
    thing = Thing(kind, sector, 50, len(app.game.things),
                  age=round((BANDS - height) * 50))
    app.game.things.append(thing)
    return thing


def test_pings_have_a_channel_for_each_thing(app):
    begin(app)
    put(app, METEOR, 0, 8.5)
    put(app, POD, 4, 5.5)
    run_for(app, 1.2)
    pings = heard(app, "ping")
    assert {(p[0], p[2], p[3]) for p in pings} == {
        ("thing0", METEOR, 0), ("thing1", POD, 4)}


def test_pings_change_in_reach(app):
    begin(app)
    put(app, METEOR, 1, 5)
    run_for(app, 1.6)
    near = [p[4] for p in heard(app, "ping")]
    assert near == sorted(near) and set(near) == {False, True}


def test_a_defense_by_keys(app):
    begin(app)
    put(app, METEOR, 3, 3)
    count = len(app.spoken)
    press(app, pygame.K_RIGHT)
    assert heard(app, "moved") == [("you", "moved", 3)]
    assert heard(app, "lined_up")
    press(app, pygame.K_SPACE)
    assert heard(app, "beam") and heard(app, "stopped") == [
        ("arcade", "stopped", METEOR, 3)]
    assert len(app.spoken) == count      # no speech in the way
    assert app.message == "Meteor stopped."


@pytest.mark.parametrize("key", [pygame.K_LSHIFT, pygame.K_RSHIFT,
                                 pygame.K_UP])
def test_the_shield_keys(app, key):
    begin(app)
    put(app, METEOR, 0, 0.1)
    press(app, key)
    assert app.game.shield and heard(app, "shield_on")
    run_for(app, 0.2)
    assert heard(app, "absorbed") and not heard(app, "impact")


def test_shift_does_nothing_outside_a_wave(app):
    app.start(Rules(), seed=1)
    count = len(app.spoken)
    press(app, pygame.K_LSHIFT)
    assert app.game.shields == 2 and len(app.spoken) == count
    press(app, pygame.K_RETURN, pygame.K_ESCAPE, pygame.K_LSHIFT)
    assert app.game.shields == 2 and app.page == "Game menu"
    press(app, pygame.K_ESCAPE, pygame.K_LSHIFT)     # counting in
    assert app.game.shields == 2


def test_questions(app):
    begin(app)
    put(app, METEOR, 0, 7.5)
    put(app, POD, 3, 2.5)
    before = app.board_view()
    for key, text in (
            (pygame.K_s, "0 points. Wave 1 of 8. 8 to come. 0 in a row."),
            (pygame.K_e, "Energy 8 of 8. 2 shields. Integrity 6 of 6."),
            (pygame.K_h, "Integrity 6 of 6."),
            (pygame.K_d, "Pod right, band 2. Meteor far left, band 7. You "
                         "are middle."),
            (pygame.K_l, "Pod right, band 2. Meteor far left, band 7. You "
                         "are middle.")):
        press(app, key)
        assert app.spoken[-1] == text
    assert app.board_view() == before


def test_a_wave_ends_with_words_and_a_rest(app):
    begin(app)
    app.game.coming = []
    run_for(app, 1.5)
    assert app.game.state == READY and not app.busy()
    assert app.spoken[-1] == (
        "Wave 1 is over. 50 points. Integrity 6 of 6. Press Enter for wave "
        "2.")
    run_for(app, 10)
    press(app, pygame.K_RETURN)
    assert app.game.state == PLAY


def test_losing_and_the_record(app):
    begin(app, record="mission standard")
    app.game.score, app.game.integrity = 70, 1
    put(app, DRONE, 2, 0.05)
    run_for(app, 3)
    assert app.game.state == OVER and heard(app, "lost")
    assert "The station is lost in wave 1." in app.spoken[-1]
    assert app.records["mission standard"] == 70
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_winning(app):
    begin(app)
    app.game.wave, app.game.coming = 8, []
    run_for(app, 3)
    assert heard(app, "won") and "saved!" in app.spoken[-1]


def test_every_game_and_practice_starts(app):
    surface = pygame.Surface((1200, 900))
    for name in ("Mission, eight waves", "Endless watch", "One at a time",
                 "Two together", "Pods and hazards", "Save your energy"):
        app.actions()[name]()
        app.draw_board(surface)
        press(app, pygame.K_RETURN)
        run_for(app, 5)
        press(app, pygame.K_LEFT, pygame.K_SPACE, pygame.K_LSHIFT)
        app.draw_board(surface)
        assert app.game.state == PLAY, name


def test_practice_ends_with_a_count(app):
    app.actions()["Pods and hazards"]()
    press(app, pygame.K_RETURN)
    while app.game.state == PLAY:
        app.update(0.01)
    run_for(app, 3)
    assert ("0 stopped, 5 got through. 5 pods safe, 0 hit by you."
            in app.spoken[-1])


def pitch(wave):
    power = np.abs(np.fft.rfft(np.asarray(wave), 1 << 16))
    return np.argmax(power[:4000]) * 44100 / (1 << 16)


def test_sectors_differ_without_stereo():
    for kind in (METEOR, DRONE, POD):
        for near in (False, True):
            made = [sounds.ping(kind, s, near) for s in range(5)]
            assert len({wave.tobytes() for wave in made}) == 5
    notes = [pitch(sounds.moved(sector)) for sector in range(5)]
    assert all(b > a * 1.4 for a, b in zip(notes, notes[1:]))
    for sector, note in enumerate(notes):
        assert pitch(sounds.ping(METEOR, sector, False)) == pytest.approx(
            note, rel=0.06)              # you can match them by ear


def test_mono_and_stereo_play_the_same_game(app):
    logs = []
    for speakers in ("stereo", "mono"):
        app.chosen["Speakers"] = speakers
        app.played.clear()
        app.start(Rules(), seed=4)
        press(app, pygame.K_RETURN)
        run_for(app, 15)
        logs.append(list(app.played))
    assert logs[0] == logs[1] and len(logs[0]) > 15
