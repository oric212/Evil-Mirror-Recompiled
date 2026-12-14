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

Statuses: ✅ matches the original (compared with the Beetle oracle), 🟢 tested (played or listened to), 🔵 runs (automated
runs only), 🔧 incomplete, ⛔ blocking, ⏳ not reached yet.

## Where things stand

2026-12-13: project started; PSXRecomp chosen as the framework. The developer build boots on OpenBIOS through
the logo films, the menus (driven by an input script) and the opening film into the first level, an ice slope where
Hugo moves and jumps, by about frame 3,100. Up to frame 6,000 no overlay code ran; 99.979% of guest instructions run
as native code. What is still interpreted is OpenBIOS kernel code and two game routines that the game rewrites in
RAM (six calls). Runs are deterministic. Not played by hand yet; sound not listened to yet.

First comparison with the Beetle PSX oracle (same disc, same OpenBIOS, same input): both take the same path from
the logos through the menus, both films and the level card into the first level. The timing differs. The oracle's
BIOS starts the game 319 frames later than the port's; counted from there, the oracle still falls behind, by 120
frames at the first picture and 240 frames by the first level. Cause, from both sides' interrupt traces: PSXRecomp's
CD-ROM model starts a read after a far Setloc with no seek time (first sector within 1 frame), where the oracle
waits 20 to 38 frames; steady reading matches exactly. This is a framework problem, reported upstream as
[psxrecomp#1135](https://github.com/RetroPortingToolKit/psxrecomp/issues/1135). Not
RAM on the language menu, 2 MB from each side: 89% identical, including the program and everything loaded from
disc; the rest is time-dependent (the frame's display list, a streamed-audio buffer, counters, menu animation,
stack). An exact comparison of that part needs the two sides in step first.

In the first level Up walks Hugo forward (he collects diamonds), left and right turn him; it is a free 3D level, so
a timed script cannot finish it. No code has come from the disc in 15,000 frames. Next: the owner plays the level in
the developer build; PSXRecomp records the session as a replay and captures any streamed code
([Phase 1](project/IMPLEMENTATION_PLAN.md#phase-1-first-boot)).

First session by hand (owner, 2026-12-13, about 25,000 frames): frame and audio stutter. It was the developer
build (`build/quick`, unoptimized Debug), which runs at 42 fps on average against 120 fps for the release build
(about 125 in the level); the developer build is for tests, the release build (`build/release`) for playing. The
port has its own app icon, launcher mark, cover and launcher colours, made from the project's logo
(`packaging/art/make_art.py`, set in `title.toml`); the owner chose the violet colour scheme.

2026-12-14: the black pause before the first frame is about 1 s shorter in the release build: the disc image is
hashed for the replay recording with the framework's host-crypto hasher (2.72 s -> 1.65 s from start of emulation to
frame 30, four runs each). Controller: the stick's D-pad threshold is 30% instead of 10% (Hugo no longer turns when
the stick drifts sideways while walking), and vibration plays at 50% through a new framework setting (Vibration
strength, General page). Both framework changes are local commits on a branch of the `external/psxrecomp`
submodule, to be offered upstream; the submodule pointer in this repository still names the upstream commit. Not
checked by hand yet.
