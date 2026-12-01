#!/usr/bin/env python3
"""Source-vs-render pair sheet at matching frames (stdlib + FFmpeg).

Top row = source frames (source_start_frame + i), bottom row = candidate frames i.
Use it for an offset reconstruction window, where a renderer's own "--against" may align at 0 s.

  python3 pair_sheet.py --source /abs/ref.mp4 --source-start-frame 1890 \
      --candidate /abs/render.mp4 --frames 3,30,65,100 --width 270 --out /abs/new/pairs.jpg

Frame indices are decoded-frame indices (select=eq(n,N)), not rounded timestamps.
Writes <out> plus <out>.json (frame map, hashes of inputs). Refuses to overwrite.
"""
import argparse, hashlib, json, subprocess, sys, tempfile
from pathlib import Path


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def grab(video: Path, n: int, width: int, out: Path):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vf", f"select=eq(n\\,{n}),scale={width}:-2",
                    "-fps_mode", "vfr", "-frames:v", "1", str(out)], check=True)
    if not out.exists() or out.stat().st_size == 0:
        sys.exit(f"frame {n} not decoded from {video} (out of range?)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--source-start-frame", type=int, default=0)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--frames", required=True, help="comma-separated candidate frame indices")
    ap.add_argument("--width", type=int, default=270)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    src, cand, out = Path(a.source).resolve(), Path(a.candidate).resolve(), Path(a.out).resolve()
    if out.exists():
        sys.exit(f"refusing to overwrite {out}")
    frames = [int(x) for x in a.frames.split(",") if x.strip()]
    if not frames or len(frames) > 16:
        sys.exit("give 1-16 frames per sheet")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td); ins = []
        for i, f in enumerate(frames):
            s, c = td / f"s{i}.png", td / f"c{i}.png"
            grab(src, a.source_start_frame + f, a.width, s); grab(cand, f, a.width, c)
            ins += [s, c]
        n = len(frames); args = ["ffmpeg", "-v", "error"]
        for p in [td / f"s{i}.png" for i in range(n)] + [td / f"c{i}.png" for i in range(n)]:
            args += ["-i", str(p)]
        layout = "|".join([f"{'+'.join(['w0'] * i) or '0'}_0" for i in range(n)] + [f"{'+'.join(['w0'] * i) or '0'}_h0" for i in range(n)])
        args += ["-filter_complex", f"{''.join(f'[{k}:v]' for k in range(2 * n))}xstack=inputs={2 * n}:layout={layout}[v]", "-map", "[v]", "-frames:v", "1", str(out)]
        subprocess.run(args, check=True)
    meta = {"source": str(src), "source_sha256": sha(src), "candidate": str(cand), "candidate_sha256": sha(cand),
            "rows": ["source", "candidate"], "columns": [{"candidate_frame": f, "source_frame": a.source_start_frame + f} for f in frames]}
    Path(str(out) + ".json").write_text(json.dumps(meta, indent=1))
    print(json.dumps({"sheet": str(out), "columns": len(frames)}))


if __name__ == "__main__":
    main()
