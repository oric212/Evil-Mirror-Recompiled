#!/usr/bin/env python3
"""Run the game many times without anyone playing, silently, and summarise each run.

Each case boots the disc, goes through the menus with a generated input script (language, New Game, Easy,
a world on the world-select screen), skips the films with Cross and then plays the level with a fixed pattern of
walking, turning and jumping. The game runs hidden and unpaced, with SDL's dummy audio driver, so nothing is heard.

Per case it keeps, in <out>/<case>/: the input script, the log, the run report, pictures every --every frames and a
contact sheet, and adds a line to <out>/summary.tsv:

  case, world, difficulty, frames reached, how the run ended, wall seconds, host VBlanks per second,
  game pictures per second while playing, native share, interpreted addresses (kernel/program/overlay),
  overlay loads, freeze dumps.

Usage (repository root):
  python tools/autotest/game_sweep.py [--build build/release] [--worlds 0,1,2] [--frames 9000] [--jobs 3]
                                      [--out work/autotest]
  python tools/autotest/game_sweep.py --case boot --frames 2400

An interrupted sweep resumes: cases already in the summary are skipped unless --again is given.
"""
import argparse
import glob
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DISC = os.path.join(ROOT, 'disc', 'Hugo - The Evil Mirror (USA) (En,Es).cue')
EXE = 'EvilMirrorRecompiled.exe'
WORLDS = ['mobnuts', 'vikings', 'beavers']        # order on the world-select screen, Right moves on
DIFFICULTIES = ['easy']                         # Normal and Hard need their own menu timeline (not measured)
COLUMNS = ['case', 'world', 'difficulty', 'frames', 'end', 'wall_s', 'host_vblank_fps', 'game_fps_play',
           'native_pct', 'interp_addrs', 'overlay_loads', 'freeze_dumps']

# Menu timeline of the USA disc on OpenBIOS, release build with [timing] guest_cycle_scale = 2 (port frames, measured
# 2026-12-14). Cross also skips the logo and opening films, so later screens move with the presses: a Cross every 60
# frames from 2,100 to 2,520 is taken by the language menu at 2,340, the main menu at 2,400, the difficulty menu at
# 2,460 (Easy, the top line) and skips the opening book at 2,520; the world-select screen takes Right from 2,700.
# A different build or clock scale can shift this: check the pictures (world-select and the world's film).
CROSSES = range(2100, 2521, 60)
SELECT_AT = 2700


def tap(lines, frame, buttons, hold=8):
    lines.append(f'{frame} {buttons}')
    lines.append(f'{frame + hold} NONE')


def menu_script(world):
    lines = []
    for f in CROSSES:
        tap(lines, f, 'CROSS')
    f = SELECT_AT
    for _ in range(world):
        tap(lines, f, 'RIGHT'); f += 60
    f += 30
    tap(lines, f, 'CROSS')                       # picks the world
    for _ in range(4):                           # skips the world's film and level card
        f += 150
        tap(lines, f, 'CROSS')
    return lines, f + 150


def play_script(start, end, seed):
    """Walk forward most of the time; turn now and then; jump often; walk back sometimes."""
    rnd = random.Random(seed)
    lines, f = [], start
    while f < end:
        kind = rnd.random()
        length = rnd.randint(40, 160)
        base = 'UP' if kind < 0.7 else ('UP+LEFT' if kind < 0.8 else ('UP+RIGHT' if kind < 0.9 else 'DOWN'))
        lines.append(f'{f} {base}')
        g = f + rnd.randint(10, 30)
        while g < f + length - 8:
            lines.append(f'{g} {base}+CROSS')
            lines.append(f'{g + 6} {base}')
            g += rnd.randint(25, 60)
        f += length
    lines.append(f'{f} NONE')
    return lines


def build_cases(args):
    if args.case:
        return args.case
    cases = []
    for w in args.worlds:
        cases.append(f'{WORLDS[w]}-easy')
    return cases


def case_script(case, frames, seed):
    if case == 'boot':
        return ['# boot to the language menu, no input'], 0
    world, diff = case.split('-')
    lines, play_from = menu_script(WORLDS.index(world))
    return lines + play_script(play_from, frames, seed), play_from


def parse_frame_report(log_text, play_from):
    """Host VBlanks per second over the run and game pictures per second from play_from on."""
    rows = []
    for m in re.finditer(r'psxrecomp: frames=(\d+) elapsed_ms=(\d+) .*?pictures=(\d+)', log_text):
        rows.append(tuple(int(x) for x in m.groups()))
    if len(rows) < 2:
        return '', ''
    host = (rows[-1][0] - rows[0][0]) * 1000.0 / max(1, rows[-1][1] - rows[0][1])
    play = [r for r in rows if r[0] >= play_from]
    game = ''
    if len(play) >= 2 and play[-1][0] > play[0][0]:
        game = '%.1f' % ((play[-1][2] - play[0][2]) * 60.0 / (play[-1][0] - play[0][0]))
    return '%.1f' % host, game


def contact_sheet(frames_dir, out_png):
    try:
        from PIL import Image
    except ImportError:
        return
    files = sorted(glob.glob(os.path.join(frames_dir, '*.png')))
    if not files:
        return
    ims = [Image.open(f).convert('RGB').resize((200, 150)) for f in files]
    cols = 8
    sheet = Image.new('RGB', (200 * cols, 150 * ((len(ims) + cols - 1) // cols)))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * 200, (i // cols) * 150))
    sheet.save(out_png)


def run_case(case, args):
    cdir = os.path.join(args.out, case)
    shutil.rmtree(cdir, ignore_errors=True)
    os.makedirs(cdir)
    lines, play_from = case_script(case, args.frames, args.seed)
    script = os.path.join(cdir, 'input.txt')
    open(script, 'w').write('\n'.join(lines) + '\n')
    build = os.path.abspath(args.build)
    env = dict(os.environ, SDL_AUDIO_DRIVER='dummy', SDL_AUDIODRIVER='dummy', PSX_FRAME_REPORT_MS='1000')
    env['PATH'] = os.path.join(ROOT, 'work', 'deps', 'toolchain', 'bin') + os.pathsep + env.get('PATH', '')
    cmd = [os.path.join(build, EXE), '--hidden-window', '--no-launcher', '--disc', DISC,
           '--memcard-dir', os.path.join(cdir, 'memcards'), '--input-script', script,
           '--capture-out', os.path.join(cdir, 'frames'), '--capture-every', str(args.every),
           '--exit-at-frame', str(args.frames)]
    t0 = time.time()
    with open(os.path.join(cdir, 'run.log'), 'w') as log:
        try:
            p = subprocess.run(cmd, cwd=cdir, env=env, stdout=log, stderr=subprocess.STDOUT,
                               timeout=args.timeout)
            code = p.returncode
        except subprocess.TimeoutExpired:
            code = 'timeout'
    wall = time.time() - t0
    text = open(os.path.join(cdir, 'run.log'), errors='replace').read()
    report = {}
    rp = os.path.join(cdir, 'psx_last_run_report.json')
    if os.path.exists(rp):
        try:
            report = json.load(open(rp))
        except ValueError:
            pass
    host_fps, game_fps = parse_frame_report(text, play_from + 300)
    native = report.get('native_share', {}).get('native_percent', '')
    places = report.get('interp_detail', {}).get('per_address', {}).get('by_place', {})
    interp = '/'.join(str(places.get(k, {}).get('addresses', '?')) for k in ('kernel', 'text', 'overlay'))
    loads = report.get('overlay_loader', {}).get('loads', '')
    dumps = len(glob.glob(os.path.join(cdir, 'psx_freeze_dump_*.json')))
    end = report.get('exit_origin', '') or f'exit {code}'
    if code not in (0, 'timeout') and end in ('', 'capture-complete'):
        end = f'exit {code}'
    if code == 'timeout':
        end = 'timeout'
    contact_sheet(os.path.join(cdir, 'frames'), os.path.join(args.out, case + '.png'))
    world, diff = (case.split('-') + [''])[:2] if case != 'boot' else ('', '')
    row = [case, world, diff, str(report.get('frame', '')), end, '%.0f' % wall, host_fps, game_fps,
           '%.3f' % native if native != '' else '', str(interp), str(loads), str(dumps)]
    print('\t'.join(row), flush=True)
    return row


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--build', default=os.path.join(ROOT, 'build', 'release'))
    ap.add_argument('--out', default=os.path.join(ROOT, 'work', 'autotest'))
    ap.add_argument('--worlds', default='0,1,2', type=lambda s: [int(x) for x in s.split(',')])
    ap.add_argument('--case', action='append', help='a case name: boot or <world>-<difficulty>')
    ap.add_argument('--frames', type=int, default=9000)
    ap.add_argument('--every', type=int, default=300, help='frames between pictures')
    ap.add_argument('--seed', type=int, default=1, help='seed of the play pattern')
    ap.add_argument('--jobs', type=int, default=3)
    ap.add_argument('--timeout', type=int, default=1800, help='seconds per case')
    ap.add_argument('--again', action='store_true')
    args = ap.parse_args()
    args.out = os.path.abspath(args.out)
    os.makedirs(args.out, exist_ok=True)
    summary = os.path.join(args.out, 'summary.tsv')
    done = set()
    if os.path.exists(summary) and not args.again:
        done = {l.split('\t')[0] for l in open(summary) if l.strip() and not l.startswith('case\t')}
    else:
        open(summary, 'w').write('\t'.join(COLUMNS) + '\n')
    cases = [c for c in build_cases(args) if c not in done]
    print('\t'.join(COLUMNS))
    with ThreadPoolExecutor(max_workers=max(1, min(args.jobs, 6))) as pool:
        for row in pool.map(lambda c: run_case(c, args), cases):
            with open(summary, 'a') as f:
                f.write('\t'.join(row) + '\n')


if __name__ == '__main__':
    sys.exit(main())
