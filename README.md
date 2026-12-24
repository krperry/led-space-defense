# LED Space Defense

Defend a rescue station in the style of the LED handhelds of the late 1970s.
Meteors and drones come down on five sectors. Move your interceptor under
them, stop them with short pulses, and let the rescue pods land.

You can play it entirely by ear. Sighted players see the approach in lights.
Both play the same game by the same rules. Between waves you can rest as long
as you like.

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

New to the game? Open Practice, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

1. Press Enter to start a wave. Things come down from far away and ping, each
   in the note of its sector: low on the left, high on the right.
2. Move with Left and Right Arrow until you are in the sector of a meteor or a
   drone. The note of your interceptor is then the same as that of the ping.
3. When the thing is near enough, you hear two quick high ticks. Press Space.
4. Let rescue pods land. They ring two soft bells.

## Keys

| Key | What it does |
|---|---|
| Left and Right Arrow | Move the interceptor by one sector |
| Space bar | Send up a pulse |
| Shift, or Up Arrow | Raise the shield |
| Enter | Start a wave, and go on after a game |
| S | Score, wave, how many are to come, and how many in a row |
| E | Energy and shields |
| H | Integrity of the station |
| L | Everything that comes, its sector and band, and where you are |
| Backspace | The last message again |
| Escape | Stop the game and open the game menu |
| F1 | What to do now. Press it again for the full help page. |

The question keys change nothing, but the game goes on while you listen. To
take your time, press Escape first.

If you press Shift five times quickly, Windows may ask about Sticky Keys. Up
Arrow does the same as Shift and avoids that.

## What comes

- **Meteors** fall straight down. 10 points.
- **Drones** are slower and may drift to the next sector while they are far
  away. Once they are near enough for a pulse they stay in their sector. 20
  points.
- **Rescue pods** want to land. A pod that gets home gives 30 points. If you
  hit one, you lose 30.

They pass ten bands, from 9 far away to 0 just above the station. No two have
quite the same speed.

## Rules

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

## Kinds of games

- **Mission:** eight waves. Each has more to stop and is faster.
- **Endless watch:** waves go on until the station is lost.
- **Practice:** one at a time, two at a time, pods and hazards, and saving
  energy. Nothing can harm the station there.

| Level | Seconds for a band | At the same time | Integrity | Energy | Shields | Drones drift |
|---|---|---|---|---|---|---|
| Easy | 0.70 | up to 2 | 8 | 10 | 3 | seldom |
| Standard | 0.54 | up to 3 | 6 | 8 | 2 | sometimes |
| Hard | 0.42 | up to 4 | 4 | 6 | 2 | often |

These are the times of a meteor in the first wave. The first waves have fewer
things at the same time.

## Settings

The game remembers your choices and high scores in
`%APPDATA%\LED Space Defense`.

- Sounds for blind players: on or off. When off, a game has only the arcade
  sounds and no speech.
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

- `game.py`: the rules, with no sound, picture or keys
- `LICENSE`: the MIT license
- `engine.py`: the steady clock under the rules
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

This is a new game in the style of the late 1970s. It is not connected with
Mattel or any other maker, and contains no part of their programs, manuals or
artwork.
