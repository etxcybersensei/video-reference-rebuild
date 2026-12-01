#!/usr/bin/env python3
"""Compare aligned decoded reference/candidate frames. Scores are not fidelity percentages."""
import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess


def probe(path, ffprobe):
    p = subprocess.run([ffprobe, '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(path)],
                       capture_output=True, text=True, check=True, timeout=30)
    return json.loads(p.stdout)


def frame_count(path, stream, ffprobe):
    reported = stream.get('nb_frames')
    if reported and str(reported).isdigit():
        return int(reported)
    result = subprocess.run(
        [ffprobe, '-v', 'error', '-select_streams', 'v:0', '-count_frames',
         '-show_entries', 'stream=nb_read_frames', '-of', 'json', str(path)],
        capture_output=True, text=True, check=True, timeout=180)
    decoded = json.loads(result.stdout)['streams'][0].get('nb_read_frames')
    if not decoded or not str(decoded).isdigit():
        raise ValueError('Cannot verify video frame count')
    return int(decoded)


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''):
            h.update(b)
    return h.hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--candidate', type=Path, required=True)
    p.add_argument('--source-start-frame', type=int, required=True)
    p.add_argument('--frames', type=int, required=True)
    p.add_argument('--size', required=True, help='Explicit common metric canvas WIDTHxHEIGHT')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--reused-reference-regions', default='unknown',
                   help='Required disclosure: none, named regions, or unknown; scores may be inflated by copied pixels')
    a = p.parse_args()
    if a.source_start_frame < 0 or not 0 < a.frames <= 900:
        p.error('Require start >=0 and 1..900 comparison frames')
    m = re.fullmatch(r'(\d+)x(\d+)', a.size)
    if not m or any(int(v) <= 0 or int(v) % 2 for v in m.groups()):
        p.error('Size must have positive even dimensions')
    ff = os.environ.get('FFMPEG_BIN') or shutil.which('ffmpeg')
    fp = os.environ.get('FFPROBE_BIN') or shutil.which('ffprobe')
    if not ff or not fp:
        p.error('FFmpeg/FFprobe required')
    source = a.source.resolve(strict=True)
    candidate = a.candidate.resolve(strict=True)
    a.out = a.out.resolve()
    if a.out.exists():
        p.error('Output exists; choose a fresh comparison directory')
    src = probe(source, fp)
    can = probe(candidate, fp)
    sv = next(s for s in src['streams'] if s['codec_type'] == 'video')
    cv = next(s for s in can['streams'] if s['codec_type'] == 'video')
    sfps, cfps = Fraction(sv['avg_frame_rate']), Fraction(cv['avg_frame_rate'])
    if sfps <= 0 or cfps <= 0:
        p.error('Positive reported frame rates required')
    if sfps != cfps:
        p.error('Different reported frame rates; supply explicit frame mapping in a separate workflow')
    source_frames = frame_count(source, sv, fp)
    candidate_frames = frame_count(candidate, cv, fp)
    if source_frames < a.source_start_frame + a.frames:
        p.error('Requested range exceeds reported source frame count')
    if candidate_frames < a.frames:
        p.error('Candidate contains fewer reported frames than requested')
    a.out.mkdir(parents=True, exist_ok=False)
    source_sha = digest(source)
    commands, summaries = [], {}
    w, h = m.groups()
    for metric in ('ssim', 'psnr'):
        stats = a.out / f'{metric}-frames.log'
        filt = (f'[0:v]trim=start_frame={a.source_start_frame}:end_frame={a.source_start_frame+a.frames},'
                f'setpts=PTS-STARTPTS,scale={w}:{h}:flags=bicubic,setsar=1,format=yuv420p[ref];'
                f'[1:v]trim=start_frame=0:end_frame={a.frames},setpts=PTS-STARTPTS,'
                f'scale={w}:{h}:flags=bicubic,setsar=1,format=yuv420p[test];'
                f'[ref][test]{metric}=stats_file={stats.name}:shortest=1:repeatlast=0')
        cmd = [ff, '-nostdin', '-v', 'info', '-threads', '1', '-i', str(source),
               '-threads', '1', '-i', str(candidate), '-filter_complex_threads', '1',
               '-filter_complex', filt, '-an', '-f', 'null', '-']
        r = subprocess.run(cmd, cwd=a.out, capture_output=True, text=True, timeout=180, check=True)
        (a.out / f'{metric}-stderr.log').write_text(r.stderr)
        count = len(stats.read_text().splitlines())
        if count != a.frames:
            raise RuntimeError(f'{metric}: compared {count} frames, requested {a.frames}')
        pattern = r'All:([\d.]+)' if metric == 'ssim' else r'average:([\d.inf]+)'
        match = re.findall(pattern, r.stderr)
        if not match:
            raise RuntimeError(f'No {metric} summary')
        value = match[-1]
        summaries[metric] = {'mean': value if value == 'inf' else float(value), 'compared_frames': count}
        commands.append(cmd)
    result = {
        'schema': 1, 'source': str(source), 'candidate': str(candidate),
        'source_sha256_before': source_sha, 'source_sha256_after': digest(source),
        'candidate_sha256': digest(candidate),
        'identical_source_candidate_bytes': source_sha == digest(candidate),
        'mapping': {'source_start_frame': a.source_start_frame, 'candidate_start_frame': 0,
                    'frames': a.frames, 'reported_fps': str(sfps), 'vfr_verified': False},
        'preprocessing': {'canvas': [int(w), int(h)], 'scale': 'bicubic', 'pixel_format': 'yuv420p',
                          'sar': '1:1', 'time_base': 'PTS rebased separately to zero',
                          'color': 'decoded values; no explicit colour-space normalization'},
        'verified_frame_counts': {'source': source_frames, 'candidate': candidate_frames},
        'source_canvas': [sv['width'], sv['height']], 'candidate_canvas': [cv['width'], cv['height']],
        'scores': summaries, 'reused_reference_regions': a.reused_reference_regions,
        'limitations': ['SSIM/PSNR are image error metrics, not percent duplicated or semantic/creative-quality scores',
                        'Reused reference pixels may inflate image similarity; editability must be judged separately',
                        'Reported same average FPS does not prove constant-frame-rate PTS; inspect source timing for exact claims',
                        'Audio is not assessed by this script'],
        'commands': commands
    }
    if result['source_sha256_after'] != source_sha:
        raise RuntimeError('Source changed during comparison')
    path = a.out / 'metrics.json'
    path.write_text(json.dumps(result, indent=2) + '\n')
    assert json.loads(path.read_text()) == result
    print(json.dumps(result['scores'], indent=2))


if __name__ == '__main__':
    main()
