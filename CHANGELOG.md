# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## 1.6.0, 31 December 2026

- Grave, the key above Tab, says the last message again. Backspace still does
  it too.
- Some keys moved, so that your left hand reaches them while your right hand
  is on the arrow keys.
- In the original game, W tells your lane, in place of L.
- In the newer games, D tells what is coming, in place of L. E tells the
  integrity too, so you need no H.
- The old keys still work.

## 1.5.0, 31 December 2026

- **Game controllers are now off until you turn them on.** If you play with a
  controller, turn on Game controllers in Settings. You need the keyboard for
  that once. While it is off, the game does not look for controllers at all.
- The game can look for a new version and install it. Choose Check for updates
  in the main menu. It looks by itself only if you turn that on in Settings.
- If the game stops with an error or does not answer any more, it writes a
  report. You can read it, save it, email it or delete it. Your name, your
  files and other personal information are not in it, and nothing is sent
  until you send it yourself.
- Inside LED Games, the game follows the Settings of LED Games, until you
  change a line in the game itself.
- A problem with a screen reader or a controller no longer ends the game. A
  controller that nobody used can be taken away without stopping the game, and
  one that vibrates too slowly is left alone.
- The game also starts when Windows lists no screen.

## 1.4.0, 30 December 2026

- Works with a game controller, in the menus and in the games. The part Game
  controller in the help tells what each button does, and so does Controller
  buttons in the Help menu. The keyboard works as before.
- The controller vibrates with what happens in a game. Controller vibration,
  in Settings, turns that off.

## 1.3.0, 29 December 2026

- Settings has a new line, Game sounds. Three kinds of sound can now each be
  on or off: the opening announcement, the sounds for blind players, and the
  game sounds. Turning one off never changes the other two.
- The sounds for ten in a row, the end of a wave and the end of a mission are
  game sounds now, so you hear them without the sounds for blind players.
- The opening announcement fits everybody. It no longer talks about listening.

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
