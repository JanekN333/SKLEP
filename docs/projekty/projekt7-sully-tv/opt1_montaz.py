import cv2, numpy as np, subprocess, sys, os, math
# usage: opt1.py test <frame>   |  opt1.py full
mode = sys.argv[1]
FPS = 24
B = cv2.imread('f1.png').astype(np.float32)               # 1536x2752 approved frame B
BH, BW = B.shape[:2]
rng = np.random.default_rng(3)

# ---------- clean plate: remove B's child, fill (will be covered by the new child) ----------
bm = cv2.imread('B_childmask.png', 0)
bm = np.where(bm > 60, 255, 0).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats((bm > 100).astype(np.uint8))
k = 1 + np.argmax(st[1:, 4]); bm = np.where(lab == k, 255, 0).astype(np.uint8)
ys, xs = np.nonzero(bm); Bbox = (xs.min(), xs.max(), ys.min(), ys.max())
inp = cv2.dilate(bm, np.ones((15, 15), np.uint8))
fill = cv2.inpaint(B.astype(np.uint8), inp, 15, cv2.INPAINT_NS).astype(np.float32)
# give the filled rug back its texture: high-frequency detail copied from the rug next to the hole
hp = B - cv2.GaussianBlur(B, (0, 0), 6)
tex = np.roll(hp, 560, axis=1)
rug = (np.arange(BH)[:, None, None] > 1745).astype(np.float32)   # texture only on the rug, not on the wooden floor
fill = fill + tex * (inp[..., None] > 0) * rug
plate = np.where(inp[..., None] > 0, fill, B)

# ---------- child transform mc -> B (fixed, from frame 0) ----------
m0 = cv2.imread('masks/0000.png', 0)
ys, xs = np.nonzero(m0 > 128); Mbox = (xs.min(), xs.max(), ys.min(), ys.max())
s = (Bbox[3] - Bbox[2]) / (Mbox[3] - Mbox[2]) * 1.04
cxB = (Bbox[0] + Bbox[1]) / 2; cxM = (Mbox[0] + Mbox[1]) / 2
A = np.float32([[s, 0, cxB - s * cxM], [0, s, Bbox[3] - s * Mbox[3]]])

cap = cv2.VideoCapture('mc.mp4'); MC = []
while True:
    ok, f = cap.read()
    if not ok: break
    MC.append(f)
N = len(MC)

# colour match child: mc child (frame0) -> B child stats in Lab
def lab_stats(img, m):
    l = cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)[m > 128]
    return l.mean(0), l.std(0) + 1e-3
mu_m, sd_m = lab_stats(MC[0], m0); mu_b, sd_b = lab_stats(B, bm)

def colour(img):
    l = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    l = (l - mu_m) / sd_m * (0.6 * sd_b + 0.4 * sd_m) + (0.7 * mu_b + 0.3 * mu_m)
    return cv2.cvtColor(np.clip(l, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)

# ---------- fire: mc fireplace interior -> B fireplace interior ----------
qM = np.float32([[88, 210], [88, 688], [488, 688], [488, 210]])
qF = np.float32([[764, 1154], [764, 1446], [1066, 1446], [1066, 1154]])
HF = cv2.getPerspectiveTransform(qM, qF)
fmask = np.zeros((BH, BW), np.float32); cv2.fillConvexPoly(fmask, qF.astype(np.int32), 1)
fmask = cv2.GaussianBlur(cv2.erode(fmask, np.ones((9, 9))), (0, 0), 4)[..., None]
fire_lum = np.array([cv2.cvtColor(f[210:688, 88:488], cv2.COLOR_BGR2GRAY).mean() for f in MC]); fire_lum /= fire_lum.mean()
yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
firelight = np.exp(-(((xx - 915) / 700) ** 2 + ((yy - 1500) / 900) ** 2))[..., None]

# ---------- candles: natural random flicker ----------
flames = [(59, 1634), (219, 1654), (201, 1665)]
def smooth_noise(n, rate):
    k = np.cumsum(rng.normal(0, 1, n)); k = k - np.convolve(k, np.ones(int(FPS / rate)) / int(FPS / rate), 'same')
    return k / (np.abs(k).max() + 1e-6)
cand = [0.10 * smooth_noise(N, 6) + 0.05 * rng.normal(0, 1, N) for _ in flames]
cglow = [np.exp(-(((xx - x) / 70) ** 2 + ((yy - y) / 90) ** 2))[..., None] for x, y in flames]

# ---------- TV: user's footage, letterboxed 16:9, screen look ----------
qT = np.load('quad_B.npy')                                    # TL, BL, BR, TR
SW, SH = 1280, 720
HT = cv2.getPerspectiveTransform(np.float32([[0, 0], [0, SH], [SW, SH], [SW, 0]]), qT)
tmask = cv2.GaussianBlur(cv2.warpPerspective(np.ones((SH, SW), np.float32), HT, (BW, BH)), (3, 3), 0)[..., None]
capT = cv2.VideoCapture('tv/tv_src.mp4'); TV = []
while True:
    ok, f = capT.read()
    if not ok: break
    TV.append(f)
sy, sx = np.mgrid[0:SH, 0:SW].astype(np.float32)
vign = (1 - 0.18 * (((sx - SW / 2) / (SW / 2)) ** 2 + ((sy - SH / 2) / (SH / 2)) ** 2))[..., None]
sheen = (np.clip(1 - np.abs((sx / SW * 0.7 + sy / SH * 0.45) - 0.5) / 0.2, 0, 1) ** 2 * 9)[..., None]
dist = cv2.distanceTransform((tmask[..., 0] < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
tvfall = np.exp(-dist / 260)[..., None].astype(np.float32)

def screen(i):
    t = TV[min(i, len(TV) - 1)]
    h, w = t.shape[:2]; nh = int(SW * h / w)                  # 2.17:1 into 16:9 -> black bars
    can = np.zeros((SH, SW, 3), np.uint8); y0 = (SH - nh) // 2
    can[y0:y0 + nh] = cv2.resize(t, (SW, nh), interpolation=cv2.INTER_AREA)
    s_ = cv2.resize(cv2.resize(can, (480, 270), interpolation=cv2.INTER_AREA), (SW, SH), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    s_ = s_ * np.float32([1.04, 1.0, 0.94])                   # phone-recorded TV: slight cool cast
    s_ = np.clip((s_ / 255) ** 0.9 * 255 * 1.05 + 6, 0, 255) * vign + sheen
    bloom = cv2.GaussianBlur(np.clip(s_ - 200, 0, 255), (0, 0), 6) * 0.5
    return np.clip(s_ + bloom, 0, 255)

CHILD_DELAY = int(os.environ.get('CD','19'))
def frame(i):
    f = MC[i].astype(np.float32)
    ci = max(0, i - CHILD_DELAY)
    # fire
    fw = cv2.warpPerspective(f, HF, (BW, BH))
    out = plate * (1 - fmask) + fw * fmask
    out = out * (1 + 0.07 * (fire_lum[i] - 1) * 3 * firelight)
    # candles
    for k_, g in enumerate(cglow):
        out = out * (1 + cand[k_][i] * 0.6 * g) + g * 25 * cand[k_][i]
    # TV
    sc = screen(i)
    tw = cv2.warpPerspective(sc, HT, (BW, BH))
    out = out * (1 - tmask) + tw * tmask
    col = sc.reshape(-1, 3).mean(0)
    out = out + (1 - tmask) * tvfall * (col / 255.0)[None, None, :] * 45
    out = out + cv2.GaussianBlur(tw * tmask, (0, 0), 25) * 0.08
    # child
    mm = cv2.imread(f'masks/{ci:04d}.png', 0).astype(np.float32)
    nb = [cv2.imread(f'masks/{j:04d}.png', 0).astype(np.float32) for j in (max(0, ci - 1), min(N - 1, ci + 1)) if os.path.exists(f'masks/{j:04d}.png')]
    mm = (mm * 2 + sum(nb)) / (2 + len(nb)) / 255.0               # temporal smoothing of the matte
    keep = (mm > 0.5).astype(np.uint8)
    n_, lab_, st_, _ = cv2.connectedComponentsWithStats(keep)
    if n_ > 1:
        kk = 1 + np.argmax(st_[1:, 4]); keep = (lab_ == kk).astype(np.uint8)
    keep = cv2.dilate(cv2.erode(keep, np.ones((5, 5), np.uint8)), np.ones((3, 3), np.uint8))
    fr = MC[ci]; hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
    hearth = ((hsv[..., 0] < 22) & (hsv[..., 1] > 120) & (hsv[..., 2] > 170)).astype(np.uint8)   # bright orange hearth/fire light
    hearth[:, :] = hearth * (np.arange(fr.shape[0])[:, None] < 860)                        # only around the head (body may be warm-lit)
    mm = mm * keep * (1 - hearth)
    cw = cv2.warpAffine(colour(MC[ci]), A, (BW, BH), flags=cv2.INTER_LINEAR)
    ma = cv2.warpAffine(mm, A, (BW, BH), flags=cv2.INTER_LINEAR)
    ma = cv2.GaussianBlur(cv2.erode(ma, np.ones((3, 3))), (0, 0), 1.0)[..., None]
    # contact shadow under the child
    shp = np.zeros((BH, BW), np.float32)
    cv2.ellipse(shp, (int(cxB), int(Bbox[3] - 10)), (int((Bbox[1] - Bbox[0]) * 0.55), 45), 0, 0, 360, 1, -1)
    shp = cv2.GaussianBlur(shp, (0, 0), 25)[..., None]
    out = out * (1 - 0.45 * shp * (1 - ma))
    out = out * (1 - ma) + cw * (1 + 0.05 * (fire_lum[i] - 1) * 3) * ma
    out = np.clip(out + rng.normal(0, 1.6, out.shape), 0, 255)
    o = cv2.resize(out, (720, 1290), interpolation=cv2.INTER_AREA)[5:1285]
    return o.astype(np.uint8)

if mode == 'test':
    i = int(sys.argv[2]); cv2.imwrite(f'opt1_test_{i}.png', frame(i))
else:
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '720x1280', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', 'opt1_v.mp4'], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(frame(i).tobytes())
        if i % 48 == 0: print(i, flush=True)
    p.stdin.close(); p.wait(); print('done', N)
