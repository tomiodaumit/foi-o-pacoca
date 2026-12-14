import subprocess, numpy as np, glob, os, json
SRC='/tmp/bgz2/Background'; OUT='/home/claude/petwhatif/public/audio'
SR=44100
def load(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).copy()
def save(x,p):
    x=np.clip(x,-1,1).astype(np.float32)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',p],input=x.tobytes(),check=True)
def rms_db(x):
    # loudness proxy: rms of the louder half of 100 ms windows
    w=SR//10; n=len(x)//w
    r=np.sqrt((x[:n*w].reshape(n,w)**2).mean(1)+1e-12); r=np.sort(r)[n//2:]
    return 20*np.log10(np.sqrt((r**2).mean()))
def norm(x,target):
    g=10**((target-rms_db(x))/20); y=x*g
    pk=np.abs(y).max()
    if pk>0.95: y*=0.95/pk
    return y
def loopify(x,xf=1.5):
    n=int(xf*SR); a=x[:n]; b=x[-n:]; t=np.linspace(0,1,n)
    body=x[n:-n] if len(x)>3*n else x[n:]
    tail=b*np.cos(t*np.pi/2)+a*np.sin(t*np.pi/2)
    return np.concatenate([body,tail]) if len(x)>3*n else x
def trim(x,th=0.01,pad=0.03):
    idx=np.nonzero(np.abs(x)>th)[0]
    if len(idx)==0: return x
    a=max(0,idx[0]-int(pad*SR)); b=min(len(x),idx[-1]+int(0.25*SR))
    y=x[a:b]; f=int(0.08*SR); y[-f:]*=np.linspace(1,0,f); return y
rep={}
for p in sorted(glob.glob(SRC+'/*.mp3')):
    name=os.path.basename(p).split(' ')[0]; x=load(p)
    if name.startswith('amb_'):
        y=loopify(norm(x,-26)); save(y,f'{OUT}/amb/{name}.wav')
    elif name.startswith('music'):
        y=loopify(norm(x,-22),0.4); save(y,f'{OUT}/music/{name}.wav')
    else:
        y=norm(trim(x),-18); save(y,f'{OUT}/sfx/{name}.wav')
    rep[name]=(round(len(x)/SR,1),round(len(y)/SR,1))
print(json.dumps(rep))
