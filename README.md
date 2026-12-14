<p align="center">
  <img src="docs/images/logo.jpeg" alt="Hugo: Evil Mirror Recompiled" width="100%">
</p>

<h1 align="center">Hugo: The Evil Mirror: PC Port</h1>

<p align="center">
  The PlayStation game <i>Hugo: The Evil Mirror</i> (USA, SLUS-01559), recompiled into a native Windows game.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20development-orange" alt="Early development">
  <img src="https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-blue" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/license-PolyForm%20Noncommercial-green" alt="PolyForm Noncommercial 1.0.0">
</p>

---

> **Early development.** The build, made with [PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp), boots
> through the menus and films into the levels, and automated runs reach all three worlds at 60 pictures per second.
> It has not been played through by hand, and sound and films are not checked yet. Progress is recorded in
> [docs/PROG.md](docs/PROG.md).

## What it will be

- **A native PC game.** The game's own PlayStation code, translated ahead of time and run as a Windows program. No
  emulator to set up.
- **The original game, exactly.** Results are compared with the original running in an emulator: memory, pictures
  and sound.
- **Better than the original where it does not change the game:** higher resolution, widescreen where possible,
  modern controllers, fast loading.

## Requirements

- Windows 10 or 11, 64-bit.
- Your own disc image of **Hugo: The Evil Mirror (USA)**, `SLUS-01559`, as `.cue`/`.bin`, `.chd`, `.iso` or `.img`.

**The project contains no game.** Everything is built from, and runs on, your own copy.

## Playing

- **Put your disc image in the `data` folder** next to the game. The launcher finds it at every start; if it is
  missing, the launcher says where to put it, opens the folder and picks the disc up as soon as it arrives.
- **The launcher** has a short Settings page: window size, fullscreen, VSync, a Faithful or Best picture preset,
  resolution (Native up to 8x, or Match screen), supersampling (Off, 2x, 4x), smooth scaling, texture filtering, an
  old-TV screen model with scanlines, volume, vibration strength and a frame-rate readout. Every row has a one-line
  description.
- **Mods:** the launcher's Mods page lists the mods installed in `mods/installed` next to the game, each with an on
  and off switch. Changes apply when you press PLAY.
- **In game, Tab opens the menu** (display, audio, picture and game options; resolution and supersampling change
  live). F shows or hides the frame rate in the top-left corner.

## How it works

The port is a game project built on [PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp), a static
recompilation framework for the PlayStation:

- **The game's program is recompiled.** PSXRecomp translates the game's MIPS R3000A code into C and compiles it into
  a native Windows program. Code the game loads from the disc later (overlays) is captured, compiled and cached; an
  interpreter covers it until then.
- **A shared PlayStation runtime** from PSXRecomp stands in for the console: graphics, sound, CD-ROM, the geometry
  coprocessor, controllers and memory card.
- **A free BIOS.** The console's system software is [OpenBIOS](https://github.com/grumpycoders/pcsx-redux), also
  recompiled, so no console BIOS is needed.
- **This project adds the game-specific parts:** the disc identity, the game's configuration and analysis inputs,
  fixes the game needs, and enhancements.

## Documents

| Document | Contents |
| --- | --- |
| [Progress](docs/PROG.md) | Status and next steps |
| [Implementation plan](docs/project/IMPLEMENTATION_PLAN.md) | Goals, phases and working rules |
| [Disc layout](docs/reference/DISC_LAYOUT.md) | What is on the disc and in the game's data archive |
| [Content and licenses](docs/project/LEGAL.md) | Game-file policy and dependency licenses |

## No game data

This repository contains no game data: no disc images, no executables from the disc, no extracted files and no code
generated from the game.

AI tools are used for coding, investigation and documentation. Changes are checked with automated tests and
comparisons against the original game; unverified work is labeled in the progress records.

## License

The project's own files are licensed under the [PolyForm Noncommercial License 1.0.0](LICENSE), with the
additional permissions in [PERMISSIONS.md](docs/project/PERMISSIONS.md): free to use, change and share, supported by donations
or advertising if you like, but never sold. This matches PSXRecomp's license. The game itself is not included and
is not covered.

## Credits

- **[oric212](https://github.com/oric212):** the PC port; owner and maintainer.
- **[PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp)** by Matthew Stanley
  ([mstan](https://github.com/mstan)) and the [Retro Porting Toolkit](https://retroportingtoolkit.com/) team: the
  recompiler, the PlayStation runtime and the build and release tools this port is built on.
- **[OpenBIOS](https://github.com/grumpycoders/pcsx-redux)** by the PCSX-Redux authors: the free PlayStation BIOS
  the port runs on.
- *Hugo* and *Hugo: The Evil Mirror* belong to their respective owners. This is an unofficial fan project, not
  affiliated with or endorsed by them.
