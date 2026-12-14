import json,re,sys,difflib
g=sys.argv[1]; ids=json.load(open(f'work/db/{g}_cuts.json'))['ids']
T=json.load(open('src/text_doorbell.json')); segs=json.load(open(f'work/db/{g}_segs.json'))
W=lambda s:re.findall(r"[a-z']+",s.lower().replace('…',' '))
H=[W(s['h']) for s in segs]; L=[W(T[k]) for k in ids]
n=len(segs); m=len(ids)
from functools import lru_cache
import math
cache={}
def score(i,j,k):  # segs i..j-1 as line k
    key=(i,j,k)
    if key in cache: return cache[key]
    h=sum(H[i:j],[]); t=L[k]
    sm=difflib.SequenceMatcher(None,h,t,autojunk=False); mt=sum(b.size for b in sm.get_matching_blocks())
    v=2*mt-len(h)-len(t)
    cache[key]=v; return v
NEG=-1e9
best=[[NEG]*(n+1) for _ in range(m+1)]; bp=[[0]*(n+1) for _ in range(m+1)]
best[0][0]=0
for k in range(m):
    for j in range(1,n+1):
        for i in range(max(0,j-45),j):
            if best[k][i]==NEG: continue
            v=best[k][i]+score(i,j,k)
            if v>best[k+1][j]: best[k+1][j]=v; bp[k+1][j]=i
cuts=[n]; j=n
for k in range(m,0,-1): j=bp[k][j]; cuts.append(j)
cuts=cuts[::-1]
out=[]
for k in range(m):
    i,j=cuts[k],cuts[k+1]; a=segs[i]['a']; b=segs[j-1]['b']
    out.append((ids[k],a,b))
    print(f"{ids[k]:11s} {a:7.2f}-{b:7.2f} gap_before={segs[i]['gap']:.2f} | {' '.join(H[i][:5])} ... {' '.join(H[j-1][-4:])}")
json.dump(out,open(f'work/db/{g}_split.json','w'))
