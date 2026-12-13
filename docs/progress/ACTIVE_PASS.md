# Active pass: handoff

## State

The project is being set up as a PSXRecomp title: `external/psxrecomp/` and `external/recomp-ui/` are submodules, and
`python external/psxrecomp/tools/title.py add` generates the title files and the game's code from the USA disc.

## Local setup

- Disc image: `rom/Hugo - The Evil Mirror (USA) (En,Es).cue` and its `.bin` (ignored).
- Toolchain: PSXRecomp's `cmake-clang-v1` 1.0.14 for Windows in `work/deps/toolchain` (ignored). Before building:

  ```powershell
  $env:PSXRECOMP_TOOLCHAIN_DIR = 'D:\Cs\Cpp\Evil Mirror Recomplied\work\deps\toolchain'
  $env:Path = "$env:PSXRECOMP_TOOLCHAIN_DIR\bin;$env:Path"
  ```

- `title.py add` copied the disc to the ignored `disc/` folder and generated the code into `build/generated/game`.
- Build: `python external/psxrecomp/tools/title.py build --project-root . --mode quick --disc "disc/Hugo - The Evil Mirror (USA) (En,Es).cue"`.
- **No retail BIOS, by the owner's decision (2026-12-13).** The port builds and runs on OpenBIOS only:
  `CMakeLists.txt` sets `PSXT_BIOS_STEMS` to `OpenBIOS`. PSXRecomp's default declares a second backend (SCPH-1001)
  that needs an original BIOS image at build time; that default is overridden here. Verified 2026-12-13:
  `title.py build --mode release` builds without any BIOS image ("BIOS backends linked: OpenBIOS"), and the release
  executable boots to the language menu (2,000 frames in 19 s). PSXRecomp's release packager
  (`package_title_release.py`) still forces both backends; releases need that solved upstream or by a supported
  option first.
- **Submodules live in `external/`** (`CMakeLists.txt` sets `PSXRECOMP_ROOT` and `RECOMP_UI_ROOT`). The build
  follows them; verified 2026-12-13 (same boot run as before the move). The release packager still assumes the
  root paths in two places: it records no recomp-ui commit, and `--reuse-build` reads the `psxrecomp` gitlink at
  the root. Raise both upstream together with the BIOS-backend option. After moving, delete `build/*/CMakeCache.txt`
  once: the old paths are cached.
- Run with captures (paths must be absolute; the game runs from `build/quick`; the toolchain's `bin` must be on
  `PATH` for its DLLs):

  ```powershell
  build\quick\EvilMirrorRecompiled.exe --hidden-window --no-launcher --disc "<abs>\disc\Hugo - The Evil Mirror (USA) (En,Es).cue" --memcard-dir "<abs>\work\memcards-test" --capture-out "<abs>\work\frames\run" --capture-every 60 --capture-wav "<abs>\work\audio\run.wav" --exit-at-frame 600
  ```

  `--headless` writes no captures (they start with the window).
- Logs go to `work/logs/` (ignored).

## Last run (2026-12-13)

3,600 frames, hidden window: OpenBIOS hands over to the game at frame 194; logos, ITE Media film, Hugo-Net clip,
title screen, then the language menu (English/Spanish) from about frame 1,700. 99.968% of guest instructions
native, 0.032% interpreted. 600 frames take about 42 s, 3,600 about 93 s.

## Next

Phase 1: drive the menus with `--input-script`, reach the first level, set up DuckStation.
