import numpy as np, cv2, subprocess, sys, math, os
from PIL import Image
# usage: comp.py content.mp4 out_video.mp4
src_path, out_path = sys.argv[1], sys.argv[2]
FPS = 24
plate = cv2.cvtColor(np.asarray(Image.open('plate2.png').convert('RGB')), cv2.COLOR_RGB2BGR).astype(np.float32)
PH, PW = plate.shape[:2]
_g=(plate[:1300,:,1]>140)&(plate[:1300,:,2]<150)&(plate[:1300,:,0]<150)&(plate[:1300,:,1]>plate[:1300,:,2]+40)
plate[:1300][_g]=(18,18,18)
_q=np.load('quad.npy'); _x0,_y0=_q.min(0)-20; _x1,_y1=_q.max(0)+20
_r=plate[int(_y0):int(_y1), int(_x0):int(_x1)]
_gg=(_r[...,1]>_r[...,2]+18)&(_r[...,1]>_r[...,0]+18)
_r[_gg]=(22,22,22)
q = np.load('quad.npy').astype(np.float32)          # TL, BL, BR, TR
c = q.mean(0); q = c + (q - c) * 1.022
scr_center = q.mean(0)

cap = cv2.VideoCapture(src_path)
frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
N = len(frames)
H, W = frames[0].shape[:2]
cw = int(H * 1.16); x0 = (W - cw) // 2
SW, SH = 1100, 950   # working size of screen content (before warp)
M = cv2.getPerspectiveTransform(np.float32([[0, 0], [0, SH], [SW, SH], [SW, 0]]), q)
mask = cv2.warpPerspective(np.ones((SH, SW), np.float32), M, (PW, PH))
mask = cv2.GaussianBlur(mask, (3, 3), 0)[..., None]

# LED pixel grid (subtle), in screen space
yy, xx = np.mgrid[0:SH, 0:SW]
pitch = 5.0
GA=float(os.environ.get('GRID','0.14'))
grid = ((1-GA) + GA * (np.cos(2 * math.pi * xx / pitch) * 0.5 + 0.5) * (np.cos(2 * math.pi * yy / pitch) * 0.5 + 0.5)).astype(np.float32)[..., None]

def screen_look(f):
    s = f[:, x0:x0 + cw]
    PW_,PH_=[int(v) for v in os.environ.get('PANEL','300x260').split('x')]
    s = cv2.resize(s, (PW_, PH_), interpolation=cv2.INTER_AREA)          # LED panel resolution -> soft
    s = cv2.resize(s, (SW, SH), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    hsv = cv2.cvtColor(np.clip(s, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.18, 0, 255)
    s = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    s = np.clip(s * 1.12 + 14, 0, 255)                                  # emissive, a bit blown
    s = s * grid
    return s

rng = np.random.default_rng(7)
# smooth handheld shake: sum of sines
def shake(t):
    dx = 7 * math.sin(2 * math.pi * 0.7 * t + 0.3) + 4 * math.sin(2 * math.pi * 1.9 * t + 1.1) + 1.5 * math.sin(2 * math.pi * 5.3 * t)
    dy = 6 * math.sin(2 * math.pi * 0.55 * t + 2.0) + 3.5 * math.sin(2 * math.pi * 2.3 * t + 0.4) + 1.5 * math.sin(2 * math.pi * 6.1 * t + 1)
    rot = 0.35 * math.sin(2 * math.pi * 0.45 * t + 0.8)
    return dx, dy, rot

# base crop window (phone zoomed on the cube)
BX0, BY0, BW, BH = 334, 450, 852, 1515
import os
ZOOM_T0, ZOOM_T1, ZOOM_MAX = 0.0, float(os.environ.get('ZT1','9.5')), 1.75

out = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', out_path], stdin=subprocess.PIPE)
for i, f in enumerate(frames):
    t = i / FPS
    s = screen_look(f)
    warp = cv2.warpPerspective(s, M, (PW, PH), flags=cv2.INTER_LINEAR)
    comp = plate * (1 - mask) + warp * mask
    glow = cv2.GaussianBlur(warp * mask, (0, 0), 30)
    comp = np.clip(comp + glow * 0.14, 0, 255)
    # zoom factor
    if t < ZOOM_T0: z = 1.0
    elif t < ZOOM_T1:
        u = (t - ZOOM_T0) / (ZOOM_T1 - ZOOM_T0); u = u * u * (3 - 2 * u); z = 1 + (ZOOM_MAX - 1) * u
    else: z = ZOOM_MAX
    cw_, ch_ = BW / z, BH / z
    # centre: base window centre moves toward the screen centre while zooming
    bcx, bcy = BX0 + BW / 2, BY0 + BH / 2
    k = (z - 1) / (ZOOM_MAX - 1) if ZOOM_MAX > 1 else 0
    cx = bcx + (scr_center[0] - bcx) * k
    cy = bcy + (scr_center[1] + 40 - bcy) * k
    dx, dy, rot = 0.0, 0.0, 0.0  # no handheld shake (user)
    A = cv2.getRotationMatrix2D((cx, cy), rot, 1.0)
    A[0, 2] += dx; A[1, 2] += dy
    rotd = cv2.warpAffine(comp, A, (PW, PH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    xa, ya = int(round(cx - cw_ / 2)), int(round(cy - ch_ / 2))
    crop = rotd[ya:ya + int(ch_), xa:xa + int(cw_)]
    frame = cv2.resize(crop, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    # phone-like grain
    frame = np.clip(frame + rng.normal(0, 2.2, frame.shape), 0, 255).astype(np.uint8)
    out.stdin.write(frame.tobytes())
out.stdin.close(); out.wait()
print("frames", N)
