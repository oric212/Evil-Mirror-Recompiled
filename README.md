<p align="center">
  <img src="assets/logo.jpeg" alt="Hugo: Evil Mirror Recompiled" width="100%">
</p>

<h1 align="center">Hugo: The Evil Mirror: PC Port</h1>

<p align="center">
  The PlayStation game <i>Hugo: The Evil Mirror</i> (USA, SLUS-01559), recompiled into a native Windows game.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-early%20development-orange" alt="Early development">
  <img src="https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-blue" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/license-GPL--3.0-green" alt="GPL-3.0">
</p>

---

> **Early development.** There is nothing to play yet. The project is in its research phase: mapping the disc,
> the game's data files and its program. Progress is recorded in [docs/PROG.md](docs/PROG.md).

## What it will be

- **A native PC game.** The game's own PlayStation code, translated to C++ and run as a Windows program. No emulator
  to set up.
- **The original game, exactly.** Results are compared with the original running in an emulator: memory, files,
  pictures and sound.
- **Better than the original where it does not change the game:** higher resolution, widescreen where possible,
  modern controllers, fast loading.

## Requirements

- Windows 10 or 11, 64-bit.
- Your own disc image of **Hugo: The Evil Mirror (USA)**, `SLUS-01559`, as a `.bin`/`.cue` pair.

**The project contains no game.** Everything is built from, and runs on, your own copy.

## How it works

The game's PlayStation program (MIPS R3000A code) is translated to C++ ahead of time and built into a Windows
program. A small hand-written layer stands in for the console:

- **Recompiled game code is the base.** Hand-written C++ replaces individual functions only where it pays off.
- **Native services instead of emulated hardware:** the disc, controllers, memory card and the console's system calls
  are answered directly on the PC.
- **Only what the game drives directly is emulated:** the GPU's drawing commands, the GTE (the geometry coprocessor),
  the SPU (sound), the MDEC (film decoder) and the timers.
- **Anything unsupported stops the run** at a checked boundary that names it, instead of guessing.

The approach follows [BT2-Recomp](https://github.com/oric212/BT2-Recomp), the same author's PlayStation 2 port of
*Dragon Ball Z: Budokai Tenkaichi 2*.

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

## Credits

- **[oric212](https://github.com/oric212):** the PC port; owner and maintainer.
- *Hugo* and *Hugo: The Evil Mirror* belong to their respective owners. This is an unofficial fan project, not
  affiliated with or endorsed by them.
