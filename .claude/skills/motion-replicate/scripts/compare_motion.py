#!/usr/bin/env python3
"""Compare our motion with the competitor's (output of measure_motion.py for both).

usage: compare_motion.py ref.json ours.json --out prefix [--max-lag 1.0]

Prints per second: competitor vs our pose-motion (resid) and shift, the best time offset (lag) and
correlation, and flags seconds where we move clearly more (invented motion) or less (frozen) than the
competitor. Writes prefix.png with both curves overlaid (solid = competitor, dashed = ours).
Verdict: OK only if correlation >= 0.6, |lag| <= 0.25 s and no flagged second.
"""
import argparse, json, numpy as np
from PIL import Image, ImageDraw


def load(p):
    d = json.load(open(p)); s = d['samples']
    return np.array([x['t'] for x in s]), {k: np.array([x[k] for x in s], float) for k in ('dx', 'dy', 'resid')}


def resample(t, v, T):
    return np.interp(T, t, v)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('ref'); ap.add_argument('ours'); ap.add_argument('--out', required=True)
    ap.add_argument('--max-lag', type=float, default=1.0)
    a = ap.parse_args()
    tr, R = load(a.ref); to, O = load(a.ours)
    end = min(tr[-1], to[-1]); T = np.arange(0, end, 0.1)
    r = resample(tr, R['resid'], T); o = resample(to, O['resid'], T)
    # normalise each by its own median (different resolutions / textures), keep the shape
    rn = r / (np.median(r) or 1); on = o / (np.median(o) or 1)
    best = (0, -2)
    for lag in np.arange(-a.max_lag, a.max_lag + 1e-9, 0.1):
        k = int(round(lag / 0.1))
        x, y = (rn[k:], on[:len(on) - k]) if k >= 0 else (rn[:k], on[-k:])
        if len(x) > 10 and x.std() > 0 and y.std() > 0:
            c = float(np.corrcoef(x, y)[0, 1])
            if c > best[1]: best = (lag, c)
    lag, corr = best
    flags = []
    print('sec   competitor  ours   shift-competitor(dx,dy %)  shift-ours')
    for s in range(int(end) + 1):
        m = (T >= s) & (T < s + 1)
        if not m.any(): continue
        rr, oo = rn[m].mean(), on[m].mean()
        fr = f"{np.interp(s, tr, R['dx']):+.2f},{np.interp(s, tr, R['dy']):+.2f}"
        fo = f"{np.interp(s, to, O['dx']):+.2f},{np.interp(s, to, O['dy']):+.2f}"
        note = ''
        if oo > rr * 1.8 and oo > 1.3: note = '  <-- WE MOVE MORE (invented motion?)'; flags.append(s)
        elif rr > oo * 1.8 and rr > 1.3: note = '  <-- WE ARE FROZEN (missing motion)'; flags.append(s)
        print(f'{s:>2}-{s+1}  {rr:9.2f}  {oo:6.2f}   {fr:>20}   {fo:>16}{note}')
    ok = corr >= 0.6 and abs(lag) <= 0.25 and not flags
    print(f'\nbest lag {lag:+.1f} s (positive = ours is EARLY → delay ours by lag), correlation {corr:.2f}, flagged seconds {flags}')
    print('VERDICT:', 'OK – motion matches' if ok else 'NOT 1:1 – fix (re-roll / retime / edit) before showing the user')
    # plot
    W, H = 1400, 420; img = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(img)
    hi = max(rn.max(), on.max()) or 1
    for s in range(int(end) + 1):
        X = 40 + s / end * (W - 60); d.line([(X, 20), (X, H - 30)], fill=(230, 230, 230)); d.text((X - 4, H - 22), str(s), fill='black')
    def pts(v): return [(40 + t / end * (W - 60), H - 40 - val / hi * (H - 80)) for t, val in zip(T, v)]
    d.line(pts(rn), fill=(30, 30, 30), width=2)
    P = pts(on)
    for i in range(0, len(P) - 1, 2): d.line([P[i], P[i + 1]], fill=(220, 60, 60), width=2)
    d.text((50, 4), f'black = competitor, red dashed = ours | lag {lag:+.1f}s corr {corr:.2f}', fill='black')
    img.save(a.out + '.png')


if __name__ == '__main__':
    main()
