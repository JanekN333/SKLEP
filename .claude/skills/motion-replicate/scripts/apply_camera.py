#!/usr/bin/env python3
"""Copy the competitor's handheld camera movement onto our clip (in edit, no AI).

usage: apply_camera.py ours.mp4 ref.json --out ours_cam.mp4 [--scale 1.0] [--zoom 1.03]

ref.json = measure_motion.py output for the competitor, measured on a STATIC part of the scene (wall, TV
frame, furniture), so dx/dy are the camera's drift, not the person's. Each frame of our clip is shifted by the
same % of frame at the same second, with a small zoom so no edge shows. Audio is copied.
"""
import argparse, json, subprocess, cv2, numpy as np


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('ref'); ap.add_argument('--out', required=True)
    ap.add_argument('--scale', type=float, default=1.0); ap.add_argument('--zoom', type=float, default=1.03)
    a = ap.parse_args()
    s = json.load(open(a.ref))['samples']
    t = np.array([x['t'] for x in s]); dx = np.array([x['dx'] for x in s]); dy = np.array([x['dy'] for x in s])
    cap = cv2.VideoCapture(a.video); fps = cap.get(cv2.CAP_PROP_FPS) or 24
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    tmp = a.out + '.v.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                          '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    i = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        tt = min(i / fps, t[-1])
        ox = np.interp(tt, t, dx) / 100 * W * a.scale; oy = np.interp(tt, t, dy) / 100 * H * a.scale
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, a.zoom); M[0, 2] += ox; M[1, 2] += oy
        p.stdin.write(cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).tobytes()); i += 1
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', a.video, '-map', '0:v', '-map', '1:a?', '-c', 'copy', a.out], check=True)
    print('->', a.out)


if __name__ == '__main__':
    main()
