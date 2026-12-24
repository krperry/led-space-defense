"""The rules of the defense, without sound or picture."""
import pytest

from game import (BANDS, COMBO_EVERY, COOL, DRONE, LEVELS, LOST_POD, METEOR,
                  OVER, PAUSE, PLAY, POD, PULSE, REACH, READY, SAFE_POD,
                  SECTORS, SHIELD, SHIELD_COOL, WAVE_DONE, WHOLE, WORTH, Game,
                  Rules, Thing, beats)


def begin(level="standard", seed=1, **more):
    game = Game(Rules(level, **more), seed)
    game.go_on()
    game.take_events()
    game.next = 10 ** 9                  # only what the test puts there
    return game


def put(game, kind, sector, height, ticks=50, slot=None):
    slot = len(game.things) if slot is None else slot
    thing = Thing(kind, sector, ticks, slot,
                  age=round((BANDS - height) * ticks))
    game.things.append(thing)
    return thing


def run(game, ticks):
    for _ in range(ticks):
        game.ticks += 1
        game.tick()


def kinds(game):
    return [event[0] for event in game.take_events()]


# ---- the approach --------------------------------------------------------
def test_nothing_happens_before_the_wave():
    game = Game()
    game.update(10)
    game.move(1)
    game.fire()
    game.raise_shield()
    assert game.state == READY and not game.things and not game.take_events()
    assert game.sector == 2 and game.energy == game.most_energy


def test_the_first_thing_comes_after_a_pause():
    game = Game()
    game.go_on()
    game.update((PAUSE - 1) / 100)
    assert not game.things
    game.update(0.01)
    assert len(game.things) == 1


def test_a_thing_passes_all_bands_and_pings_quicker():
    game = begin()
    put(game, METEOR, 1, BANDS)
    bands, times = [], []
    while game.things:
        run(game, 1)
        for event in game.take_events():
            if event[0] == "ping":
                bands.append(event[4])
                times.append(game.ticks)
    assert bands == sorted(bands, reverse=True)
    assert [bands.count(b) for b in (8, 5, 3, 0)] == [1, 2, 3, 3]
    gaps = [b - a for a, b in zip(times, times[1:])]
    assert max(gaps[-6:]) < min(gaps[:2])
    assert [beats(b) for b in range(BANDS)] == sorted(
        map(beats, range(BANDS)), reverse=True)


def test_the_warning_comes_once_and_never_for_a_pod():
    for kind, count in ((METEOR, 1), (DRONE, 1), (POD, 0)):
        game = begin()
        put(game, kind, 0, 2)
        run(game, 200)
        assert kinds(game).count("warning") == count


def test_drones_never_drift_once_in_reach():
    drifts = 0
    for seed in range(40):
        game = begin("hard", seed)
        drone = put(game, DRONE, seed % SECTORS, BANDS)
        before = drone.sector
        while drone.height > 0.1:
            run(game, 1)
            if drone.sector != before:
                assert abs(drone.sector - before) == 1
                assert 0 <= drone.sector < SECTORS
                assert drone.height >= REACH
                drifts += 1
                before = drone.sector
    assert drifts > 40
    game = begin("hard")
    meteor = put(game, METEOR, 2, BANDS)
    run(game, 400)
    assert meteor.sector == 2


# ---- the pulse -----------------------------------------------------------
@pytest.mark.parametrize("height, stopped", [
    (0.1, True), (2, True), (REACH, True), (REACH + 0.02, True),
    (REACH + 0.6, False), (6, False)])
def test_how_far_a_pulse_gets(height, stopped):
    game = begin()
    put(game, METEOR, 2, height)
    game.fire()
    run(game, PULSE)
    assert bool(game.stopped) == stopped
    assert game.combo == (1 if stopped else 0)


def test_a_pulse_waits_for_a_moment():
    game = begin()
    put(game, METEOR, 2, REACH + 0.4)            # 20 ticks too far
    game.fire()
    run(game, 21)
    assert game.stopped == 1
    game = begin()
    put(game, METEOR, 2, REACH + PULSE / 50 + 0.04)
    game.fire()
    run(game, PULSE + 5)
    assert game.stopped == 0 and "nothing hit" in kinds(game)


def test_a_pulse_stays_in_its_sector():
    game = begin()
    put(game, METEOR, 3, REACH + 0.2)
    game.fire()
    game.move(1)
    run(game, PULSE)
    assert game.stopped == 0


def test_a_pulse_stops_only_the_lowest():
    game = begin()
    high, low = put(game, METEOR, 2, 3), put(game, DRONE, 2, 1)
    game.fire()
    run(game, PULSE)
    assert game.things == [high] and low not in game.things
    assert game.score == WORTH[DRONE]


def test_cooling():
    game = begin()
    game.fire()
    game.fire()
    assert kinds(game) == ["pulse", "not ready"]
    run(game, COOL - 1)
    game.fire()
    assert "pulse" not in kinds(game)
    run(game, 1)
    game.fire()
    assert kinds(game) == ["pulse"]


def test_energy_runs_out_and_comes_back():
    game = begin()
    for _ in range(game.most_energy):
        game.energy, game.cool = game.energy, 0
        game.fire()
    assert game.energy == 0
    game.cool = 0
    game.take_events()
    game.fire()
    assert kinds(game) == ["no energy"]
    run(game, game.level.charge)
    assert game.energy == 1 and "energy back" in kinds(game)
    run(game, game.level.charge * 50)
    assert game.energy == game.most_energy


def test_a_hit_pod_costs_points():
    game = begin()
    game.score, game.combo = 100, 3
    put(game, POD, 2, 2)
    game.fire()
    assert game.score == 100 - LOST_POD and game.combo == 0
    assert game.pods_lost == 1 and game.integrity == game.level.integrity
    game = begin()
    put(game, POD, 2, 2)
    game.fire()
    assert game.score == 0


# ---- arriving ------------------------------------------------------------
@pytest.mark.parametrize("kind", [METEOR, DRONE])
def test_a_hit_on_the_station(kind):
    game = begin()
    game.combo = 4
    put(game, kind, 0, 0.1)
    run(game, 10)
    assert game.integrity == game.level.integrity - 1 and game.combo == 0
    assert "impact" in kinds(game)


def test_a_pod_gets_home():
    game = begin()
    put(game, POD, 0, 0.1)
    run(game, 10)
    assert game.pods_safe == 1 and game.score == SAFE_POD
    assert game.integrity == game.level.integrity


def test_the_pulse_acts_before_an_arrival():
    game = begin()
    thing = put(game, METEOR, 2, 1)
    thing.age = BANDS * 50 - 1           # it would arrive in the next tick
    game.fire()
    run(game, 1)
    assert game.stopped == 1 and game.integrity == game.level.integrity


def test_two_at_the_same_moment():
    game = begin()
    for sector in (4, 1):
        put(game, METEOR, sector, 0.02)
    game.take_events()
    run(game, 1)
    hits = [e for e in game.take_events() if e[0] == "impact"]
    assert [e[1] for e in hits] == [1, 4]        # from left to right
    assert game.integrity == game.level.integrity - 2


def test_the_last_hit_ends_it_at_once():
    game = begin()
    game.integrity = 1
    for sector in (0, 1, 2):
        put(game, METEOR, sector, 0.02)
    run(game, 1)
    assert game.state == OVER and not game.won and game.integrity == 0
    assert kinds(game).count("impact") == 1


# ---- the shield ----------------------------------------------------------
def test_the_shield_covers_all_and_lets_pods_in():
    game = begin()
    for sector, kind in enumerate((METEOR, DRONE, POD, METEOR, METEOR)):
        put(game, kind, sector, 0.5 + sector / 10)
    game.raise_shield()
    run(game, 60)
    assert game.integrity == game.level.integrity and game.pods_safe == 1
    assert kinds(game).count("absorbed") == 4 and game.score == SAFE_POD


def test_the_shield_ends_and_must_cool():
    game = begin("easy")
    game.raise_shield()
    game.raise_shield()
    assert kinds(game) == ["shield on", "not ready"]
    run(game, SHIELD - 1)
    assert game.shield
    run(game, 1)
    assert not game.shield and "shield off" in kinds(game)
    game.raise_shield()
    assert kinds(game) == ["not ready"]
    run(game, SHIELD_COOL)
    game.raise_shield()
    assert kinds(game) == ["shield on"] and game.shields == 1


def test_no_shield_left():
    game = begin()
    game.shields = 0
    game.raise_shield()
    assert kinds(game) == ["no shield"] and not game.shield


# ---- moving and looking --------------------------------------------------
def test_the_edges():
    game = begin()
    for _ in range(4):
        game.move(1)
    assert game.sector == SECTORS - 1
    assert kinds(game) == ["moved", "moved", "edge", "edge"]
    for _ in range(9):
        game.move(-1)
    assert game.sector == 0


def test_lined_up_is_told_for_hazards_only():
    game = begin()
    put(game, METEOR, 3, 3)
    game.move(1)
    assert kinds(game) == ["moved", "lined up"]
    game = begin()
    put(game, POD, 3, 1)
    put(game, METEOR, 3, 3)
    game.move(1)
    assert kinds(game) == ["moved"]      # the pod would be hit
    game = begin()
    put(game, METEOR, 2, REACH + 0.1)
    run(game, 6)
    assert kinds(game).count("lined up") == 1


# ---- waves ---------------------------------------------------------------
def test_a_wave_ends_when_all_have_come():
    game = begin()
    game.integrity, game.shields, game.energy = 3, 0, 1
    game.coming = []
    put(game, POD, 0, 0.02)
    run(game, 2)
    assert game.state == READY and game.wave == 2
    assert game.integrity == 4 and game.shields == 1
    assert game.energy == game.most_energy
    assert game.score == SAFE_POD + WAVE_DONE
    before = game.ticks
    game.update(20)                      # a rest without any danger
    assert game.ticks > before and not game.things


def test_the_last_wave_wins():
    game = begin()
    game.wave, game.coming = 8, []
    run(game, 1)
    assert game.state == OVER and game.won
    assert game.score == WAVE_DONE + WHOLE * game.integrity


def test_waves_get_harder():
    game = Game(Rules(waves=0), 1)
    sizes, speeds, live = [], [], []
    for game.wave in range(1, 30):
        coming = game.plan()
        sizes.append(len(coming))
        speeds.append(game.band_ticks)
        live.append(game.live)
        assert POD in coming
    assert sizes == sorted(sizes) and live == sorted(live)
    assert speeds == sorted(speeds, reverse=True)
    assert speeds[-1] == game.level.fastest and live[-1] == game.level.live
    game.wave = 1
    assert DRONE not in game.plan()


def defend(rules, seed, slow=20):
    """Somebody who takes the nearest hazard, with time to react."""
    game = Game(rules, seed)
    arrivals, ready, most = [], 0, 0
    while game.state != OVER and game.wave < 14:
        if game.state == READY:
            game.go_on()
        game.update(0.01)
        most = max(most, len(game.things))
        arrivals += [game.ticks for e in game.take_events()
                     if e[0] in ("impact", "pod safe")]
        hazards = [t for t in game.things if t.hazard
                   and t.height < REACH - 0.3]
        if game.ticks < ready or not hazards or game.pulse:
            continue
        target = min(hazards, key=lambda t: t.left)
        if game.sector != target.sector:
            game.move(1 if target.sector > game.sector else -1)
            ready = game.ticks + slow
        elif game.lined_up and not game.cool:
            game.fire()
            ready = game.ticks + slow
    return game, arrivals, most


@pytest.mark.parametrize("level", LEVELS)
def test_a_good_player_can_win(level):
    wins = 0
    for seed in range(8):
        game, _, most = defend(Rules(level), seed)
        wins += game.won
        assert most <= LEVELS[level].live
        assert game.pods_lost == 0
    assert wins >= 7


@pytest.mark.parametrize("level", LEVELS)
def test_things_never_arrive_together(level):
    for seed in range(5):
        game = Game(Rules(level, 0), seed)
        game.integrity = 10 ** 6
        arrivals = []
        while game.wave < 9:
            if game.state == READY:
                game.go_on()
                arrivals.append(None)
            game.update(0.01)
            arrivals += [game.ticks for e in game.take_events()
                         if e[0] in ("impact", "pod safe")]
        for a, b in zip(arrivals, arrivals[1:]):
            if a and b:
                assert b - a >= LEVELS[level].gap - 1


def test_combos():
    game = begin()
    for _ in range(COMBO_EVERY):
        put(game, METEOR, 2, 1)
        game.cool, game.energy = 0, 5
        game.fire()
    assert game.score == 5 * WORTH[METEOR] + 10 and game.best_combo == 5


# ---- practice and time ---------------------------------------------------
def test_practice_never_hurts():
    game = Game(Rules("easy", 1, (METEOR,) * 12, 1, 3), 1)
    game.go_on()
    assert game.most_energy == 3
    while game.state == PLAY:
        game.update(0.01)
        assert len(game.things) <= 1
    assert game.hits == 12 and game.integrity == game.level.integrity
    assert not game.won


@pytest.mark.parametrize("frame", [0.004, 0.0167, 0.25])
def test_the_frame_rate_does_not_matter(frame):
    one, two = Game(Rules(waves=0), 5), Game(Rules(waves=0), 5)
    for game in (one, two):
        game.integrity = 1000
        game.go_on()
    for _ in range(round(25 / frame)):
        one.update(frame)
    while two.ticks < one.ticks:
        two.update(0.01)
    assert one.take_events() == two.take_events()
