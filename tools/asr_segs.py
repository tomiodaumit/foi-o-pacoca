import re,subprocess,json,sys
from pocketsphinx import Decoder
g=sys.argv[1]; p=f'work/db/raw/{g}.mp3'; SR=16000
raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
err=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','silencedetect=noise=-40dB:d=0.22','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',err)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',err)]
dur=len(raw)/2/SR
pauses=[(s,e) for s,e in zip(st,en) if s>0.05 and e<dur-0.05]
b=[0]+[(s+e)/2 for s,e in pauses]+[dur]
d=Decoder(samprate=SR); segs=[]
for i,(a,c) in enumerate(zip(b[:-1],b[1:])):
    seg=raw[int(a*SR)*2:int(c*SR)*2]; d.start_utt(); d.process_raw(seg,full_utt=True); d.end_utt(); h=d.hyp()
    segs.append({'a':a,'b':c,'gap':(pauses[i-1][1]-pauses[i-1][0]) if i>0 else 0,'h':h.hypstr if h else ''})
json.dump(segs,open(f'work/db/{g}_segs.json','w')); print(len(segs))
