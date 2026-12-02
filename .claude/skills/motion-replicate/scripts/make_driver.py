#!/usr/bin/env python3
"""Build the driving (reference-motion) clip for motion transfer from the competitor's reel.

usage: make_driver.py reel.mp4 --keep x,y,w,h [--start 0] [--end 15] [--fps 24] [--pad 40] --out drive.mp4

Everything outside the KEEP box (the moving person + a margin) is filled with a flat dark colour, so the
model copies only the person's motion and never the competitor's background, TV picture, captions or logos.
No audio. Keeps the original frame size and aspect ratio (match it to our start frame's aspect).
"""
import argparse, subprocess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('--keep', required=True)
    ap.add_argument('--start', type=float, default=0); ap.add_argument('--end', type=float)
    ap.add_argument('--fps', type=int, default=24); ap.add_argument('--pad', type=int, default=40)
    ap.add_argument('--color', default='0x1a1612'); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    x, y, w, h = [int(v) for v in a.keep.split(',')]
    x, y, w, h = max(0, x - a.pad), max(0, y - a.pad), w + 2 * a.pad, h + 2 * a.pad
    # four boxes around the keep area
    c = a.color
    vf = (f"drawbox=x=0:y=0:w=iw:h={y}:color={c}@1:t=fill,"
          f"drawbox=x=0:y={y + h}:w=iw:h=ih:color={c}@1:t=fill,"
          f"drawbox=x=0:y={y}:w={x}:h={h}:color={c}@1:t=fill,"
          f"drawbox=x={x + w}:y={y}:w=iw:h={h}:color={c}@1:t=fill,fps={a.fps}")
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(a.start), '-i', a.video]
    if a.end is not None: cmd += ['-t', str(a.end - a.start)]
    cmd += ['-vf', vf, '-an', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', a.out]
    subprocess.run(cmd, check=True)
    print('driver ->', a.out)


if __name__ == '__main__':
    main()
