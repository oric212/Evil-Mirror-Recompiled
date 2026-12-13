# Evil Mirror Recompiled: working instructions

Use this repository as the project root.

## Start of a session

1. Read `docs/PROG.md` (current state), `docs/progress/ACTIVE_PASS.md` (handoff and how to run) and
   `docs/project/IMPLEMENTATION_PLAN.md` (order of work).
2. Before work on an unfamiliar PS1 subsystem, write or read its plan in `docs/plans/<subsystem>/`.

## Goal and architecture

A native Windows x64 port of *Hugo: The Evil Mirror* (USA, SLUS-01559) with a minimal compatibility layer, not a
PS1 emulator. The method is BT2-Recomp's (`D:\Cs\Cpp\BT2-Recomp`), adapted to the PS1.

- **Recompiled game code is the base.** R3000A code runs as generated native C++. Replace individual functions with
  hand-written C++ only where it pays off. No full decompilation or full-system emulation. An interpreter may run
  only as a logged bridge for code the map does not hold yet; what it runs is compiled natively at the next build.
- **Native services over emulation.** BIOS calls (A0/B0/C0 tables), the CD-ROM, controllers and memory card are
  answered by host code at the highest boundary the game's evidence supports. Emulate only what the game drives
  directly: GPU (GP0/GP1 packets and DMA), GTE, SPU, MDEC, root counters, DMA and interrupts.
- **Smallest layer.** Implement only what the game reaches, in the simplest native form. One implementation per
  behavior; generalize verified special cases instead of adding handlers gated on guest PCs or call counts.
- **Fail explicitly.** Unsupported requests stop at a checked boundary that names them; never fake success.
- **References:** adapt behavior, never copy implementations 1:1, and never copy decompiled game code. Keep unknown
  function names neutral. The PC release of the game (same engine, x86 with RTTI class names) is a reverse-engineering
  reference only; none of its files or code enter the repository.

## Correctness and status

- **Game-visible results must match the original:** RAM, VRAM, files, replies, frames, sound. The reference is
  DuckStation running the same disc. Prefer byte-exact comparisons of memory and requests over judging pictures.
- **The user verifies by inspection.** Save frames to `work/frames/` and audio to `work/audio/` and ask. Record what
  they confirmed, separately from comparisons with the original.
- **Honest status.** Keep Verified separate from Operational or untested. Say what was measured, on which run.

## Meaning of "continue"

A plain "continue" runs a goal-driven pass through "Current next step" in the implementation plan, in order:
inspect -> gather evidence -> implement the native replacement or general behavior -> tests and original comparisons
-> next item. Stop only when a new major subsystem needs its own plan, required information is unavailable, or the
next change would be speculative. End of every pass: update `docs/PROG.md`, the handoff and the monthly history,
review the staged files, commit and push.

## Content rules

Never download or commit proprietary game or BIOS content, retail executables, disc images, extracted assets,
captures, recordings or proprietary-derived generated code. Local content (`rom/`, `game_data/`), analysis output
(`work/`, `research/`), generated code (`game/generated/`) and build output stay ignored. Documents record numbers
and descriptions only. `assets/logo.jpeg` is the project's own logo.

## Builds and tools

- Python tools live in `tools/<area>/`, each with tests. Run Python that reads disc content with `-I`.
- Native code builds with CMake and Ninja under MSVC (Visual Studio 2022), as in BT2-Recomp.
- Long-running commands write a timestamped log; give the user a command to follow it.

## Documentation

`docs/PROG.md` (current progress), `docs/progress/` (handoff, monthly history), `docs/project/` (plan, legal),
`docs/reference/` (reverse-engineering evidence), `docs/plans/<subsystem>/`, `docs/guides/`. Never leave a document
loose in `docs/`. Read and write docs as UTF-8. When a file moves, update every link to it.

## Commits

Review the staged files before each commit: no proprietary or generated content, no stray artifacts. Commit messages
describe the change; no tool or assistant attribution lines.
