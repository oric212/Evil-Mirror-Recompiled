# Implementation plan

## Goal

A native Windows port of *Hugo: The Evil Mirror* (USA, SLUS-01559) that plays exactly like the original, built
from the player's own disc image. The game's R3000A code is recompiled ahead of time to C++; a small layer of native
services and targeted hardware emulation stands in for the PlayStation. The working rules are in
[AGENTS.md](../../AGENTS.md).

## Why recompilation is practical here

- The PS1 has one main CPU (R3000A, no FPU) and 2 MB of RAM; the program is 675,840 bytes.
- The PC release is the same engine with C++ class names, which speeds up naming the PS1 program's systems.
- The reference for comparisons is DuckStation, which can save the full machine state at any moment.

## Phases

### Phase 0: research (current)

1. **Disc tool** (`tools/disc/`): read `.cue`/`.bin` (MODE2/2352 and MODE1/2352), list and extract ISO 9660
   files, validate the disc against recorded hashes of the USA image. Tests.
2. **Archive tool** (`tools/archive/`): walk `HUGO5.CD` chunk by chunk, report types and sizes, export pictures,
   sounds and text tables to `work/` for inspection. Tests on the header format.
3. **Program survey:** load `SLUS_015.59` in Ghidra, identify the PsyQ library functions (signature matching), the
   BIOS calls, the CD and controller paths, and whether the `.CDS` files or the archive carry code (overlays).
4. **Reference setup:** DuckStation with the USA disc; record how to capture RAM and VRAM at chosen frames.

### Phase 1: recompiler

The tool that turns `SLUS_015.59` (and any overlays) into C++. Choose between adapting an existing PS1 recompiler
and writing a small one after the program survey. Requirements: function discovery, jump tables, delay slots, GTE
instructions (COP2), load delays where the game depends on them, an interpreter bridge with logging.

### Phase 2: boot

Runtime with RAM, scratchpad, BIOS calls as native services, root counters, interrupts and DMA. Goal: the program
reaches its main loop and its first CD reads match DuckStation.

### Phase 3: picture, films and sound

GPU (GP0/GP1) rendered on the PC's graphics card, MDEC films, SPU and XA audio. Goal: logos, the intro film and
the title screen match DuckStation.

### Phase 4: the whole game

Controllers, memory card, every world. Then the player-facing program, settings and enhancements.

## Current next step

Phase 0, item 1: the disc tool.
