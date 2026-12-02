#!/usr/bin/env python3
"""Measure how a person/object moves inside a region of a video, second by second.

usage: measure_motion.py video.mp4 --roi x,y,w,h [--head x,y,w,h] [--fps 10] [--start 0] [--end 15] --out prefix

Writes  prefix.json   (per sample: t, dx, dy = cumulative shift of the region in % of frame,
                       resid = internal motion (pose change) after removing the shift,
                       head_resid = same for the head box if given)
        prefix.png    (curves)
        prefix_sheet.jpg (crops of the region every 1/fps s, with time stamps)
ROI in pixels of the source video. Pick it so it holds the whole person in every frame.
"""
import argparse, json, cv2, numpy as np
from PIL import Image, ImageDraw


def box(s):
    return [int(v) for v in s.split(',')]


def read(video, fps, start, end):
    cap = cv2.VideoCapture(video)
    vf = cap.get(cv2.CAP_PROP_FPS) or 30
    step = max(1, round(vf / fps))
    i, out = 0, []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        t = i / vf
        if t >= start and (end is None or t <= end) and i % step == 0:
            out.append((t - start, f))
        i += 1
    return out


def track(frames, roi):
    x, y, w, h = roi
    g = [cv2.cvtColor(f[y:y + h, x:x + w], cv2.COLOR_BGR2GRAY).astype(np.float32) for _, f in frames]
    win = cv2.createHanningWindow((w, h), cv2.CV_32F)
    res = []
    for k in range(len(g)):
        if k == 0:
            res.append((0.0, 0.0, 0.0))
            continue
        # position: shift against the FIRST frame (no drift from summing tiny steps)
        (cx, cy), _ = cv2.phaseCorrelate(g[0], g[k], win)
        # pose motion: change against the previous frame after removing the step shift
        a, b = g[k - 1], g[k]
        (dx, dy), _ = cv2.phaseCorrelate(a, b, win)
        M = np.float32([[1, 0, -dx], [0, 1, -dy]])
        bb = cv2.warpAffine(b, M, (w, h))
        m = max(4, min(w, h) // 20)
        r = float(np.abs(a - bb)[m:-m, m:-m].mean())
        res.append((cx, cy, r))
    return res


def plot(data, keys, path, W=1400, H=500):
    img = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(img)
    T = data[-1]['t'] or 1
    cols = {'dx': (220, 60, 60), 'dy': (60, 60, 220), 'resid': (30, 150, 30), 'head_resid': (200, 120, 0)}
    for s in range(int(T) + 1):
        X = 50 + s / T * (W - 70); d.line([(X, 20), (X, H - 30)], fill=(230, 230, 230)); d.text((X - 4, H - 25), str(s), fill='black')
    for ki, k in enumerate(keys):
        v = np.array([p.get(k, 0) for p in data], float)
        lo, hi = v.min(), v.max(); rng = (hi - lo) or 1
        pts = [(50 + p['t'] / T * (W - 70), H - 40 - (val - lo) / rng * (H - 80)) for p, val in zip(data, v)]
        d.line(pts, fill=cols.get(k, (0, 0, 0)), width=2)
        d.text((60 + ki * 260, 5), f'{k}: {lo:.2f}..{hi:.2f}', fill=cols.get(k, (0, 0, 0)))
    img.save(path)


def sheet(frames, roi, path, cols=20):
    x, y, w, h = roi
    tw = 100; th = int(h * tw / w)
    n = len(frames); rows = (n + cols - 1) // cols
    img = Image.new('RGB', (cols * tw, rows * (th + 14)), 'white'); d = ImageDraw.Draw(img)
    for k, (t, f) in enumerate(frames):
        c = cv2.cvtColor(cv2.resize(f[y:y + h, x:x + w], (tw, th)), cv2.COLOR_BGR2RGB)
        X, Y = (k % cols) * tw, (k // cols) * (th + 14)
        img.paste(Image.fromarray(c), (X, Y + 14)); d.text((X + 2, Y), f'{t:.1f}', fill='black')
    img.save(path, quality=88)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('--roi', required=True); ap.add_argument('--head')
    ap.add_argument('--fps', type=float, default=10); ap.add_argument('--start', type=float, default=0)
    ap.add_argument('--end', type=float); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    fr = read(a.video, a.fps, a.start, a.end)
    H, W = fr[0][1].shape[:2]
    body = track(fr, box(a.roi))
    head = track(fr, box(a.head)) if a.head else None
    data = []
    for k, (t, _) in enumerate(fr):
        p = dict(t=round(t, 3), dx=round(body[k][0] / W * 100, 3), dy=round(body[k][1] / H * 100, 3), resid=round(body[k][2], 2))
        if head: p['head_resid'] = round(head[k][2], 2)
        data.append(p)
    json.dump(dict(video=a.video, roi=box(a.roi), head=box(a.head) if a.head else None, fps=a.fps, start=a.start,
                   frame=[W, H], samples=data), open(a.out + '.json', 'w'), indent=1)
    plot(data, ['dx', 'dy', 'resid'] + (['head_resid'] if head else []), a.out + '.png')
    sheet(fr, box(a.roi), a.out + '_sheet.jpg')
    # short text timeline: per second, mean internal motion and shift range
    for s in range(int(data[-1]['t']) + 1):
        seg = [p for p in data if s <= p['t'] < s + 1]
        if not seg: continue
        print(f"{s:>2}-{s+1}s  shift dx {seg[0]['dx']:+.2f}->{seg[-1]['dx']:+.2f}%  dy {seg[0]['dy']:+.2f}->{seg[-1]['dy']:+.2f}%  "
              f"pose-motion {np.mean([p['resid'] for p in seg]):.1f}" + (f"  head {np.mean([p['head_resid'] for p in seg]):.1f}" if head else ''))


if __name__ == '__main__':
    main()
