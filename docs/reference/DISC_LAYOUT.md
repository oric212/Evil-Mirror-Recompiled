# Disc layout

What is on the disc and in the game's data archive. Numbers and descriptions only; no game content. Measured
2026-12-13 with a throwaway ISO 9660 reader on the user's local images. PSXRecomp's own disc tools
(`external/psxrecomp/tools/inspect_disc_inventory.py`, `prepare_disc.py`) cover disc reading for the build; this page is the
map for research into the game's data.

## The PlayStation disc (USA, SLUS-01559)

One data track, `MODE2/2352`, 673,753,920 bytes (286,460 sectors). Volume ID `HUGOEVILMIRROR`, system ID
`PLAYSTATION`.

`SYSTEM.CNF`: `BOOT = cdrom:\SLUS_015.59;1`, `TCB = 4`, `EVENT = 10`, `STACK = 801FFFF0`.

| File | Size (bytes) | Contents |
| --- | ---: | --- |
| `SLUS_015.59` | 675,840 | The game's program (PS-X EXE). |
| `HUGO5.CD` | 26,032,128 | The main data archive (below). |
| `MAFIOSO.CDS`, `ROMER.CDS`, `VIKINGE.CDS`, `SCHEAD.CDS`, `SPEJL.CDS`, `MENU.CDS`, `SELECT.CDS` | 2.0 MB to 6.0 MB each | Per-world and menu data, one per world or screen. Format not examined yet. |
| `HUGOLINE.STR`, `HUGONET.STR`, `ITEMEDIA.STR` | 2.0 MB to 5.7 MB | Films (logos, hotline). |
| `LANG00/`, `LANG01/`, `LANG02/` | 19 films each, about 160 MB per folder | The story films (intro, outro, each world's intro, outro and defeat scenes) once per language. Which language each folder holds is not verified. |
| `DUMMY.DAT` | 50,368,320 | Padding. |

## The `HUGO5.CD` archive

The archive is a sequence of chunks aligned to 2,048 bytes (one CD sector). There is no table of contents and there
are no file names: the program finds chunks by position. Unused space is filled with the word `DEADBEEF`.

Each chunk starts with a header:

| Offset | Size | Field (observed) |
| ---: | ---: | --- |
| 0 | 4 | Magic `MDIC` |
| 4 | 4 | Header length (0x10 or 0x18 seen) |
| 8 | 4 | Payload size |
| 12 | 4 | Chunk type |
| 16 | 8 | Type-specific values (for pictures: position and dimensions) |

Chunk counts on the USA disc: 2,369 in total; type 1: 121, type 2: 1,559, type 4: 121, type 5: 568.

| Type | Meaning (observed) |
| ---: | --- |
| 1 | Group header, one per resource group (121 groups). |
| 2 | Picture data. |
| 4 | Text tables: the menu strings, null-separated, one table per language. The USA disc holds English and Spanish. |
| 5 | Sounds (PlayStation ADPCM on the PS1). |

Community notes on the format: a QuickBMS script on ZenHAX (thread "Hugo: The Evil Mirror 'Hugo5.cd' archive with
'MDIC' markers inside", 2022) splits the archive along the same headers.

## The PC release (reverse-engineering reference)

The game was also released for Windows by the same developer (ITE Media). It is the same engine and the same archive
format, which makes it a useful reference: its program `HUGO5.EXE` is x86 with C++ class names (RTTI) for the
engine's systems (`CMoviePlayer`, `CMenuText`, `C2DFont`, `CD3DTexture`, `CDirectSoundSample` and others).

- `HUGO5.CD`: 49,295,360 bytes; type 1: 121, type 2: 1,110, type 4: 121, type 5: 505. Type 5 chunks hold ordinary
  RIFF WAV files (mostly 11,025 Hz mono), which confirms type 5 as sounds.
- The PC build keeps the PS1 menu strings (memory card messages included) in its type 4 tables.
- Films are Bink (`.BIK`, 640x296, 25 fps) and match the PS1 `.STR` films one to one
  (`INTRO` = `INTRO`, `RATINTRO` = `MOBNUTSINTRO`, `HUGOD00..02` = `HUGODIE1..3`, and so on).
- Music is on audio CD tracks on PC and in XA audio on the PS1.
- Graphics through Direct3D 7, input through DirectInput, sound through DirectSound.

Nothing from the PC release enters the repository.
