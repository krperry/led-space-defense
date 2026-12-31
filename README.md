# LED Space Defense

Mattel's Missile Attack of 1977, also sold as Space Alert, made again for
blind and sighted players. You can play it entirely by ear. Sighted players
get a field made of lights. Both play the same game by the same rules.

Twenty attackers fly toward your ship. Guide your missile to each of them, as
far away as you can.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-space-defense/releases/latest) and run
it. You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

The field has 3 lanes and 7 rows. Your ship is at the bottom, in the middle
lane. If one attacker reaches it there, the game is over. On the left and
right they fly by.

Press Space to start. Then Space fires a missile. Left and Right Arrow move
the guidance control, and a missile that is flying follows it.

Each attacker has the note of its lane: low on the left, high on the right. It
sounds once for each row and gets louder as it comes near. When it is in the
lane of your guidance control, it growls. Then fire!

Many attackers change lanes on the way. They follow certain patterns, which
you can learn. Sometimes two come close together.

A hit in the farthest row is 6 points, and one less for each row nearer. After
a hit you soon have a new missile. After a miss it takes longer. A click tells
that the next one is ready.

When all 20 have come, you hear the all clear. Under 25 points: return to
Earth! With 75 or more you are a space commander, and more than 100 is
possible.

To ask: S for the score, W for the lane of your guidance control and your
missile, D for the attackers, and G for everything.

| Key | What it does |
|---|---|
| Space bar | Start. Then fire a missile. |
| Left and Right Arrow | Move the guidance control, and a flying missile |
| S | Score |
| W | Your lane, and whether a missile is ready |
| D | Where the attackers are |
| G | Everything about the game |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game type** is original or extended. Original is the game of the
   handheld. Extended has the newer games.
3. **Extended game** chooses one of the newer games. This line is there only
   when Game type is extended.
4. **Options** has the options of that type.
5. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## Options of the original

- **Speed:** regular, half speed, 50 percent faster or super fast
- **Attackers:** 20, 10 or 40
- **Two at a time:** on or off
- **Attackers change lanes:** on or off

Only games with the original's own choices, which are named first, count for
its high scores.

The sounds and speech for blind players are on at first. Turn them off in
Settings, under Sounds for blind players, and only the sounds of the handheld
are left.

[RESEARCH.md](RESEARCH.md) says how the original was studied and what is not
known.

## How to play the extended games

Set Game type to extended, and choose one under Extended game. Their practice
is in Options, under Practice.

1. Press Enter to start a wave. Things come down from far away and ping, each
   in the note of its sector: low on the left, high on the right.
2. Move with Left and Right Arrow until you are in the sector of a meteor or a
   drone. The note of your interceptor is then the same as that of the ping.
3. When the thing is near enough, you hear two quick high ticks. Press Space.
4. Let rescue pods land. They ring two soft bells.

## Keys of the extended games

| Key | What it does |
|---|---|
| Left and Right Arrow | Move the interceptor by one sector |
| Space bar | Send up a pulse |
| Shift, or Up Arrow | Raise the shield |
| Enter | Start a wave, and go on after a game |
| S | Score, wave, how many are to come, and how many in a row |
| E | Energy, shields, and the integrity of the station |
| D | Everything that comes, its sector and band, and where you are |
| Backspace, or Grave (`) | The last message again |
| Escape | Stop the game and open the game menu |
| F1 | What to do now. Press it again for the full help page. |

The question keys change nothing, but the game goes on while you listen. To
take your time, press Escape first.

If you press Shift five times quickly, Windows may ask about Sticky Keys. Up
Arrow does the same as Shift and avoids that.

## What comes of the extended games

- **Meteors** fall straight down. 10 points.
- **Drones** are slower and may drift to the next sector while they are far
  away. Once they are near enough for a pulse they stay in their sector. 20
  points.
- **Rescue pods** want to land. A pod that gets home gives 30 points. If you
  hit one, you lose 30.

They pass ten bands, from 9 far away to 0 just above the station. No two have
quite the same speed.

## Rules of the extended games

- **The pulse** gets four bands far, straight up from where you are. It lasts
  a quarter of a second and stops the first thing it meets, which is the
  lowest one. Even a pod! The next pulse is ready after half a second.
- **Energy:** each pulse uses one, also when it hits nothing. It comes back
  slowly, and is full again after each wave.
- **The shield** covers all five sectors for three seconds. It takes every hit
  and lets pods in, but gives no points for meteors and drones. After it goes
  off, the next one needs two seconds. You get one more after each wave, up to
  the number of the level.
- **Integrity:** each hit takes one. At zero the station is lost. After each
  wave one hit is repaired.
- **In a row:** every fifth hazard stopped in a row gives a bonus: 10, then
  20, up to 50. A hit on the station, a hit pod, or a pulse into empty sky
  starts the row again.
- **The end of a wave** gives 50 points. If you save the station, each
  integrity that is left gives 20 more.

## The extended games

- **Mission, eight waves:** each has more to stop and is faster.
- **Endless watch:** waves go on until the station is lost.
- **Practice:** one at a time, two together, pods and hazards, and saving
  energy. Nothing can harm the station there.

| Level | Seconds for a band | At the same time | Integrity | Energy | Shields | Drones drift |
|---|---|---|---|---|---|---|
| Easy | 0.70 | up to 2 | 8 | 10 | 3 | seldom |
| Standard | 0.54 | up to 3 | 6 | 8 | 2 | sometimes |
| Hard | 0.42 | up to 4 | 4 | 6 | 2 | often |

These are the times of a meteor in the first wave. The first waves have fewer
things at the same time.

## Options of the extended games

Both extended games use the level.

- **Level:** easy; standard; hard. At first standard.
- **Practice:** One at a time; Two together; Pods and hazards; Save your
  energy; Practice guide.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Move the guidance control, and a flying missile. |
| A | Start. Then fire a missile. |
| B | Everything about the game. |
| X | Your lane, and whether a missile is ready. |
| Y | Where the attackers are. |
| Right bumper | Score. |

### The extended games

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Move the interceptor by one sector. |
| Directional pad or left stick, up | Raise the shield. |
| A | Start a wave, send up a pulse, and go on after a game. |
| B | Raise the shield. |
| X | Everything that comes, its sector and band, and where you are. |
| Y or Left bumper | Energy, shields, and the integrity of the station. |
| Right bumper | Score, wave, how many are to come, and how many in a row. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in
`%APPDATA%\LED Space Defense`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono takes the pan away. The notes still tell the
  five sectors apart.
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDSpaceDefenseSetup-<version>.exe` with Inno Setup 6. The
installer needs no administrator password, and players do not need Python. If
Inno Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: the keys, words and sounds of the original
- `original.py`: starts the original or an extended game
- `game.py`: the rules of the extended games
- `LICENSE`: the MIT license
- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Space Defense is open source under the [MIT License](LICENSE). It is by
Ken Perry and builds on [LED
Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
