# Current progress

Evil Mirror Recompiled is a port of *Hugo: The Evil Mirror* (USA, SLUS-01559) to Windows. The game's own code will
be translated into C++ and run as an ordinary PC program on a small layer that stands in for the PlayStation. The
[implementation plan](project/IMPLEMENTATION_PLAN.md) explains the approach.

| Part of the game | Status |
| --- | --- |
| Disc and data archive | 🔧 Surveyed by hand ([disc layout](reference/DISC_LAYOUT.md)); tools not written yet |
| Recompiler | ⏳ Not started |
| Startup | ⏳ Not started |
| Graphics, films, sound | ⏳ Not started |
| Controllers, memory card | ⏳ Not started |

Statuses: ✅ matches the original (compared with DuckStation), 🟢 tested (played or listened to), 🔵 runs (automated
runs only), 🔧 incomplete, ⛔ blocking, ⏳ not reached yet.

## Where things stand

2026-12-13: project started. The disc's file system and the `HUGO5.CD` archive's chunk format are mapped by hand.
Next: [Phase 0](project/IMPLEMENTATION_PLAN.md#phase-0-research-current), the disc tool.
