"""The original Space Alert, checked against its manual and a video."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import handheld
import main
import shell
from classic import (LANES, LATE, LIVE, MIDDLE, OVER, READY, REARM, ROWS,
                     STAND, THEY, WAYS, YOU, Original, Rules)
from gamemenu import TYPE
from original import SPEED


def alone(way=WAYS[1], seed=1):
    """A game in play with one attacker that has just come."""
    game = Original(seed=seed)
    game.begin()
    game.coming = [9.0]
    game.others = [{"way": way, "row": 0, "slot": 0, "wait": STAND}]
    game.take_events()
    return game


def test_the_start():
    game = Original()
    game.update(5)
    assert game.state == READY and game.sent == 0
    game.fire()
    assert game.missile is None
    game.begin()
    game.update(0.6)
    assert game.state == LIVE and game.sent == 1


@pytest.mark.parametrize("row", range(ROWS))
def test_points_for_each_row(row):
    game = alone()
    game.others[0].update(row=row, wait=9)
    game.fire()
    game.update(ROWS * YOU)
    assert game.score == 6 - row and game.stopped == 1


def test_a_missile_follows_the_guidance():
    game = alone(WAYS[2])
    game.others[0]["wait"] = 9
    game.fire()
    game.update(2 * YOU)
    game.guide(1)
    assert game.missile == (2, ROWS - 3)
    game.update(5 * YOU)
    assert game.score == 6


def test_nobody_can_jump_over_a_missile():
    for shift in range(0, 100, 7):
        game = alone()
        game.update(shift / 100)
        game.fire()
        game.update(2)
        assert game.stopped == 1


def test_a_hit_in_the_middle_ends_the_game():
    game = alone()
    game.update(STAND + 6 * THEY - 0.02)
    assert game.state == LIVE
    game.update(0.05)
    assert game.state == OVER and not game.saved


@pytest.mark.parametrize("way", (WAYS[0], WAYS[2]))
def test_on_the_sides_they_fly_by(way):
    game = alone(way)
    game.update(2)
    assert game.state == LIVE and not game.others


def test_a_miss_costs_time():
    waits = []
    for way in (WAYS[1], WAYS[0]):
        game = alone(way)
        game.others[0]["wait"] = 9
        game.fire()
        while game.missile:
            game.update(0.01)
        waits.append(game.arming)
        game.fire()
        assert game.missile is None and ("not armed",) in game.events
    assert waits == pytest.approx([REARM, LATE], abs=0.011)


def test_all_20_come_and_the_all_clear_sounds():
    game = Original(seed=4)
    game.begin()
    while game.state != OVER:
        game.update(0.01)
        for one in game.others[:]:
            if one["row"] == 5:
                game.others.remove(one)
    assert game.saved and game.sent == 20


def test_the_ways_are_fair():
    for way in WAYS:
        assert len(way) == ROWS and set(way) <= set(range(LANES))
        assert all(abs(a - b) <= 1 for a, b in zip(way, way[1:]))
    assert sum(way[-1] == MIDDLE for way in WAYS) == 7


def test_the_same_presses_give_the_same_game():
    ends = []
    for step in (0.01, 0.1):
        game, dice = Original(seed=5), random.Random(5)
        game.begin()
        for _ in range(100):
            game.guide(dice.choice((-1, 1)))
            game.fire()
            for _ in range(round(0.3 / step)):
                game.update(step)
        ends.append((game.score, game.sent, game.state))
    assert ends[0] == ends[1]


# ---- the app ---------------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_original(seed=2)
    return app


def test_play_starts_the_original_unless_extended_is_chosen(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.key(pygame.K_RETURN)
    assert app.original and app.game.rules == Rules()
    app.leave_game()
    app.chosen[TYPE] = main.EXTENDED
    app.actions()["Play"]()
    assert app.original is None and app.HINT == main.App.HINT


def test_the_options(app):
    app.chosen.update({handheld.COUNT: "10", handheld.PAIRS: "off",
                       handheld.SHIFTS: "off", SPEED: "super fast"})
    app.start_original()
    assert app.game.rules == Rules(10, False, False)
    assert not app.original.counts
    app.game.dice.random = lambda: 0.0
    app.key(pygame.K_SPACE)
    while app.game.state != OVER:
        run_for(app, 0.1)
        app.draw()
        assert len(app.game.others) <= 1
        for one in app.game.others[:]:
            assert len(set(one["way"])) == 1
            if one["row"] == 4:
                app.game.others.remove(one)
    assert app.game.sent == 10


def test_asking_changes_nothing(app):
    app.key(pygame.K_SPACE)
    run_for(app, 1)
    before = app.board_view()
    for key in "sldg":
        app.key(ord(key))
        assert app.spoken[-1].endswith(".")
    assert app.board_view() == before
    app.key(pygame.K_F1)
    assert "Space to fire" in app.tip


def test_without_the_added_sounds_only_those_of_the_handheld_are_left(app):
    app.chosen[shell.INDICATORS] = "off"
    made, really = set(), app.sound
    app.sound = lambda name, *a, **k: made.add(name) or really(name, *a, **k)
    for seed in range(4):
        app.start_original(seed)
        said, dice = len(app.spoken), random.Random(seed)
        app.key(pygame.K_SPACE)
        while app.game.state != OVER:
            app.key(dice.choice((pygame.K_LEFT, pygame.K_RIGHT,
                                 pygame.K_SPACE, pygame.K_SPACE)))
            run_for(app, 0.2, 0.05)
        assert len(app.spoken) == said
    assert {"launch", "explosion"} <= made
    assert made <= {"launch", "explosion", "all_clear", "taps"}


def test_a_blind_player_can_defend_the_ship(tmp_path):
    """Hear the lane, go there, and fire on the growl. 0.2 s to react."""
    scores, saved = [], 0
    for seed in range(8):
        app = make_app(tmp_path)
        app.welcoming = False
        app.draw = lambda: pytest.fail("no looking")
        app.start_original(seed=seed)
        app.key(pygame.K_SPACE)
        now, lane, todo = 0.0, MIDDLE, []
        while app.game.state != OVER:
            app.played.clear()
            app.update(0.01)
            now += 0.01
            todo += [(now + 0.2, sound[2]) for sound in heard(
                app, "attacker")]
            while (todo and todo[0][0] <= now
                   and app.game.state != OVER):
                _, there = todo.pop(0)
                while lane != there:
                    way = 1 if there > lane else -1
                    app.key(pygame.K_RIGHT if way > 0 else pygame.K_LEFT)
                    lane += way
                app.key(pygame.K_SPACE)
        scores.append(app.game.score)
        saved += app.game.saved
    assert saved >= 3 and max(scores) >= 50


def test_the_end_and_the_high_score(app):
    app.key(pygame.K_SPACE)
    g = app.game
    g.sent, g.coming, g.others, g.score = 20, [], [], 77
    run_for(app, 4)
    assert ("All clear! 77 points" in app.spoken[-1]
            and "Space commander! A new high score!" in app.spoken[-1])
    app.draw()
    app.key(pygame.K_RETURN)
    assert app.page == "Main menu" and app.records == {"original": 77}


def test_the_menu_stops_the_original(app):
    app.key(pygame.K_SPACE)
    run_for(app, 1)
    app.key(pygame.K_ESCAPE)
    before = app.game.sent, app.game.ticks
    run_for(app, 2)
    assert (app.page == "Game menu"
            and (app.game.sent, app.game.ticks) == before)
    app.actions()[main.App.AGAIN[0]]()
    assert app.original and app.game.state == READY


def test_every_lesson_plays(app):
    app.leave_game()
    app.open_page(shell.LEARN)
    for item in app.learn_items():
        app.play_item(item)
