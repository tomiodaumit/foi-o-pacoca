import subprocess, numpy as np, sys
SR=44100
def load(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).copy()
def rms_db(x):
    w=SR//10; n=len(x)//w; r=np.sqrt((x[:n*w].reshape(n,w)**2).mean(1)+1e-12); r=np.sort(r)[n//2:]
    return 20*np.log10(np.sqrt((r**2).mean()))
for src,name in [('/mnt/user-data/uploads/ce6cbdb6-music_a.mp3','music_a'),('/mnt/user-data/uploads/f08c7871-music_b.mp3','music_b'),('/mnt/user-data/uploads/ac1be98c-music_c.mp3','music_c')]:
    x=load(src); g=10**((-22-rms_db(x))/20); y=x*g; pk=np.abs(y).max()
    if pk>0.95: y*=0.95/pk
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',f'public/audio/music/{name}.wav'],input=y.astype(np.float32).tobytes(),check=True)
    print(name, round(len(x)/SR,1),'s')
