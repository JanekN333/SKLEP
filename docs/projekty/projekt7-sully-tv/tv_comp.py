import cv2,numpy as np,subprocess,math
FPS=24; W,H=720,1280; S=W/480.0
# --- base clip, extended to 16 s (forward 0-8, then ping-pong of the still part 4.5-8)
cap=cv2.VideoCapture('s.mp4');B=[]
while True:
  ok,f=cap.read()
  if not ok:break
  B.append(cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4))
n=len(B); a=int(4.5*FPS)
seq=list(range(n)); 
while len(seq)<16*FPS:
  seq+=list(range(n-2,a,-1)); seq+=list(range(a+1,n))
seq=seq[:int(15.97*FPS)]
# --- TV source (user's clip), crop to 16:9
cap=cv2.VideoCapture('tv/tv_src.mp4');T=[]
while True:
  ok,f=cap.read()
  if not ok:break
  h,w=f.shape[:2]; cw=int(h*16/9); x0=(w-cw)//2
  T.append(f[:,x0:x0+cw])
q=np.load('quad_s.npy')*S  # TL,BL,BR,TR
c=q.mean(0); q=c+(q-c)*0.988
SW,SH=1280,720
M=cv2.getPerspectiveTransform(np.float32([[0,0],[0,SH],[SW,SH],[SW,0]]),q.astype(np.float32))
mask=cv2.warpPerspective(np.ones((SH,SW),np.float32),M,(W,H)); mask=cv2.GaussianBlur(mask,(3,3),0)[...,None]
# glass sheen (diagonal soft gradient) in screen space
yy,xx=np.mgrid[0:SH,0:SW].astype(np.float32)
sheen=np.clip(1-np.abs((xx/SW*0.8+yy/SH*0.5)-0.55)/0.18,0,1)**2*10
sheen=cv2.merge([sheen*0.9,sheen*0.95,sheen])
# room light falloff map (where TV light lands): strong near the TV, fading downward
dist=cv2.distanceTransform((mask[...,0]<0.5).astype(np.uint8),cv2.DIST_L2,5)
fall=np.exp(-dist/(160*S))[...,None].astype(np.float32)
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','comp_v.mp4'],stdin=subprocess.PIPE)
for k,bi in enumerate(seq):
  base=B[bi].astype(np.float32)
  t=T[min(k,len(T)-1)]
  s=cv2.resize(t,(420,236),interpolation=cv2.INTER_AREA)          # LCD softness at this viewing size
  s=cv2.resize(s,(SW,SH),interpolation=cv2.INTER_CUBIC).astype(np.float32)
  s=np.clip((s/255.0)**0.95*255*0.97+3,0,255)+sheen               # slight gamma, glass sheen
  warp=cv2.warpPerspective(s,M,(W,H),flags=cv2.INTER_LINEAR)
  comp=base*(1-mask)+warp*mask
  # TV light spill: average screen colour lights the wall / cabinet / child, follows the cartoon
  col=s.reshape(-1,3).mean(0); lum=col.mean()/255.0
  spill=fall*(col/255.0)[None,None,:]*38*(0.5+lum)
  glow=cv2.GaussianBlur(warp*mask,(0,0),18*S)*0.10
  comp=comp+(spill+glow)*(1-mask)
  out.stdin.write(np.clip(comp,0,255).astype(np.uint8).tobytes())
out.stdin.close();out.wait();print('frames',len(seq))
