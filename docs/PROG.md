# Current progress

Evil Mirror Recompiled is a port of *Hugo: The Evil Mirror* (USA, SLUS-01559) to Windows, built as a game project
on [PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp). The game's own code is recompiled and runs as an
ordinary PC program on PSXRecomp's PlayStation runtime. The [implementation plan](project/IMPLEMENTATION_PLAN.md)
explains the approach.

| Part of the game | Status |
| --- | --- |
| Project setup (PSXRecomp title, toolchain) | 🔵 Done; runs on OpenBIOS only |
| Code generation and build | 🔵 2,998 functions generated (11 seeded from virtual-method tables); developer build compiles |
| Boot to the title menu | 🔵 Logos, ITE Media film, Hugo-Net clip, title screen and language menu reached in an automated run |
| Menus to the first level | 🔵 Language, main menu, new game, difficulty, film and loading to the first level (ice slope) with scripted input |
| Worlds and overlays | 🔧 First level runs; no overlay code ran up to it |
| Films, music, sound | ⏳ Not reached yet |
| Controllers, memory card | ⏳ Not reached yet |
| Data archive research | 🔧 Surveyed by hand ([disc layout](reference/DISC_LAYOUT.md)) |

Statuses: ✅ matches the original (compared with DuckStation), 🟢 tested (played or listened to), 🔵 runs (automated
runs only), 🔧 incomplete, ⛔ blocking, ⏳ not reached yet.

## Where things stand

2026-12-13: project started; PSXRecomp chosen as the framework. The developer build boots on OpenBIOS through
the logo films, the menus (driven by an input script) and the opening film into the first level, an ice slope where
Hugo moves and jumps, by about frame 3,100. Up to frame 6,000 no overlay code ran; 99.979% of guest instructions run
as native code. What is still interpreted is OpenBIOS kernel code and two game routines that the game rewrites in
RAM (six calls). Runs are deterministic. Not compared with DuckStation yet; not played by hand yet; sound not
listened to yet. Next: DuckStation is installed in `D:\ps1`; compare the run with it
([Phase 1](project/IMPLEMENTATION_PLAN.md#phase-1-first-boot)).
