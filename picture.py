"""Draws the approach field, the station and the interceptor."""
import pygame

import classic
from game import (BANDS, DRONE, METEOR, OVER, POD, REACH, READY,
                  SECTORS, Game)
from panel import BLACK, RED, WHITE, YELLOW, Panel

CYAN, AMBER, GREEN = (90, 220, 255), (255, 170, 60), (110, 240, 130)
LOOKS = {METEOR: ("dot", RED, 15), DRONE: ("diamond", AMBER, 17),
         POD: ("ring", GREEN, 17)}
LEFT, WIDE = 260, 170                    # the first sector, and the next
FLOOR, HIGH = 612, 45                    # the station, and one band


def place(sector: int, height: float) -> tuple[int, int]:
    return LEFT + sector * WIDE, round(FLOOR - height * HIGH)


class Field(Panel):
    CASE = (44, 40, 60)
    TRIM = (180, 180, 220)

    def draw(self, surface, game: Game) -> None:
        self.numbers(surface, game)
        left, right = LEFT - WIDE // 2, LEFT + WIDE * (SECTORS - 1) \
            + WIDE // 2
        for sector in range(SECTORS):
            for band in range(BANDS):
                self.light(surface, place(sector, band + 0.5), "off")
            x, _ = place(sector, 0)
            block = pygame.Rect(x - 70, FLOOR + 44, 140, 26)
            pygame.draw.rect(surface, self.lit(self.TRIM), block,
                             border_radius=6)
        for x in range(left, right, 24):         # how far a pulse gets
            y = place(0, REACH)[1]
            pygame.draw.line(surface, YELLOW, (x, y), (x + 10, y), 2)
        if game.shield:
            pygame.draw.rect(surface, self.lit(CYAN), (
                left, FLOOR - 4, right - left, 8), border_radius=4)
        x, y = place(game.sector, 0)
        if game.pulse:
            beam = place(game.pulse[0], REACH)
            pygame.draw.rect(surface, self.lit(WHITE), (
                beam[0] - 6, beam[1], 12, FLOOR - beam[1]))
        self.light(surface, (x, y + 22), "up", WHITE if game.cool == 0
                   else CYAN, 18)
        if game.lined_up:
            pygame.draw.circle(surface, GREEN, (x, y + 22), 32, 3)
        for thing in game.things:
            shape, color, size = LOOKS[thing.kind]
            self.light(surface, place(thing.sector, thing.height), shape,
                       color, size)
            if thing.near:
                self.text(surface, "!", (place(thing.sector, 0)[0] + 50,
                                         FLOOR - 24), 40, YELLOW)
        if game.state == READY:
            self.text(surface, f"WAVE {game.wave}", (600, 330), 48, YELLOW)
            self.text(surface, "PRESS ENTER", (600, 390), 30)
        elif game.state == OVER:
            self.text(surface, "STATION SAVED" if game.won else "THE END",
                      (600, 350), 48, YELLOW)

    def numbers(self, surface, game) -> None:
        self.window(surface, (150, 24), "SCORE", f"{game.score:4d}", 24)
        self.window(surface, (330, 24), "WAVE", f"{game.wave:2d}", 24)
        for x, name, now, most, color in (
                (520, "INTEGRITY", game.integrity, game.level.integrity,
                 GREEN),
                (780, "ENERGY", game.energy, game.most_energy, YELLOW),
                (1030, "SHIELDS", game.shields, game.level.shields, CYAN)):
            self.text(surface, name, (x, 32), 16)
            for i in range(most):
                box = pygame.Rect(0, 0, 16, 34)
                box.center = round(x + (i - (most - 1) / 2) * 22), 72
                pygame.draw.rect(surface, self.lit(color) if i < now
                                 else BLACK, box)
                pygame.draw.rect(surface, self.TRIM, box, 1)

    # ---- the original game -----------------------------------------------
    def original(self, surface, game) -> None:
        """Three lanes of seven lights, your ship, and two digits."""
        def spot(lane, row):
            return 600 + (lane - 1) * 110, 186 + row * 62

        # 100 and more were strange signs on the handheld. Here they are not.
        self.window(surface, (600, 24), "SCORE", f"{game.score:3d}", 28)
        for row in range(classic.ROWS):
            y = spot(0, row)[1]
            pygame.draw.arc(surface, (120, 120, 120), (410, y + 12, 380, 70),
                            0.35, 2.8, 2)
            for x in (415, 785):
                self.text(surface, str(classic.ROWS - 1 - row), (x, y + 20),
                          20)
            for lane in range(classic.LANES):
                self.light(surface, spot(lane, row), "off")
        for one in game.others:
            self.light(surface, spot(one["way"][one["row"]], one["row"]),
                       "diamond", AMBER, 20)
        for _, lane, row in game.bursts:
            self.light(surface, spot(lane, row), "cross", YELLOW, 24)
        if game.missile:
            self.light(surface, spot(*game.missile), "up", RED, 18)
        elif game.armed and game.state != classic.OVER:
            self.light(surface, spot(game.lane, classic.ROWS - 1), "up", RED,
                       18)
        pygame.draw.polygon(surface, WHITE, (
            (600, 604), (620, 650), (580, 650)), 3)
        self.light(surface, (spot(game.lane, 0)[0], 662), "bars", CYAN, 10)
        for y, name, value in (
                (300, "STOPPED", game.stopped),
                (420, "TO COME", game.rules.attackers - game.sent)):
            self.text(surface, name, (980, y), 20)
            self.text(surface, str(value), (980, y + 36), 34)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (44, 40, 60), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=80)
    pygame.draw.circle(big, RED, (512, 260), 90)
    pygame.draw.circle(big, AMBER, (260, 400), 55)
    pygame.draw.circle(big, GREEN, (770, 440), 62, 20)
    pygame.draw.rect(big, YELLOW, (496, 390, 32, 200))
    pygame.draw.polygon(big, WHITE, ((512, 600), (400, 760), (624, 760)))
    pygame.draw.rect(big, CYAN, (190, 800, 644, 50), border_radius=20)
