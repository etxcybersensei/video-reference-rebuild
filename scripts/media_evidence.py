#!/usr/bin/env python3
"""Bounded local frame/audio evidence. New output directories only; no media edits."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def binary(name):
    path = os.environ.get(name.upper() + '_BIN') or shutil.which(name)
    if not path:
        raise RuntimeError(f'{name} unavailable; set {name.upper()}_BIN or PATH')
    return path


def execute(argv, timeout=120):
    p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout)
    if p.returncode:
        raise RuntimeError(f'{Path(argv[0]).name} failed ({p.returncode}): {p.stderr[-1000:]}')
    return p


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def write_json(path, value):
    with path.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')
    if json.loads(path.read_text()) != value:
        raise RuntimeError(f'Persistence check failed: {path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--start', type=float, default=0)
    parser.add_argument('--duration', type=float, default=30)
    parser.add_argument('--samples', type=int, default=12)
    parser.add_argument('--audio', action='store_true', help='Measure window loudness/true peak, no audio export')
    a = parser.parse_args()
    if not (math.isfinite(a.start) and a.start >= 0 and
            math.isfinite(a.duration) and 0 < a.duration <= 120 and 1 <= a.samples <= 64):
        parser.error('Require finite start >= 0, duration (0,120], samples [1,64]')
    source = a.source.expanduser().resolve(strict=True)
    if not source.is_file():
        parser.error('source must be a regular local file')
    out = a.out.expanduser().absolute()
    if out.exists():
        parser.error('output exists; choose a new directory')
    probe = json.loads(execute([binary('ffprobe'), '-v', 'error', '-show_streams',
                                '-show_format', '-of', 'json', str(source)]).stdout)
    video = next((s for s in probe['streams'] if s['codec_type'] == 'video'), None)
    if not video:
        parser.error('no video stream')
    duration = float(video.get('duration') or probe['format'].get('duration', 0))
    if not math.isfinite(duration) or duration <= a.start:
        parser.error('cannot establish positive video duration after start')
    window = min(a.duration, duration - a.start)
    fps_raw = video.get('avg_frame_rate', '0/1')
    try:
        fps = float(Fraction(fps_raw))
    except (ValueError, ZeroDivisionError):
        fps = 0
    fingerprint = digest(source)
    out.mkdir(parents=True, exist_ok=False)
    write_json(out / 'probe.json', probe)
    frames = []
    ff = binary('ffmpeg')
    # Mid-bin sampling avoids asking for a nonexistent frame at the exact end.
    for i in range(a.samples):
        timestamp = a.start + window * (i + 0.5) / a.samples
        dest = out / f'frame-{i:03d}.png'
        execute([ff, '-nostdin', '-v', 'error', '-threads', '1', '-i', str(source),
                 '-ss', f'{timestamp:.9f}', '-map', f'0:{video["index"]}',
                 '-frames:v', '1', '-threads', '1', '-n', str(dest)])
        if not dest.is_file() or not dest.stat().st_size:
            raise RuntimeError(f'No frame decoded at {timestamp}')
        frames.append({'file': dest.name, 'requested_seconds': timestamp,
                       'timing': 'timestamp sample; not a proven source frame index'})
    cols = min(4, a.samples)
    rows = math.ceil(a.samples / cols)
    execute([ff, '-nostdin', '-v', 'error', '-threads', '1', '-framerate', '1',
             '-i', str(out / 'frame-%03d.png'), '-vf',
             f'scale=240:240:force_original_aspect_ratio=decrease,pad=240:240:(ow-iw)/2:(oh-ih)/2,tile={cols}x{rows}',
             '-frames:v', '1', '-threads', '1', '-n', str(out / 'contact-sheet.png')])
    # Scene scores are hints; no claim that they represent all shot boundaries.
    scenes = execute([ff, '-nostdin', '-v', 'info', '-threads', '1', '-ss', str(a.start),
                      '-i', str(source), '-t', str(window), '-map', f'0:{video["index"]}',
                      '-vf', "select='gt(scene,0.3)',showinfo", '-an', '-f', 'null', '-']).stderr
    candidates = [round(a.start + float(t), 9) for t in re.findall(r'pts_time:([\d.]+)', scenes)]
    audio = {'status': 'not-requested' if not a.audio else 'no-audio-stream'}
    if a.audio and any(s['codec_type'] == 'audio' for s in probe['streams']):
        result = execute([ff, '-nostdin', '-v', 'info', '-threads', '1', '-ss', str(a.start),
                          '-i', str(source), '-t', str(window), '-map', '0:a:0', '-vn',
                          '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json',
                          '-f', 'null', '-']).stderr
        matches = re.findall(r'\{\s*"input_i".*?\}', result, flags=re.S)
        if not matches:
            raise RuntimeError('Audio measurement returned no loudnorm JSON')
        # Output normalization is discarded. Only the input measurement is evidence.
        values = json.loads(matches[-1])
        audio = {'status': 'measured-first-stream-window',
                 'input': {k: v for k, v in values.items() if k.startswith('input_')},
                 'listened': False}
    after = digest(source)
    if after != fingerprint:
        raise RuntimeError('Source hash changed during evidence creation')
    report = {'schema': 1, 'source': str(source), 'sha256_before': fingerprint,
              'sha256_after': after, 'source_unchanged': True,
              'window': {'start_seconds': a.start, 'duration_seconds': window},
              'fps_reported': fps_raw, 'fps_numeric': fps,
              'vfr_status': 'unknown; inspect decoded PTS before exact-frame reconstruction',
              'frames': frames, 'scene_candidate_seconds': candidates,
              'scene_detection': 'threshold 0.3; incomplete hints, not an EDL', 'audio': audio,
              'fidelity_verdict': 'not-assessed'}
    write_json(out / 'evidence.json', report)
    print(json.dumps({'status': 'evidence-created', 'path': str(out),
                      'samples': len(frames), 'fidelity': 'not-assessed'}, indent=2))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as e:
        print(f'{type(e).__name__}: {e}', file=sys.stderr)
        sys.exit(1)
