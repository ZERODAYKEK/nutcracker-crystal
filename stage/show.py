"""Movements: a cast on one stage for the length of one piece of music, filmed by cuts between fixed cameras."""
import json, numpy as np, os
from body import *; from rd import *; from steps import *; import costume as K
from scipy.ndimage import gaussian_filter
SC=os.path.join(H,'..','score','build')
# lighting per set. gain: backdrop level, haze: (colour, start, density), bloom
base=dict(gain=1.,haze=None,bloom=.25,back=None,floor=1.,halo=.18,fclip=0)
LT={
 'snow':dict(key=(1.25,1.32,1.50),kdir=(-.55,-.80,.95),fill=(.18,.22,.36),sky=(.22,.28,.50),gnd=(.20,.25,.40),rim=(1.6,1.9,2.6),rdir=(.45,1,.6),shade=.45,shcol=(.25,.30,.45),refl=.42,gain=.92,haze=((.10,.17,.42),9,.055)),
 'parlor':dict(key=(1.55,1.26,.92),kdir=(-.50,-.75,1.0),fill=(.30,.22,.16),sky=(.32,.26,.20),gnd=(.26,.15,.08),rim=(1.3,1.0,.6),rdir=(.3,1,.7),shade=.45,refl=.22,gain=.80),
 'night':dict(key=(.75,.88,1.35),kdir=(-.65,-.55,1.0),fill=(.42,.26,.14),fdir=(.9,-.4,.3),sky=(.12,.15,.28),gnd=(.10,.09,.12),rim=(.9,1.1,1.9),rdir=(-.4,1,.6),shade=.45,refl=.25,gain=1.0,fclip=.42,halo=.12),
 'theatre':dict(key=(1.5,1.2,.9),kdir=(-.3,-.8,1.0),fill=(.3,.22,.16),sky=(.2,.15,.12),gnd=(.4,.22,.10),rim=(.6,.4,.25),shade=.4,refl=0,gain=1.0),
 'apron':dict(key=(1.6,1.32,1.02),kdir=(-.35,-.85,1.0),fill=(.3,.22,.18),sky=(.28,.22,.18),gnd=(.45,.26,.12),rim=(.9,.6,.4),shade=.5,refl=.18,gain=.9),
 'street':dict(key=(.62,.70,1.10),kdir=(-.5,-.7,1.0),fill=(.42,.28,.14),fdir=(.3,1,.2),sky=(.14,.18,.36),gnd=(.22,.26,.42),rim=(1.8,1.2,.6),rdir=(0,1,.35),shade=.4,refl=0,gain=1.0),
 'workshop':dict(key=(1.7,1.15,.65),kdir=(.70,-.55,.55),fill=(.36,.30,.34),fdir=(-.8,-.5,.4),sky=(.12,.10,.12),gnd=(.20,.12,.06),rim=(.5,.7,1.4),rdir=(.1,1,.6),shade=.35,refl=0,gain=1.0),
 'palace':dict(key=(1.42,1.28,1.18),kdir=(-.55,-.75,1.05),fill=(.26,.22,.30),sky=(.36,.30,.42),gnd=(.38,.26,.32),rim=(1.3,1.1,1.2),shade=.45,shcol=(.35,.22,.42),refl=.30,gain=.62,back=(9,(.80,.70,.90),1.25),floor=.85,halo=.42),
 'coffee':dict(key=(1.60,1.12,.72),kdir=(-.15,-.65,1.15),fill=(.16,.20,.34),sky=(.16,.13,.22),gnd=(.08,.18,.20),rim=(1.5,.8,1.9),rdir=(.25,1,.5),shade=.5,refl=.45,gain=.95),
 'tea':dict(key=(1.42,1.32,1.12),kdir=(-.5,-.75,1.0),fill=(.22,.26,.26),sky=(.34,.38,.36),gnd=(.30,.36,.32),rim=(1.1,1.1,.9),shade=.45,shcol=(.25,.38,.38),refl=.32,gain=.74,back=(4.9,(.50,.62,.64),1.45),floor=.72,halo=.45),
 'candy':dict(key=(1.50,1.38,1.20),kdir=(-.45,-.75,1.05),fill=(.22,.26,.34),sky=(.36,.42,.50),gnd=(.40,.32,.32),rim=(1.2,1.2,1.3),shade=.45,shcol=(.40,.28,.42),refl=.25,gain=.76,back=(4.7,(.44,.54,.84),1.2),floor=.74,halo=.45),
 'marzipan':dict(key=(1.45,1.28,1.12),kdir=(-.5,-.75,1.0),fill=(.24,.22,.24),sky=(.36,.32,.32),gnd=(.34,.32,.28),rim=(1.1,1.0,1.0),shade=.45,shcol=(.42,.30,.36),refl=.28,gain=.72,back=(4.9,(.66,.50,.58),1.35),floor=.74,halo=.45),
 'garden':dict(key=(1.62,1.28,.88),kdir=(-.75,-.60,.80),fill=(.24,.22,.30),sky=(.36,.30,.34),gnd=(.34,.26,.18),rim=(1.7,1.25,.7),rdir=(-.5,1,.5),shade=.45,shcol=(.36,.28,.34),refl=.34,gain=.86,back=(3.2,(.58,.47,.64),1.25),fclip=.85,floor=.62,halo=.42),
 'plum':dict(key=(1.55,1.38,1.55),kdir=(-.2,-.75,1.2),fill=(.18,.16,.36),sky=(.20,.16,.36),gnd=(.20,.16,.38),rim=(1.5,1.0,2.1),rdir=(.1,1,.5),shade=.5,refl=.45,gain=.92,back=(5.8,.27,1.25),floor=.55)}
LT['tree']=dict(LT['night'],bloom=.35)
_S={}
def getset(name,ss=3):
    if (name,ss) in _S: return _S[name,ss]
    if '|' in name:                                      # 'set_a|zoom|x|y': a narrower lens on the same eye point; x,y shift in picture widths/heights
        b,z,ox,oy=name.split('|'); z,ox,oy=float(z),float(ox),float(oy); q=getset(b,ss); H_,W_=q['col'].shape[:2]; ys=(np.arange(H_)+.5-H_/2)/z+H_/2+oy*H_; xs=(np.arange(W_)+.5-W_/2)/z+W_/2+ox*W_; iy=np.clip(ys.astype(int),0,H_-1); ix=np.clip(xs.astype(int),0,W_-1)
        y0=np.clip(np.floor(ys-.5).astype(int),0,H_-2); x0=np.clip(np.floor(xs-.5).astype(int),0,W_-2); fy=np.clip(ys-.5-y0,0,1)[:,None,None]; fx=np.clip(xs-.5-x0,0,1)[None,:,None]; c=q['col']; c=(c[y0][:,x0]*(1-fx)+c[y0][:,x0+1]*fx)*(1-fy)+(c[y0+1][:,x0]*(1-fx)+c[y0+1][:,x0+1]*fx)*fy
        cam=Cam(q['cam'].eye,q['cam'].tgt,q['cam'].fov); cam.zoom=z; cam.shift=(-ox*z,-oy*z); s={**q,'col':np.ascontiguousarray(c,'f4'),'pos':np.ascontiguousarray(q['pos'][iy][:,ix]),'gloss':np.ascontiguousarray(q['gloss'][iy][:,ix]),'cam':cam}; _S[name,ss]=s; return s
    if not os.path.exists(H+'/build/sets/%s.npz'%name):
        from sheet import simple_bg
        r=Rast(ss); cam=Cam((0,-7 if name.endswith('_a') else -4.8,1.5),(0,2,1.6),38); simple_bg(r,cam); s=dict(col=r.keep[0],pos=r.keep[1],gloss=r.keep[2],cam=cam,lt={q:v for q,v in LT[name.split('_')[0]].items() if q not in base}); _S[name,ss]=s; return s
    d=np.load(H+'/build/sets/%s.npz'%name); k=dict(base); k.update(LT[name.split('_')[0]]); col=np.minimum(d['col'].astype('f4'),5.)*k['gain']; pos=d['pos']; eye=d['eye']
    if k['back']:                                        # grade what stands behind y0 on its own, so that the dancers read
        y0,gb,sat=k['back']; b=(pos[...,1]>y0)&(np.abs(pos).sum(2)>1e-6); lum=col[b].mean(-1,keepdims=True); col[b]=np.maximum(lum+(col[b]-lum)*sat,0)*np.asarray(gb,'f4'); q=np.abs(pos).sum(2)<=1e-6; lum=col[q].mean(-1,keepdims=True); col[q]=np.maximum(lum+(col[q]-lum)*sat,0)*np.sqrt(np.asarray(gb,'f4'))
    if k['fclip']: f=(np.abs(pos[...,2])<.012)&(np.abs(pos).sum(2)>1e-6); m=col[f].max(-1,keepdims=True); col[f]*=np.minimum(1,k['fclip']/np.maximum(m,1e-6))
    if k['floor']!=1: f=(np.abs(pos[...,2])<.012)&(np.abs(pos).sum(2)>1e-6); col[f]*=k['floor']
    if k['haze']:
        c,s0,dn=k['haze']; ds=np.linalg.norm(pos-eye,axis=2); far=np.abs(pos).sum(2)<1e-6; h=1-np.exp(-np.maximum(ds-s0,0)*dn); h[far]=0; h=np.where(ds>45,0,h)[...,None]; col=col*(1-h)+np.array(c)*h
    if k['bloom']:
        b=np.maximum(col-.85,0); g=sum(gaussian_filter(np.minimum(b,3),(s*ss,s*ss,0))*w for s,w in ((1.2,.5),(4,.35),(10,.25))); col=col+g*k['bloom']*2.2
    s=dict(col=col.astype('f4'),pos=pos,gloss=d['gloss'].astype('f4'),cam=Cam(eye,d['tgt'],float(d['fov'])),lt={q:v for q,v in k.items() if q not in base},halo=k['halo']); _S[name,ss]=s; return s
class Movement:
    def __init__(s,piece,seed=0):
        j=json.load(open(f'{SC}/{piece}.json')); s.name=piece; s.B=j['B']; s.total=j['total']; bt=np.array(j['beats']); s.bx,s.bt=bt[:,0],bt[:,1]; s.marks=j['marks']; s.T=int(np.ceil(s.total*FPS)); s.cast=[]; s.cuts=[]; s.fxs=[]; s.props=[]; s.posts=[]; s.fades=[]; s.hooks=[]; s.lights=[]; s.rng=np.random.default_rng(seed); s.cur=None; s.solved=None
    def t(s,bar,beat=0): 
        """time of a bar (from 1) and beat (from 0)"""
        x=(bar-1)*s.B+beat; 
        if x>s.bx[-1]: return float(s.bt[-1]+(x-s.bx[-1])*(s.bt[-1]-s.bt[-9])/(s.bx[-1]-s.bx[-9]))
        return float(np.interp(x,s.bx,s.bt))
    def add(s,cos,scale=1.,male=None,child=False,x=0,y=0,h=0,lod=0,name=None):
        male=cos.k.get('male',0) if male is None else male; d=Dancer(s.T,scale=scale,male=bool(male),child=child,x=x,y=y,h=h*D2R,seed=len(s.cast)); s.cast.append(dict(d=d,c=cos,vec=cos.vec(scale,int(bool(male)),lod),name=name or 'd%d'%len(s.cast))); return d
    def cut(s,t,cam): s.cuts.append((t,cam)); return s
    def solve(s):
        if s.solved is None: s.solved=[c['d'].solve() for c in s.cast]; [h(s) for h in s.hooks]; s.cuts.sort()
        return s.solved
    def camat(s,t):
        c=s.cuts[0][1]
        for a,b in s.cuts:
            if a<=t+1e-6: c=b
        return c
    def render(s,r,t,cover=True):
        s.solve(); cam=s.camat(t); S_=getset(cam,r.ss)
        if getattr(s,'bg',None):
            c_,p_,g_,cm,lt_=s.bg(r,t); r.bg(c_,p_,g_); r.cam(cm); S_={'cam':cm,'lt':lt_,'halo':.2}; s.cur=None
        elif s.cur!=(id(r),cam): r.bg(S_['col'],S_['pos'],S_['gloss']); r.cam(S_['cam']); s.cur=(id(r),cam)
        lt=dict(S_['lt']); [f(lt,t,cam) for f in s.lights]; r.light(**lt); r.begin(); i=min(max(int(round(t*FPS)),0),s.T-1); C_=S_['cam']; fv=np.tan(np.radians(C_.fov)/2)*1.02/C_.zoom*(1+2*abs(C_.shift[0]))
        for g,(c,q) in enumerate(zip(s.cast,s.solved)):
            if q['hide'][i]: continue
            p=q['J'][i,0]-C_.eye; z=p@C_.B[2]
            if z<.3 or abs(p@C_.B[0])>z*fv+1.3: continue
            m=c['c'].add(r); vec=c['vec']
            if c.get('grow'): vec=vec.copy(); vec[0]*=s.nk[i]
            r.dancer(q['J'][i],q['F'][i],q['S'][i],vec,m,(g%4000)+1)
        for f in s.props: f(r,t,i,s)
        fx=[f(t,cam) for f in s.fxs]; fx=[f for f in fx if f is not None and len(f)]; fx=np.concatenate(fx) if fx else None
        im,cv=r.render(fx,True); im=srgb(im); hk=S_.get('halo',0)
        if hk: hb=gaussian_filter(cv,1.5,truncate=2.5); im=im*(1-hk*np.clip(hb*1.5,0,1)*(1-cv))[...,None]      # a breath of shade round each figure
        for f in s.posts: im=f(im,t,cam)
        return im,cv
# ---- fx
def snowfall(n=70,box=((-5,5),(-3,7),(0,5.2)),seed=1,size=.022,speed=.62,only=None,col=(1.6,1.75,2.0),t0=0,t1=1e9):
    R=np.random.default_rng(seed); b=np.array(box,float); p=R.random((n,3)); ph=R.random((n,2))*6.28; sp=speed*(.7+.6*R.random(n)); sz=size*(.6+.8*R.random(n))
    def f(t,cam):
        if (only and not cam.startswith(only)) or not t0<=t<t1: return None
        o=np.zeros((n,8)); z=(p[:,2]*(b[2,1]-b[2,0])-sp*t)%(b[2,1]-b[2,0])+b[2,0]; o[:,0]=b[0,0]+p[:,0]*(b[0,1]-b[0,0])+.22*np.sin(t*.7+ph[:,0])+.10*np.sin(t*1.7+ph[:,1]); o[:,1]=b[1,0]+p[:,1]*(b[1,1]-b[1,0]); o[:,2]=z; o[:,3]=sz; o[:,4:7]=col; o[:,7]=.6; return o
    return f
def fade(im,k): return im*k
def msheet(M,times,out,cols=10,ss=2,crop=None,enc=False,up=1):
    from sheet import simple_bg
    from PIL import Image
    r=Rast(ss); ims=[]; import show
    for t in times:
        c=M.camat(t); 
        b=c.split('|')[0]
        if (b,ss) not in _S:
            c=b
            if os.path.exists(H+'/build/sets/%s.npz'%c):
                s=dict(getset(c,3)); 
                if ss!=3: s={**s,'col':_rs(s['col'],ss),'pos':_rs(s['pos'],ss,1),'gloss':_rs(s['gloss'][...,None],ss,1)[...,0].copy()}
                _S[c,ss]=s
            else:
                cam=Cam((0,-8.4 if c.endswith('_a') else -5.4,1.5),(0,2,1.6),40); simple_bg(r,cam); W=r.W; _S[c,ss]=dict(col=r.keep[0],pos=r.keep[1],gloss=r.keep[2],cam=cam,lt={q:v for q,v in LT[c.split('_')[0]].items() if q not in base})
        im,_=M.render(r,t); im=im[crop[1]:crop[3],crop[0]:crop[2]] if crop else im; ims.append(im)
    while len(ims)%cols: ims.append(ims[0]*0)
    g=np.concatenate([np.concatenate(ims[i:i+cols],1) for i in range(0,len(ims),cols)],0); g=np.clip(g,0,1); Image.fromarray((g*255).astype('u1')).resize((g.shape[1]*up,g.shape[0]*up),0).save(out)
def _rs(a,ss,near=0):
    k=3; H_,W_=a.shape[:2]; n=144*ss; m=160*ss; yi=((np.arange(n)+.5)*H_/n).astype(int); xi=((np.arange(m)+.5)*W_/m).astype(int)
    if near or ss!=1: return np.ascontiguousarray(a[yi][:,xi])
    return a.reshape(144,3,160,3,-1).mean((1,3)).astype('f4')
