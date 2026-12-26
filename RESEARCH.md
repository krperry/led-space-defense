# Research

The game that Play starts is Mattel's Missile Attack of 1977. This says what
is known about it, how it was found, and what is a guess.

## Sources

Read on 24 and 25 December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Mattel-BattlestarGalacticaManual),
  for the version named Battlestar Galactica Space Alert
- **Video:** [YouTube,
  WOpGEvtPxpM](https://www.youtube.com/watch?v=WOpGEvtPxpM), used for all
  speeds and two sounds
- **Video:** [YouTube,
  SW4Q9COsbjs](https://www.youtube.com/watch?v=SW4Q9COsbjs), used to see how a
  game goes
- [Handheld Empire on Mattel's
  games](https://handheldempire.com/manufacturer.jsp?manufacturer=40)
- [Sean Riddle on the first Mattel LED
  games](https://www.seanriddle.com/firstmattelledgames.html)
- [Toy Tales on Mattel's catalogue of
  1979](https://toytales.ca/mattel-electronics-catalogue-1979/)

## How it plays

| Fact | Finding | Source |
|---|---|---|
| Lights | 3 lanes by 7 rows, and 2 digits | manual, videos |
| Attackers | 20 in a game; they come in patterns that can be learned | manual |
| Points | 6 in the farthest row, down to 0 at your ship | manual |
| The end | one attacker at the bottom of the middle lane, or the all clear | manual |
| An attacker | about 0.25 s at the top, then a row in about 0.2 s; sometimes two at once | video |
| Your missile | a row in about 0.08 s, and it can be steered | video, manual |
| A hit | about 1350 and 3540 Hz in turns for 0.33 s | video |
| A launch | about 0.12 s of 4800, 689 and 925 Hz | video |

## Guesses

- The patterns themselves, and how often an attacker changes lanes
- How often two come together
- How long you wait after a miss. Here it is 0.6 seconds, and 0.4 after a hit.
- The notes of the all clear and of the end

## Not in the original

- Other speeds, 10 or 40 attackers, only one at a time, and attackers that
  stay in their lanes
- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.

## The new kinds of game

They are not from any handheld. These are their own ideas:

- Five sectors with a note each, ten bands, and pings that get quicker
- Meteors, drones that drift, and pods that must land
- The pulse, its energy, the shield and the repairs
- Waves with a rest between them, the points and the levels
- The look and every sound

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. Its sounds
are made again from arithmetic. The manual and the videos were only used to
learn how it plays.
