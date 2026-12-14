import subprocess, numpy as np, sys
def frames(p, w, h):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w).astype(np.int16)
p=sys.argv[1]
import subprocess as _sp
_W,_H=map(int,_sp.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2])
w,h=(108,192) if _H>_W else (192,108)
F=frames(p,w,h)
def chg(a,b): return (np.abs(F[a]-F[b])>40).mean()
hits=[]
for i in range(1,len(F)-4):
    for L in (1,2,3):                     # face changes for L frames, then comes back
        if i+L>=len(F): break
        jump=chg(i-1,i); back=chg(i-1,i+L)
        if jump>0.06 and back<jump*0.35:
            hits.append((round(i/30,2),L,round(jump*100,1))); break
# merge nearby
out=[]
for t,L,j in hits:
    if not out or t-out[-1][0]>0.5: out.append((t,L,j))
print(len(out), out[:40])
