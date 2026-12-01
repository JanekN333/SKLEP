import cv2,numpy as np,subprocess
cap=cv2.VideoCapture('k.mp4');F=[]
while True:
  ok,f=cap.read()
  if not ok:break
  F.append(f.astype(np.float32))
fi=lambda t:round(t*24)
segs=[(0.10,1.60),(1.95,3.45),(1.95,3.45),(3.70,5.75)]
X=5  # crossfade frames at junction 1 and 2
out=[]
for k,(a,b) in enumerate(segs):
  fr=[F[i] for i in range(fi(a),fi(b))]
  if out and k<3:
    for j in range(X):
      w=(j+1)/(X+1); out[-X+j]=out[-X+j]*(1-w)+fr[j]*w
    fr=fr[X:]
  out+=fr
print('frames',len(out),len(out)/24)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','716x1284','-r','24','-i','-','-vf','scale=720:1291,crop=720:1280','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE)
for f in out: p.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
# timeline map for audio
t=0;starts=[]
for k,(a,b) in enumerate(segs):
  starts.append(t); t+= (b-a) - (X/24 if 0<k<3 else 0)
print('seg out starts',[round(s,3) for s in starts])
