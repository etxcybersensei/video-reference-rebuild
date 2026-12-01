#!/usr/bin/env python3
"""Tile a horizontal band (caption area) of consecutive frames at source rate (stdlib + FFmpeg).

Reads switch frames, entry pops/scales and fades that sparse sampling misses.

  python3 caption_band.py --video /abs/ref.mp4 --start-frame 3495 --frames 32 \
      --y 1290 --h 150 --out /abs/new/band.png

Tiles are row-major, 2 columns (frame start, start+1 | start+2, ...). A <out>.json lists the
frame index of every tile. Max 64 frames per call; refuses to overwrite.
"""
import argparse, json, subprocess, sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--start-frame", type=int, required=True)
    ap.add_argument("--frames", type=int, default=32)
    ap.add_argument("--y", type=int, required=True, help="band top in source pixels")
    ap.add_argument("--h", type=int, default=150)
    ap.add_argument("--scale", type=float, default=0.5)
    ap.add_argument("--cols", type=int, default=2)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out).resolve()
    if out.exists():
        sys.exit(f"refusing to overwrite {out}")
    if not 1 <= a.frames <= 64:
        sys.exit("frames must be 1..64")
    rows = -(-a.frames // a.cols)
    s, e = a.start_frame, a.start_frame + a.frames - 1
    vf = (f"select=between(n\\,{s}\\,{e}),crop=iw:{a.h}:0:{a.y},scale=trunc(iw*{a.scale}/2)*2:-2,"
          f"tile={a.cols}x{rows}")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(Path(a.video).resolve()), "-vf", vf, "-fps_mode", "vfr",
                    "-frames:v", "1", str(out)], check=True)
    tiles = [{"tile": i, "row": i // a.cols, "col": i % a.cols, "frame": s + i} for i in range(a.frames)]
    Path(str(out) + ".json").write_text(json.dumps({"video": a.video, "band": [a.y, a.h], "tiles": tiles}, indent=1))
    print(json.dumps({"sheet": str(out), "frames": [s, e]}))


if __name__ == "__main__":
    main()
