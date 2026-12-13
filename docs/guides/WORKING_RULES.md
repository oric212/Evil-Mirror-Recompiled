# Evil Mirror Recompiled: working rules

Rules for working on this repository (people and AI agents). Paths are relative to the repository root.
A local, untracked `.claude/CLAUDE.md` can load this file for Claude Code.

## Start of a session

1. Read `docs/PROG.md` (current state), `docs/progress/ACTIVE_PASS.md` (handoff and how to run) and
   `docs/project/IMPLEMENTATION_PLAN.md` (order of work).
2. Before changing how the game runs, read the matching PSXRecomp guide in `external/psxrecomp/docs/` (start with
   `GETTING_STARTED.md`, `EXECUTION_MODEL.md` and `AOT_SHARDING.md`).

## Goal and architecture

A native Windows port of *Hugo: The Evil Mirror* (USA, SLUS-01559), built as a game project on
[PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp).

- **The framework owns the runtime; this project owns the game.** PSXRecomp (`external/psxrecomp/` submodule, pinned)
  provides the recompiler, the PS1 hardware runtime, the recompiled OpenBIOS, the launcher and the packaging. This
  repository holds the title's configuration (`game.toml`), analysis inputs (seeds, symbols), game-specific hooks,
  mods and documentation.
- **Fix causes, not output.** Never hand-edit generated code. Fix the analysis inputs, the configuration or a
  documented hook. A general runtime problem goes upstream to PSXRecomp as an issue or pull request, not into a
  local fork.
- **Use the framework's workflow.** Create, generate, build and package through PSXRecomp's own tools
  (`tools/new_project_layout/setup_project.ps1`, `tools/title.py`, `tools/package_title_release.ps1`); add no
  per-title build or packaging scripts.
- **Overlays:** the game may stream code from the disc. Reaching the title screen proves nothing about later scenes;
  extend coverage with the framework's overlay capture and AOT sharding.
- **References:** adapt behavior, never copy decompiled game code. Keep unknown function names neutral. The PC
  release of the game (same engine, x86 with RTTI class names) is a reverse-engineering reference only; none of its
  files or code enter the repository.

## Correctness and status

- **Game-visible results must match the original.** Automated comparisons use PSXRecomp's Beetle PSX oracle
  (`psx-beetle`) running the same disc on the same OpenBIOS; DuckStation is for checks by eye and by hand (the
  owner's decision, 2026-12-13). Prefer byte-exact comparisons of memory over judging pictures.
- **The user verifies by inspection.** Save frames to `work/frames/` and audio to `work/audio/` and ask. Record what
  they confirmed, separately from comparisons with the original.
- **Honest status.** Keep Verified separate from Operational or untested. Say what was measured, on which run.

## Meaning of "continue"

A plain "continue" runs a goal-driven pass through "Current next step" in the implementation plan, in order:
inspect -> gather evidence -> fix the configuration, analysis or hook -> rebuild -> compare with the original ->
next item. Stop only when a new subsystem needs its own plan, required information is unavailable, or the next
change would be speculative. End of every pass: update `docs/PROG.md`, the handoff and the monthly history, review
the staged files, commit and push.

## Content rules

Never download or commit proprietary game or BIOS content, retail executables, disc images, extracted assets,
captures, recordings or generated code. Local content (`rom/`, `game_data/`), analysis output (`work/`,
`research/`), generated code and build output (`build*/`) stay ignored. Documents record numbers and descriptions
only. `docs/images/logo.jpeg` is the project's own logo.

## Builds

- **No retail BIOS.** The port builds and runs on the recompiled OpenBIOS only (`PSXT_BIOS_STEMS` in
  `CMakeLists.txt`). Never add a step, option or release path that needs an original PlayStation BIOS image.
- Toolchain: PSXRecomp's Windows toolchain (`cmake-clang-v1`, clang, CMake, Ninja), with
  `PSXRECOMP_TOOLCHAIN_DIR` pointing at the folder that holds `bin\cmake.exe`. The local copy is in
  `work/deps/toolchain`.
- Long-running commands write a timestamped log; give the user a command to follow it.

## Documentation

`docs/PROG.md` (current progress), `docs/progress/` (handoff, monthly history), `docs/project/` (plan, legal),
`docs/reference/` (reverse-engineering evidence), `docs/plans/<subsystem>/`, `docs/guides/` (these rules and
other guides). The repository root holds only `README.md`, `LICENSE` and the files git and PSXRecomp require there. Never leave a document
loose in `docs/`. Read and write docs as UTF-8. When a file moves, update every link to it.

## Commits

Review the staged files before each commit: no proprietary or generated content, no stray artifacts. Commit messages
describe the change; no tool or assistant attribution lines.
