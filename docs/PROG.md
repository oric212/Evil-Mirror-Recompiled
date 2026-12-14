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
| Worlds and overlays | 🔵 All three worlds reached from the world-select screen by the sweep tool and played 9,000 frames each; no overlay code ran |
| Frame rate | 🔵 60 pictures per second in the levels (was about 49) with `guest_cycle_scale = 2` |
| Films, music, sound | ⏳ Not reached yet |
| Controllers, memory card | ⏳ Not reached yet |
| Launcher and in-game menu | 🔵 Lean launcher (disc from the `data` folder, short Settings), Tab menu with Resolution and Supersampling; 7 resolution choices and a one-line description under each Settings row; Mods page with an on/off switch per installed mod; checked by screenshot, not played |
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

2026-12-14, second pass: a whole-game sweep (`tools/autotest/game_sweep.py`) drives the release build silently
through the menus to each of the three worlds (the world-select screen offers Mobnuts, Berserk Vikings and Roman
Beavers from the start) and plays each for 9,000 frames with seeded random walking and jumping. All three ran to
the end with 99.99% native code, no overlay code and no stall past the start-up pause. In the 3D levels the game
ran out of PS1 CPU time and drew a new picture on about 49 of 60 VBlanks; `[timing] guest_cycle_scale = 2` gives it
twice the CPU time per VBlank and it now draws 60 (59.9-60.0 in all three worlds). Its logic follows VBlanks, so
Hugo is at the same place at the same VBlank either way. Cost: unpaced, the release build runs 91 VBlanks/s
instead of 132, still 1.5 times real time. A small frame-rate readout (the game's pictures per second) is on by
default in the top-left corner; it is a new framework setting (`[video] fps_counter`, launcher General page "Show
frame rate", F toggles it). Not played or looked at by hand yet; frame times in a paced window not measured.

2026-12-14, third pass: at the owner's request the launcher is lean and the game has a Tab menu. The disc is taken
from a `data` folder next to the game (no picker; the launcher says where to put it and finds it by itself); the
disc detail table, platform line, repeated headings and Mods button are gone, and Settings keeps Volume, Vibration,
window and fullscreen, VSync, the picture preset, Internal resolution, Supersampling (Off, 2x, 4x), the CRT filter
and image filtering. Tab opens and closes the in-game menu, which now has Resolution and Supersampling rows. These
are new framework options (`game.toml [launcher]`), kept on local framework branches for upstream pull requests.
Checked by screenshots of the release build; Supersampling 2x at 4x renders at 8x (start-up log). Not played by
hand yet.
