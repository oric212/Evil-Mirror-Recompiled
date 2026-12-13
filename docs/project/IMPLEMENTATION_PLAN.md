# Implementation plan

## Goal

A native Windows port of *Hugo: The Evil Mirror* (USA, SLUS-01559) that plays exactly like the original, built
from the player's own disc image. How to work on it is in the [working rules](../guides/WORKING_RULES.md).

## Approach

The port is a game project on [PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp), an existing static
recompilation framework for the PlayStation (beta; about 15 games ported with it, among them *Tomba!*,
*Ape Escape* and *Mega Man X4–X6*). PSXRecomp translates the game's R3000A code into C, compiles it with a shared
PS1 hardware runtime, and boots it on the recompiled OpenBIOS. Overlays streamed from the disc are captured and
compiled ahead of time, with an interpreter as the fallback.

Alternatives considered on 2026-12-13: writing a dedicated recompiler with native services, and
[PS1Recomp](https://github.com/PS1Recomp/ps1-recomp) (one validated game). PSXRecomp was chosen because it already
runs many games and has the per-game project workflow, overlay compilation, enhancements, translations and release
packaging a port needs.

## Phases

### Phase 0: setup (done 2026-12-13)

1. Toolchain and framework: PSXRecomp's Windows toolchain, and `external/psxrecomp/` and `external/recomp-ui/` as submodules.
2. `python external/psxrecomp/tools/title.py add` in this repository: title files (`game.toml`, `title.toml`, seeds,
   `CMakeLists.txt`, packaging) generated from the USA disc; generated code and builds stay ignored.
3. Developer build (`title.py build --mode quick`) on OpenBIOS only.

### Phase 1: first boot (current)

Boot -> logos -> intro film -> title menu -> first level (all reached on 2026-12-13 in automated runs). Record what
works and the smallest sequence that reproduces each failure. Compare with PSXRecomp's Beetle PSX oracle (set up
2026-12-13).

### Phase 2: the whole game

Every world and its overlays: capture, compile ahead of time, compare with the oracle. Controllers, memory card,
films and XA music.

### Phase 3: enhancements and release

Widescreen, higher resolution, launcher settings and a release through PSXRecomp's packaging.

### Research alongside the phases

- The `HUGO5.CD` archive and the level files ([disc layout](../reference/DISC_LAYOUT.md)): an asset tool for
  pictures, sounds and text tables, for debugging and for later content work.
- The PC release as a map of the engine's systems.

## Current next step

Phase 1: the first level is a free 3D level that a timed script cannot finish. The owner plays it (and further) in
the developer build; PSXRecomp saves the session as a Playable Replay (`.psxrpl`, `saves/replays`), which becomes
the repeatable route past it (`--replay`), and records any code streamed from the disc. Then: compile that code
ahead of time, and listen to the captured sound. Load timing waits on [psxrecomp#1135](https://github.com/RetroPortingToolKit/psxrecomp/issues/1135).
