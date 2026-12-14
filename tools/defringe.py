import glob, os, numpy as np, cv2
from PIL import Image
K='/home/claude/petwhatif/public/kit2/'
n=0
for p in sorted(glob.glob(K+'*.png')):
    b=os.path.basename(p)
    if b.startswith(('bg_','fg_')): continue
    a=np.array(Image.open(p).convert('RGBA'))
    al=a[...,3]
    if al.min()==255: continue
    trans=(al<20).astype(np.uint8)
    dist=cv2.distanceTransform(1-trans,cv2.DIST_L2,3)
    band=(dist>0)&(dist<=2.6)
    # darkest colour nearby (the outline) for the band
    mn=np.stack([cv2.erode(np.ascontiguousarray(a[...,c]),np.ones((5,5),np.uint8)) for c in range(3)],-1)
    # only where the band pixel is lighter than its dark neighbourhood (a halo), never fill transparent pixels
    lum=a[...,:3].mean(2); mlum=mn.mean(2)
    fix=band&(lum>mlum+40)
    a[...,:3][fix]=mn[fix]
    # soften: pull the outermost semi-transparent ring in by one step
    a[...,3]=np.where((dist>0)&(dist<=1.2),(al*0.7).astype(np.uint8),al)
    Image.fromarray(a).save(p); n+=1
print('defringed',n)
