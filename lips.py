"""Per-frame loudness envelope (30 fps) for lip sync -> merges into src/lipsync.json"""
import json, sys, subprocess, numpy as np
FPS=30; SR=16000
def env(path):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    hop=SR//FPS; n=len(x)//hop+1
    r=np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)) if len(x[i*hop:(i+1)*hop]) else 0 for i in range(n)])
    return r
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='cmp':
        L=json.load(open('src/lipsync.json')); a=np.array(L['n08']); r=env('public/audio/vet/n08.wav')
        m=min(len(a),len(r)); 
        for norm in ['max','p98','p95']:
            q={'max':r.max(),'p98':np.percentile(r,98),'p95':np.percentile(r,95)}[norm]
            b=np.clip(r/q,0,1)[:m]; print(norm,len(a),len(r),np.abs(b-a[:m]).mean(), np.corrcoef(b,a[:m])[0,1])
        print(a[100:120].round(2)); print((r/r.max())[100:120].round(2))
    if mode=='add':
        L=json.load(open('src/lipsync.json'))
        for p in sys.argv[2:]:
            k=p.split('/')[-1].rsplit('.',1)[0]; r=env(p)
            L[k]=[round(float(v),3) for v in np.clip(r/np.percentile(r,95),0,1)]
        json.dump(L,open('src/lipsync.json','w')); print('ok',len(L))
