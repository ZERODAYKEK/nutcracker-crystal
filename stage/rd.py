import ctypes as C, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); L_=C.CDLL(H+'/build/librast.so'); fp=C.POINTER(C.c_float)
def _f(n,r,*a): f=getattr(L_,n); f.restype=r; f.argtypes=list(a); return f
vp=C.c_void_p; _new=_f('rs_new',vp,C.c_int,C.c_int); _bg=_f('rs_bg',None,vp,vp,vp,vp); _cam=_f('rs_cam',None,vp,vp,vp,C.c_float,C.c_float,C.c_float); _li=_f('rs_light',None,vp,vp); _be=_f('rs_begin',None,vp); _mat=_f('rs_mat',C.c_int,vp,vp); _da=_f('rs_dancer',None,vp,vp,vp,vp,vp,C.c_int,C.c_int); _pr=_f('rs_prop',None,vp,C.c_int,vp,vp,C.c_int,C.c_int,C.c_int,C.c_int); _re=_f('rs_render',None,vp,vp,vp,C.c_int,vp); _me=_f('rs_mesh',None,vp,vp,vp,vp,C.c_int,vp,C.c_int,vp,C.c_int,C.c_int,C.c_int); _co=_f('rs_counts',C.c_int,vp,vp)
f4=lambda a:np.ascontiguousarray(a,dtype='f4')
class Cam:
    """eye, target, horizontal field of view in degrees"""
    def __init__(s,eye,tgt,fov,roll=0):
        s.eye=np.array(eye,float); s.tgt=np.array(tgt,float); s.fov=fov; f=s.tgt-s.eye; f/=np.linalg.norm(f); r=np.cross(f,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,f); s.B=np.array([r,u,f]); s.zoom=1.; s.shift=(0.,0.)
class Rast:
    def __init__(s,ss=3): s.ss=ss; s.W,s.H=160*ss,144*ss; s.h=_new(s.W,s.H); s.keep=None
    def bg(s,col,pos=None,gloss=None):
        s.keep=(f4(col),None if pos is None else f4(pos),None if gloss is None else f4(gloss)); assert s.keep[0].shape==(s.H,s.W,3); _bg(s.h,s.keep[0].ctypes.data,None if pos is None else s.keep[1].ctypes.data,None if gloss is None else s.keep[2].ctypes.data)
    def cam(s,c): fx=s.W/2/np.tan(np.radians(c.fov)/2)*c.zoom; _cam(s.h,f4(c.eye).ctypes.data,f4(c.B).ctypes.data,fx,s.W*(.5+c.shift[0]),s.H*(.5+c.shift[1]))
    def light(s,key=(1.55,1.42,1.25),kdir=(-.5,-.7,1.0),fill=(.20,.22,.30),fdir=(.6,-1,.3),sky=(.26,.28,.38),gnd=(.16,.12,.10),rim=(.9,.95,1.2),rdir=(.3,1,.5),shade=.6,refl=0.,expo=1.,amb=.5,shcol=(.25,.25,.35)):
        a=np.zeros(32,'f4'); a[0:3]=key;a[3:6]=kdir;a[6:9]=fill;a[9:12]=fdir;a[12:15]=sky;a[15:18]=gnd;a[18:21]=rim;a[21:24]=rdir;a[24]=shade;a[25]=refl;a[26]=expo;a[27]=amb;a[28:31]=shcol; _li(s.h,a.ctypes.data)
    def begin(s): _be(s.h)
    def mat(s,col,col2=(1,1,1),spec=.05,gloss=20,wrap=.2,trans=0,emis=0,cover=1,pat=0,pp=()):
        a=np.zeros(24,'f4'); a[0:3]=col;a[3:6]=col2;a[6:13]=(spec,gloss,wrap,trans,emis,cover,pat);a[13:13+len(pp)]=pp; return _mat(s.h,a.ctypes.data)
    def dancer(s,J,F,S,cos,m0,grp=0): _da(s.h,J.ctypes.data,F.ctypes.data,S.ctypes.data,cos.ctypes.data,m0,grp)
    def prop(s,kind,frame,p,mat,grp=0,seg=12): p=f4(p).ravel(); _pr(s.h,kind,f4(frame).ctypes.data,p.ctypes.data,len(p),mat,grp,seg)
    def render(s,fx=None,cover=False):
        o=np.zeros((144,160,3),'f4'); c=np.zeros((144,160),'f4') if cover else None; n=0
        if fx is not None and len(fx): fx=f4(fx); n=len(fx)
        _re(s.h,o.ctypes.data,fx.ctypes.data if n else None,n,c.ctypes.data if cover else None); return (o,c) if cover else o
def srgb(x): x=np.clip(x,0,None); x=np.where(x<.6,x,.6+.4*(1-np.exp(-(x-.6)/.4))); x=np.clip(x,0,1); return np.where(x<=.0031308,12.92*x,1.055*x**(1/2.4)-.055)
def lin(h):
    if isinstance(h,str): h=h.lstrip('#'); h=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    h=np.array(h,float); return np.where(h<=.04045,h/12.92,((h+.055)/1.055)**2.4)
