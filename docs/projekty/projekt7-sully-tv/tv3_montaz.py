import cv2, numpy as np, subprocess, sys
# realistic TV insert into the Seedance clip (sd.mp4); TV picture = user's own footage (tv/tv_src.mp4)
mode = sys.argv[1] if len(sys.argv) > 1 else 'full'
FPS, W, H = 24, 720, 1280
cap = cv2.VideoCapture('sd.mp4'); BASE = []
while True:
    ok, f = cap.read()
    if not ok: break
    BASE.append(f)
N = len(BASE); sw, sh = BASE[0].shape[1], BASE[0].shape[0]
S = np.float32([W / sw, H / sh])
Q = np.load('quad_sd.npy').astype(np.float32)                     # TL, TR, BR, BL? -> stored as [minsum, mindiff, maxsum, maxdiff]
# order to TL, BL, BR, TR
Q = np.stack([Q[:, 0], Q[:, 1], Q[:, 2], Q[:, 3]], 1)
# temporal smoothing of the corners (5-frame Gaussian) so the picture is glued to the TV, no jitter
k = np.array([1, 4, 6, 4, 1], np.float32); k /= k.sum()
Qs = np.stack([np.convolve(np.pad(Q[:, c, a], 2, mode='edge'), k, 'valid') for c in range(4) for a in range(2)], 1).reshape(N, 4, 2)
Qs = Qs * S
c_ = Qs.mean(1, keepdims=True); Qs = c_ + (Qs - c_) * 0.985        # keep the thin bezel visible

capT = cv2.VideoCapture('tv/tv_src.mp4'); TV = []
while True:
    ok, f = capT.read()
    if not ok: break
    TV.append(f)

SW, SH = 1280, 720
sy, sx = np.mgrid[0:SH, 0:SW].astype(np.float32)
nx, ny = (sx - SW / 2) / (SW / 2), (sy - SH / 2) / (SH / 2)
vign = (1 - 0.12 * (nx ** 2 + ny ** 2))[..., None]                  # LCD brightness falloff to the edges
bleed = (np.exp(-((1 - np.abs(nx)) * 18)) + np.exp(-((1 - np.abs(ny)) * 18)))[..., None] * 14  # backlight bleed at the edges
sheen = (np.clip(1 - np.abs((sx / SW * 0.75 + sy / SH * 0.4) - 0.48) / 0.22, 0, 1) ** 2 * 7)[..., None]
moire = (1 + 0.012 * np.sin(sx * 0.9 + sy * 0.35))[..., None]      # very faint phone-on-screen moire
rng = np.random.default_rng(5)

def screen(i):
    t = TV[min(i, len(TV) - 1)]
    h, w = t.shape[:2]; nh = int(SW * h / w)                         # 2.17:1 film in a 16:9 TV -> black bars
    can = np.zeros((SH, SW, 3), np.uint8); y0 = (SH - nh) // 2
    can[y0:y0 + nh] = cv2.resize(t, (SW, nh), interpolation=cv2.INTER_AREA)
    s = cv2.resize(cv2.resize(can, (640, 360), interpolation=cv2.INTER_AREA), (SW, SH), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    lum = s.mean(2, keepdims=True); s = lum + (s - lum) * 0.92       # phone-recorded TV: slightly less saturated
    s = s * np.float32([1.05, 1.0, 0.93])                            # slight cool cast
    s = 14 + s * (255 - 14) / 255                                    # raised black level (LCD blacks are dark grey, bars too)
    s = np.clip(255 * (s / 255) ** 0.88 * 1.06, 0, 255)               # bright panel in a dim room, highlights clip
    s = s * vign * moire + bleed + sheen
    s = s + cv2.GaussianBlur(np.clip(s - 210, 0, 255), (0, 0), 5) * 0.6   # bloom of bright areas
    return np.clip(s, 0, 255)

def frame(i):
    base = cv2.resize(BASE[i], (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    q = Qs[i]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [0, SH], [SW, SH], [SW, 0]]), q.astype(np.float32))
    sc = screen(i)
    tw = cv2.warpPerspective(sc, M, (W, H), flags=cv2.INTER_LINEAR)
    mk = cv2.warpPerspective(np.ones((SH, SW), np.float32), M, (W, H)); mk = cv2.GaussianBlur(mk, (3, 3), 0)[..., None]
    # faint reflection of the room on the glass: the original dark screen keeps 8% of its own highlights
    refl = np.clip(base - 25, 0, 255) * 0.08
    out = base * (1 - mk) + (tw + refl) * mk
    # light from the screen onto the stone wall, mantel and the child (colour + brightness follow the picture)
    col = sc.reshape(-1, 3).mean(0) / 255.0; lum = col.mean()
    dist = cv2.distanceTransform((mk[..., 0] < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
    fall = np.exp(-dist / 120)[..., None]
    out = out + (1 - mk) * fall * col[None, None, :] * 34 * (0.4 + lum)
    out = out + cv2.GaussianBlur(tw * mk, (0, 0), 14) * 0.07 * (1 - mk)
    out = out + rng.normal(0, 1.4, out.shape)                        # same grain over everything
    return np.clip(out, 0, 255).astype(np.uint8)

if mode == 'test':
    for i in map(int, sys.argv[2:]): cv2.imwrite(f'tv3_test_{i}.png', frame(i))
else:
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', 'tv3_v.mp4'], stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print('frames', N)
