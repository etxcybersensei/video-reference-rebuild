#!/usr/bin/env python3
"""Candidate hard cuts and shot-length statistics (stdlib + FFmpeg scdet).

  python3 cut_candidates.py /abs/ref.mp4 --threshold 8 --merge 0.25 --out /abs/new/cuts.json

Downscales to 270 px wide for speed. Output: cut times/frames, shot lengths, median/p10/p90.
These are CANDIDATES: whip-pans, dissolves and camera moves inside long takes are missed, so
the cut count is a lower bound. Confirm at source rate around every candidate before use.
"""
import argparse, json, re, statistics, subprocess, sys
from fractions import Fraction
from pathlib import Path


def probe(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate:format=duration",
                        "-of", "json", video], capture_output=True, text=True, check=True)
    j = json.loads(r.stdout)
    return Fraction(j["streams"][0]["r_frame_rate"]), float(j["format"]["duration"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--threshold", type=float, default=8.0)
    ap.add_argument("--merge", type=float, default=0.25, help="merge cuts closer than this (s)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out).resolve()
    if out.exists():
        sys.exit(f"refusing to overwrite {out}")
    fps, dur = probe(a.video)
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", a.video, "-vf", f"scale=270:-2,scdet=threshold={a.threshold}", "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    times = sorted(float(m.group(1)) for m in re.finditer(r"lavfi\.scd\.time:\s*([0-9.]+)", r.stderr))
    cuts = []
    for t in times:
        if not cuts or t - cuts[-1] >= a.merge:
            cuts.append(t)
    bounds = [0.0] + cuts + [dur]
    shots = [round(b - a_, 3) for a_, b in zip(bounds, bounds[1:]) if b - a_ > 0]
    q = statistics.quantiles(shots, n=10) if len(shots) >= 2 else [shots[0]] * 9
    res = {"video": a.video, "fps": str(fps), "duration_s": dur, "threshold": a.threshold, "merge_s": a.merge,
           "cuts": [{"t": round(t, 3), "frame": round(t * fps)} for t in cuts],
           "shots": len(shots), "median_s": round(statistics.median(shots), 2), "p10_s": round(q[0], 2), "p90_s": round(q[-1], 2),
           "note": "candidates only; transitions inside long takes are missed (lower bound)"}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1))
    print(json.dumps({k: res[k] for k in ("shots", "median_s", "p10_s", "p90_s")}))


if __name__ == "__main__":
    main()
