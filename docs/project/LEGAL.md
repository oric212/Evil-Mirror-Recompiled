# Game content and dependency licenses

No proprietary game content belongs in this repository: disc images, retail executables, pictures, music, voices,
films, text or other extracted assets, from the PlayStation disc or from the PC release. Players provide their own
game files locally.

- Local game content: ignored `rom/` or `game_data/`.
- Generated code: the ignored `build/` tree (PSXRecomp writes it to `build/generated/`).
- Analysis output: ignored `research/` or `work/`.

`assets/logo.jpeg` is the project's own logo, made by the project's author.

## Framework and dependencies

| Component | How it is used | License |
| --- | --- | --- |
| [PSXRecomp](https://github.com/RetroPortingToolKit/psxrecomp) by Matthew Stanley and the Retro Porting Toolkit team | `psxrecomp/` submodule, pinned: recompiler, runtime, launcher, packaging | PolyForm Noncommercial 1.0.0, with the additional permissions in its `PERMISSIONS.md` (free access; donations and advertising allowed) |
| [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui) | `recomp-ui/` submodule, pinned: the launcher's interface | See its repository |
| [OpenBIOS](https://github.com/grumpycoders/pcsx-redux) by the PCSX-Redux authors | Bundled with PSXRecomp, recompiled as the console's BIOS; the only BIOS the port uses (no retail BIOS image is needed to build or play) | MIT |
| PSXRecomp's own third-party components (SDL3, libchdr, json11 and others) | Through PSXRecomp | Listed in `psxrecomp/THIRD_PARTY_ATTRIBUTION.md` |

Releases built with PSXRecomp must be free to download and play, and must ship the notices PSXRecomp's packaging
collects (`licenses/`), its `PERMISSIONS.md` statement and the OpenBIOS MIT notice.

**Open question (2026-12-13):** this repository is licensed GPL-3.0, but a build links PSXRecomp, which is licensed
PolyForm Noncommercial. The two licenses cannot both cover one program. Existing PSXRecomp game projects use
PolyForm Noncommercial for their own files. The owner decides this repository's license before the first release.

Review staged files before every commit; the ignore rules help but do not replace the review.
