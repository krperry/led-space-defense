# Testing

## Automatic tests

    uv run pytest

- `tests/test_classic.py`: the original game, its rules, its keys and a player
  who uses only the sounds
- `tests/test_game.py`: the rules of the new kinds of game
- `tests/test_app.py`: this game's keys, sounds and words, and a player who
  uses only the sounds
- `tests/test_shell.py`: menus, settings, speech, stopping, high scores and
  missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- The bands, the pings and the warning
- How far and how long a pulse works, cooling and energy
- That a pulse stops only the lowest thing, and what a hit pod costs
- The shield: all sectors, pods, how long, and the time after it
- Hits at the same moment, and a pulse in the last moment
- Drones: how they drift, and that they never do so in reach
- The edges, and the high ticks for hazards only
- Waves, repairs, winning and losing
- That things never arrive together, and that a player who reacts can win on
  every level
- That the five notes can be told apart and matched without stereo
- The same game at any frame rate, in stereo and in mono

## Tests that need a person

None of these had been done when version 1.1.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md, never having played
- [ ] A whole game in stereo with headphones
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns or comparing scores
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Wireless headphones
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured. The mixer's buffer
  is about 6 thousandths of a second, and the sound card adds more.
- The installer is not signed.
- Linux and macOS have not been tried.
