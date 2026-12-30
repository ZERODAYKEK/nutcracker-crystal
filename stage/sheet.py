"""contact sheets: check poses and motion without a video player"""
import numpy as np
from body import *; from rd import *; from steps import *; import costume as K, pic
from PIL import Image
R_=None
def ras(ss=3):
    global R_
    if R_ is None or R_.ss!=ss: R_=Rast(ss)
    return R_
def simple_bg(r,cam):
    W,H=r.W,r.H; yy,xx=np.mgrid[0:H,0:W]; fx=W/2/np.tan(np.radians(cam.fov)/2); d=cam.B[2]+((xx+.5-W/2)/fx)[...,None]*cam.B[0]-((yy+.5-H/2)/fx)[...,None]*cam.B[1]; t=np.where(d[...,2]<-1e-4,-cam.eye[2]/np.minimum(d[...,2],-1e-4),1e9); p=cam.eye+d*np.minimum(t,30)[...,None]; fl=(p[...,1]<4)&(d[...,2]<0); tw=(4-cam.eye[1])/d[...,1]; pw=cam.eye+d*tw[...,None]; p=np.where(fl[...,None],p,pw)
    r.bg(np.where(fl[...,None],np.array([.12,.09,.12])*(1.2-.12*p[...,1:2]),np.array([.05,.04,.09])*(1+.5*p[...,2:3])),p,fl*1.0)
def sheet(cast,times,out,cam=None,cols=8,up=2,crop=None,light={},setname=None,ss=3):
    """cast: [(solved, costume, scale, male)]"""
    r=ras(ss); 
    if setname: s=load_set(setname); r.bg(s['col'],s['pos'],s['gloss']); cam=s['cam']
    else: simple_bg(r,cam)
    r.cam(cam); r.light(**{**dict(refl=.25),**light}); ims=[]
    for t in times:
        i=int(t*FPS); r.begin()
        for g,(s,c,sc,male) in enumerate(cast):
            j=min(i,len(s['J'])-1)
            if s['hide'][j]: continue
            m=c.add(r); r.dancer(s['J'][j],s['F'][j],s['S'][j],c.vec(sc,male),m,g+1)
        im=srgb(r.render()); 
        if crop: im=im[crop[1]:crop[3],crop[0]:crop[2]]
        ims.append(im)
    while len(ims)%cols: ims.append(ims[0]*0)
    g=np.concatenate([np.concatenate(ims[i:i+cols],1) for i in range(0,len(ims),cols)],0); Image.fromarray((g*255).astype('u1')).resize((g.shape[1]*up,g.shape[0]*up),0).save(out)
_sets={}
def load_set(n,ss=3):
    if n in _sets: return _sets[n]
    d=np.load(H+'/build/sets/%s.npz'%n); s=dict(col=np.minimum(d['col'].astype('f4'),6.),pos=d['pos'],gloss=d['gloss'].astype('f4'),cam=Cam(d['eye'],d['tgt'],float(d['fov']))); _sets[n]=s; return s
