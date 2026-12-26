# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## 1.2.0, 25 December 2026

- The main menu now has Game type, which is original or extended. Play
  starts the original, or the extended game that is chosen in the line after
  Game type. Options has only the options of that type.
- The newer kinds of game are now called the extended games.
- The practice with two attackers is now called Two together. Its old name was
  also the name of an option, so the menu read it as on or off.

## 1.1.0, 25 December 2026

- The game now plays like Mattel's Missile Attack of 1977, which was also sold
  as Space Alert. The rules come from the manual, and the speeds and two of
  the sounds were measured in a video of a working one.
- The sounds and speech for blind players are on. Turn them off in Settings,
  and only the sounds of the original are left.
- Options for speed and more. The original's own choices come first.
- The games of version 1.0.0 are still here. Choose them in Options, under
  Kind of game.

## 1.0.0, 24 December 2026

The first version. The automatic tests pass, but blind players have not tested
it yet, and their reports are very welcome.

- A mission of eight waves, and an endless watch
- Meteors, drones that drift, and rescue pods that must land
- Pulses with energy, and a shield over all sectors
- Three levels with a high score for each
- Practice for one and two things, for pods, and for saving energy
- Speech through JAWS, NVDA, other screen readers or Windows
- Stereo or mono, with a note for every sector
- Practice, sound lessons and a sound quiz
- An opening announcement and the script that makes it
- A Windows installer
- Open source under the MIT License
