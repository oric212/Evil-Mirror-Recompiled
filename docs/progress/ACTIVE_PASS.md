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
- **Run from `build/quick`** (`cd build\quick` first): the runtime writes `psx_last_run_report.json` and freeze
  reports into the current folder. `interp_detail` in the report lists every interpreted address.
- **Input scripts** (`--input-script FILE`): lines `<frame> BUTTONS` (`CROSS`, `START`, `UP`, ... joined by `+`),
  `<frame> NONE` releases; a press holds until the next line. Tap a button for about 6 frames. The script that
  reaches the first level presses Cross at frame 1,800 and every 150 frames after (`1800 CROSS`, `1806 NONE`,
  `1950 CROSS`, ...); kept locally as `work/input/menus1.txt`.
- **Beetle oracle** (automated reference), all outside the repository in `D:\ps1`:
  - `beetle-psx/`: Beetle PSX at `5759277b` with PSXRecomp's seven `docs/beetle_*.patch` hooks, built with the
    project toolchain: `mingw32-make platform=mingw_x86_64 STATIC_LINKING=1 HAVE_LIGHTREC=0 CC=clang CXX=clang++
    AR=llvm-ar`, then `mednafen_psx_libretro.dll` copied to `libmednafen_psx.a` (it is an archive). A junction
    `external/psxrecomp/beetle-psx` (ignored by the submodule) points at it; CMake looks there.
  - `beetle-build/psx-beetle.exe`: built by `D:\ps1\build_beetle.sh` (runtime configure with
    `-DPSX_RECOMP_UI=OFF -DPSX_DEBUG_TOOLS=ON -DPSXRECOMP_ALLOW_NO_BIOS=ON`, target `psx-beetle`).
  - `oracle/bios/`: PSXRecomp's OpenBIOS under `scph5500/5501/5502.bin` (Beetle picks by region and otherwise
    boots its own, different OpenBIOS), plus `dummy.cue`. Beetle's log must show SHA-1 `95419841...`.
  - Run headless from `D:\ps1\oracle` with the toolchain `bin` on `PATH`, `SDL_VIDEODRIVER=dummy` and
    `SDL_RENDER_DRIVER=software`: `psx-beetle.exe D:/ps1/oracle/bios/scph5501.bin --port 4382 --disc <cue>`.
    It runs paced at 59.94 Hz and starts with no memory cards.
  - `D:\ps1\drive_oracle.py SCRIPT OUT_DIR --until N --every 30 --offset 319` replays a port input script and
    saves screenshots named by port frame. `--offset 319`: the oracle's BIOS loads the game 319 frames later
    (frame 513 against the port's 194).
- **DuckStation** (checks by eye and by hand): portable build of 2026-12-12 in `D:\ps1\duckstation`, on the same
  OpenBIOS. Not configured yet.
- Logs go to `work/logs/` (ignored).

## Last run (2026-12-13)

6,000 frames, hidden window, input script above: OpenBIOS hands over at frame 194; language menu about frame
1,700; main menu, difficulty, film and loading; first level (ice slope) from about frame 3,100, with Hugo jumping on
each Cross. 99.979% of guest instructions native. Interpreted: OpenBIOS kernel code and six calls into two game
routines rewritten in RAM (0x800809B0, 0x80080B40). No overlay code ran. About 3 minutes per run.

Oracle run with the same script, `--offset 319` (`work/frames/oracle2`, sheet `work/frames/oracle2_vs_port_sheet.png`):
same path (logos, Hugo-Net, language and main menus, difficulty, film, level card, film, level). Landmarks counted
in port frames: first picture 450 / 570, yellow Hugo-Net screen 1,530 / 1,710, first level 3,030 / 3,270 (port /
oracle), so the oracle falls further behind with each load. No load-speed mod is enabled in the port.

Device-event traces (`PSX_DEVTRACE=1`, `devtrace_dump`) of the same run on both sides, port to frame 3,400
(`work/logs/devtrace-port.json`), oracle to the equivalent of 3,750 (`work/logs/devtrace-oracle.json`). The port
needs `PSX_DEBUG_SERVER=1` for its debug server (port 4370; its `ping` has no frame, so wait for a captured frame
file instead). Beetle stamps events with the cycle of their frame's start, so compare oracle timing per frame.
Steady reading matches exactly (2,389 sectors in about 1,090 frames on both). Acknowledgement to first sector of a
read: port at most 1 frame; oracle 13 reads of 20 to 38 frames (303 frames in all). PSXRecomp's `cdrom.c` waits one
1x sector period before the first sector whatever the distance; `setloc_seek_far` only affects SeekL/SeekP.
Reported upstream as [psxrecomp#1135](https://github.com/RetroPortingToolKit/psxrecomp/issues/1135) (2026-12-13).

RAM at the language menu (port frame 2,600 and oracle frame 3,300, no input; `work/logs/ram-*-lang.bin`): 10.9% of
the 2 MB differs. 256 KB of it is the GPU display list at 0x80186710 (packet headers on both sides, different
animation moment); the rest is counters (0x800B4450), a streamed-audio buffer (0x800B4C00), menu animation
(0x80169790), small kernel areas and the stack. The program image and the data loaded from disc match.

Level controls (`work/input/dirs1.txt`): Up walks forward, Left/Right turn, Down walks back, Cross jumps. With only
jumps Hugo stays at the start to frame 15,000; no overlay code ran (`overlay` addresses 0) and 99.989% of guest
instructions were native.

## Owner's first session (2026-12-13)

Played in `build/quick` for about 25,570 frames (replay `saves/replays/SLUS_01559-boot-20261213-173707Z.psxrpl`).
Reported frame and audio stutter. The log shows 289 audio underruns, about one every 1.3 s. Same 4,200-frame
script, no pacing: Debug 42.0 fps average, release 120.6 fps (about 125 in the level). So the developer build is too
slow to play; use `build/release`. On a 144 Hz monitor the launcher's VSync = VRR may also help (not changed).
The windowed build stalled about 20 s before frame 0 once (freeze dump at frame 0), then ran normally; not looked
into yet.

Art: `packaging/art/make_art.py` builds the icon (Hugo's face from `docs/images/logo.jpeg` in an orange tile), the
launcher mark, the window icon (`assets/psxrecomp.png`, which replaces the framework's) and the cover;
`packaging/art/launcher/assets/theme_game.ini` holds the violet launcher colours. All set in `title.toml`
(`icon`, `cover`, `launcher_art`). The launcher's layout belongs to recomp-ui; a game sets only colours and images.

## Pass of 2026-12-14

- **Framework branch.** `external/psxrecomp` is checked out on the local branch `perf/replay-disc-digest-native-hash`
  with two commits on top of the pinned upstream commit: the replay disc digest uses `psx_sha256_file`, and a
  `[controller] rumble_strength` setting (0..100) scales the host motors. Both are meant for upstream pull requests;
  this repository's submodule pointer stays at the upstream commit until they are merged. A plain
  `git submodule update` would drop them from the build.
- Changing recompiler sources rebuilds the OpenBIOS emitter in `external/psxrecomp/recompiler/build`; its
  `CMakeCache.txt` still held the pre-move path and had to be deleted once.
- Start-up measurement: run `build/release` with `--exit-at-frame 30` and time from the "thread scheduler" log line
  to exit. 2.72 s before, 1.65 s after. A small sampler (thread contexts at 1 kHz, symbolized with
  `llvm-symbolizer` against the developer build) found the stall; the toolchain's `lldb` cannot attach (missing DLL).
- `game.toml [controller]`: `deadzone = 9830` (30%, the stick's D-pad threshold per axis) and `rumble_strength = 50`.
  A per-player `pN_deadzone` saved by the launcher in `settings.toml` overrides the title value; the local
  `build/release/settings.toml` was set to 9830 to match.
- Replays from the developer build diverge at frame 60 in the release build, with or without these changes.

## Second pass of 2026-12-14: sweep and frame rate

- **Sweep tool**: `python tools/autotest/game_sweep.py [--worlds mobnuts,vikings,beavers] [--frames 9000] [--jobs 3]`
  runs `build/release` with a hidden window, no launcher and SDL's dummy audio driver, one folder per case under
  `work/autotest/` (memory cards, input script, captures, report), and writes `summary.tsv` (wall time, host
  VBlanks/s, game pictures/s while playing, native %, interpreted addresses kernel/text/overlay, overlay loads,
  freeze dumps) and a contact sheet per case. It resumes from the summary; `--again` reruns.
- **Release menu timeline** (scale 2, unpaced, deterministic): Cross every 60 frames from 2,100 to 2,520 takes the
  language (2,340), main menu (2,400), Easy (2,460) and skips the opening book (2,520); the world-select screen takes
  Right from 2,700 (each press moves one world, wrapping), then Cross, four Crosses 150 frames apart for the film and
  level card, and play starts 150 frames later. Normal and Hard need their own timeline (Down on the difficulty
  menu); the developer build's timeline differs.
- **Results** (9,000 frames, 3 jobs): Mobnuts 108 s, 90.0 VBlanks/s, 60.0 pictures/s; Vikings 113 s, 85.7, 60.0;
  Beavers 120 s, 80.7, 59.9; 99.992% native, 0 overlay loads, one freeze dump each at frame 1 (start-up pause).
  One job, Mobnuts: scale 2 91.3 VBlanks/s and 60.0 pictures/s, scale 1 132.4 and 44.5.
- **Picture rate** counts GP1(05h) writes that move the display start (`pictures=` in the frame report, framework).
  `PSX_GUEST_CYCLE_SCALE` overrides the title's scale for a run.
- **Framework branch** now also has `e9e18558` (pictures counter, `[video] fps_counter`, launcher "Show frame
  rate") and `df99f8d4` (small outlined readout at the top-left, unscaled, alpha-blended). Not seen by eye yet.
- Scene notes: the scene manager is at 0x8017F078, its table of 30 scene objects at 0x8017F150; swapping a table
  entry does not change the level.

## Third pass of 2026-12-14: lean launcher, in-game menu, supersampling

- **Owner's request**: a launcher with less text, fewer settings, Tab for the in-game menu, and supersampling.
- **Title switches** (`game.toml [launcher]`, new framework keys): `compact = true`, `disc_folder = "data"`,
  `menu_key = "Tab"`. The disc now comes from `data/` next to the executable (any `.cue`/`.chd`/`.iso`/`.img`/`.bin`
  that is this game's disc; first CUE by name wins). For local runs `build/release/data/` holds hard links to the
  files in `disc/` (no copy; ignored). `--disc` on the command line still wins.
- **Framework branches** (local, for upstream pull requests; the submodule pointers stay at upstream):
  `external/psxrecomp` `feat/lean-launcher-menu` (on top of the earlier branch) and `external/recomp-ui`
  `feat/compact-dashboard`. A plain `git submodule update` would drop them from the build.
  - recomp-ui: `GameInfo.compact_dashboard` and `GameInfo.disc_folder`. Compact hides the platform line, the
    "PLAYER 1" heading, the card file name, the disc detail table (shown again when the disc fails), the Mods button,
    and on Settings the System card, the PGXP page, the renderer/thread rows and every runtime row but eight
    (resolution, supersampling, smooth scaling, texture filtering, screen model, scanlines, frame rate, vibration).
    With a disc folder there is no Browse button; without a disc it says where to put it, opens the folder, and
    rescans every 2 s.
  - psxrecomp: the three `[launcher]` keys; `host_keymap_set_title_default` (Tab replaces Ctrl+L/F10 and drops the
    Tab fast-forward default); in-game menu rows Resolution (Native..8x, Match screen) and Supersampling (Off/2x/4x),
    live and saved; `video.supersample` becomes an Off/2x/4x choice beside Internal resolution (a player factor
    multiplies fixed scales, as before).
- Mods: unpacked package folders in `mods/installed/` load with their own defaults (the local films package does);
  there is no Mods page in the compact launcher to switch one off.
- **Checked on the release build (2026-12-14, screenshots in `work/frames/`)**: dashboard without the disc table,
  platform line, player heading, card file name or Mods button; disc found in `data/` ("Disc verified"); with
  `data/` missing, the sentence and "Open data folder" show and PLAY is disabled, and the disc is picked up about 3 s
  after the folder returns. Settings: General (Volume, Vibration), Display (window, fullscreen, VSync, preset,
  Internal resolution, Supersampling, CRT filter, Image filtering), Hotkeys; no PGXP tab. In game, Tab opens the
  menu (Display, Audio, Picture, Game) and closes it; Supersampling 2x was saved as `video.supersample = "2"`, and
  the next start logged "internal resolution 4x ... 8x requested" and "internal scale 8x". Not checked: the live
  scale change on screen (no log on that run), the compact General page's new Screen card ("Show frame rate"),
  framework unit tests (not built or run).

## Fourth pass of 2026-12-14: clearer resolution and supersampling

- **Owner's request**: Internal resolution and Supersampling were confusing; short descriptions, fewer resolutions.
- psxrecomp (`feat/lean-launcher-menu`): with `compact`, Internal resolution lists `native,2x,3x,4x,6x,8x,display`
  (labels Native ... Match screen, as the in-game menu); a saved value outside the list is appended so the row still
  shows it. The eight compact rows get one plain sentence each as their description; Screen model choices are
  capitalised; the in-game Resolution and Supersampling rows use the same wording.
- recomp-ui (`feat/compact-dashboard`): a compact launcher draws each row's description under its control.
- **Checked on the release build (2026-12-14, `work/frames/launcher-display-descriptions.jpg`,
  `launcher-resolution-choices.jpg`)**: seven choices in the list, descriptions under every Display row. Not
  checked: the capitalised Screen model labels on screen (built after the screenshots), framework unit tests.

## Fifth pass of 2026-12-14: Mods page in the compact launcher

- **Owner's request**: a mod menu in the launcher that toggles mods; the README to describe all changes.
- recomp-ui (`feat/compact-dashboard`): `RecompLauncherCModPackage.installed` (appended; the player installed the
  package, whether or not it is in use; `removable` is false for a package in use, so it cannot tell). The compact
  launcher shows the Mods button again; its page lists installed packages only, one card each (name, version,
  author, description, error), and one switch turns all of the package's listed features on or off. Bundled
  framework packages stay on Settings. Without installed mods it says where to put them.
- psxrecomp (`feat/lean-launcher-menu`): the mod provider sets `installed` for packages from `mods/installed`.
- **Checked on the release build (2026-12-14, `work/frames/launcher-mods-page.jpg`)**: the Mods button is on the
  dashboard, the page lists the one local package, and the switch turns it off and on again. Not checked: that the
  choice reaches the game on PLAY, the empty-folder message, framework unit tests.

## Next

The owner tries the lean launcher and the Tab menu (Picture: Resolution, Supersampling) and says what to cut or
keep. Then the owner looks at the frame-rate readout (top-left; turn it off on the launcher's General page, "Show frame rate", or with F) and checks the stick and vibration, then plays the first level and beyond in the **release** build, windowed (command below); the developer build
(`build/quick`, Debug) runs at 42 fps and stutters. PSXRecomp records a
Playable Replay into `saves/replays` in the repository folder (ignored) (quit normally to finish it) and `overlay_captures.json` beside
the exe if code streams from the disc. Then replay it headless with `--replay` and captures, compile any overlays,
and compare. Follow [psxrecomp#1135](https://github.com/RetroPortingToolKit/psxrecomp/issues/1135) (seek time). Listen to `work/audio/menus3.wav`.

```powershell
$env:Path = "D:\Cs\Cpp\Evil Mirror Recomplied\work\deps\toolchain\bin;$env:Path"
Set-Location "D:\Cs\Cpp\Evil Mirror Recomplied\build\release"
.\EvilMirrorRecompiled.exe
```
