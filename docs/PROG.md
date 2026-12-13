# Current progress

Evil Mirror Recompiled is a port of *Hugo: The Evil Mirror* (USA, SLUS-01559) to Windows, built as a game project
on [PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp). The game's own code is recompiled and runs as an
ordinary PC program on PSXRecomp's PlayStation runtime. The [implementation plan](project/IMPLEMENTATION_PLAN.md)
explains the approach.

| Part of the game | Status |
| --- | --- |
| Project setup (PSXRecomp title, toolchain) | 🔵 Done; runs on OpenBIOS only |
| Code generation and build | 🔵 2,987 functions generated; developer build compiles |
| Boot to the title menu | 🔵 Logos, ITE Media film, Hugo-Net clip, title screen and language menu reached in an automated run |
| Worlds and overlays | ⏳ Not reached yet |
| Films, music, sound | ⏳ Not reached yet |
| Controllers, memory card | ⏳ Not reached yet |
| Data archive research | 🔧 Surveyed by hand ([disc layout](reference/DISC_LAYOUT.md)) |

Statuses: ✅ matches the original (compared with DuckStation), 🟢 tested (played or listened to), 🔵 runs (automated
runs only), 🔧 incomplete, ⛔ blocking, ⏳ not reached yet.

## Where things stand

2026-12-13: project started; PSXRecomp chosen as the framework. The first developer build boots on OpenBIOS
through the logo films and the title screen to the language menu in 3,600 frames, with 99.97% of guest
instructions running as native code (0.03% interpreted). Not compared with DuckStation yet; not played by hand yet.
Next: [Phase 1](project/IMPLEMENTATION_PLAN.md#phase-1-first-boot), past the language menu into the game.
