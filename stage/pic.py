import ctypes as C, numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); L=C.CDLL(H+'/build/libpic.so'); vp=C.c_void_p
def _f(n,*a): f=getattr(L,n); f.restype=None; f.argtypes=list(a); return f
_init=_f('pc_init',vp,C.c_float,C.c_float); _ycc=_f('pc_ycc',vp,vp,C.c_int); _fit=_f('pc_fit',vp,vp,vp,vp,C.c_int,C.c_int,C.c_int,vp); _enc=_f('pc_enc',vp,vp,vp,vp,vp,vp,C.c_float,vp); _dec=_f('pc_dec',vp,vp,vp,vp); skin=_f('pc_skin',C.c_float)
def bluenoise(n=16,seed=3):
    """void-and-cluster dither mask"""
    r=np.random.default_rng(seed); k=np.exp(-((np.minimum(np.arange(n),n-np.arange(n))[:,None]**2+np.minimum(np.arange(n),n-np.arange(n))[None]**2)/(2*1.5**2))); K=np.fft.fft2(k); E=lambda b:np.real(np.fft.ifft2(np.fft.fft2(b)*K)); N=n*n
    b=np.zeros((n,n)); b.flat[r.permutation(N)[:N//10]]=1
    while True:
        i=np.argmax(np.where(b>0,E(b),-1e9)); b.flat[i]=0; j=np.argmin(np.where(b>0,1e9,E(b))); b.flat[j]=1
        if i==j: break
    rank=np.zeros((n,n),int); p=b.copy(); c=int(b.sum())
    for q in range(c-1,-1,-1): i=np.argmax(np.where(p>0,E(p),-1e9)); p.flat[i]=0; rank.flat[i]=q
    p=b.copy()
    for q in range(c,N): j=np.argmin(np.where(p>0,1e9,E(p))); p.flat[j]=1; rank.flat[j]=q
    return (rank*256//N).astype('u1')
def bayer(n=16):
    m=np.zeros((1,1))
    while m.shape[0]<n: m=np.block([[4*m,4*m+2],[4*m+3,4*m+1]])
    return (m*256/(n*n)).astype('u1')
MASK=None
def init(lam=.30,wc=.72,mask=None):
    global MASK; MASK=bluenoise() if mask is None else mask; MASK=np.ascontiguousarray(MASK); _init(MASK.ctypes.data,lam,wc); return MASK
WC=.72
def ycc(rgb): a=np.ascontiguousarray(rgb,'f4'); o=np.empty_like(a); _ycc(a.ctypes.data,o.ctypes.data,a.size//3); return o
def rgb(y,wc=None):
    wc=WC if wc is None else wc; y=np.asarray(y,float); Y=y[...,0]; B=Y+y[...,1]/(.56*wc*1.4); R=Y+y[...,2]/(.71*wc*1.4); G=(Y-.299*R-.114*B)/.587; return np.stack([R,G,B],-1)
def tiles_of(img): return img.reshape(18,8,20,8,3).transpose(0,2,1,3,4).reshape(360,192)
def fit(imgs,covers=None,iters=14,seeds=2,fgw=2.5):
    """imgs: list of 144x160x3 gamma rgb. returns pal555 [18,5,4,3] ints 0..31"""
    T=np.concatenate([tiles_of(ycc(i)) for i in imgs]); n=len(T); row=np.tile(np.repeat(np.arange(18),20),len(imgs)).astype('i4'); cv=np.concatenate([tiles_of(np.repeat(c[...,None],3,2))[:,::3].mean(1) for c in covers]) if covers is not None else np.zeros(n)
    # identical tiles collapse into one with a weight
    key=(T*255).round().astype('i2'); _,ix,inv=np.unique(np.concatenate([row[:,None].astype('i2'),key],1),axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); w=np.bincount(inv,minlength=len(ix)).astype('f4'); w=np.minimum(w,.35*len(imgs)+.65); T=np.ascontiguousarray(T[ix]); row=np.ascontiguousarray(row[ix]); cv=cv[ix]; w=w*(1+fgw*np.clip(cv*2,0,1)); fg=np.clip(cv*2-.1,0,1).astype('f4')
    if fg.sum()<1: fg=np.ones_like(fg)
    w=w.astype('f4'); best=None
    for s in range(seeds):
        o=np.zeros((56,4,3),'f4'); _fit(T.ctypes.data,row.ctypes.data,w.ctypes.data,fg.ctypes.data,len(T),iters,s+1,o.ctypes.data); p=quant(o); pl=layout(p); e=sum(enc(i,pl)[2].sum() for i in imgs[::max(1,len(imgs)//4)])
        if best is None or e<best[0]: best=(e,pl)
    return best[1]
def quant(o): return np.clip(np.round(np.clip(rgb(o),0,1)*31),0,31).astype('u1')
def layout(p): return np.concatenate([p[:54].reshape(18,3,4,3),np.tile(p[54:][None],(18,1,1,1))],1)
def pal8(p): p=p.astype(int); return ((p<<3)|(p>>2)).astype('u1')
def enc(img,pal,prev=None,hyst=.97,force=None,into=None):
    """force: palette slot per tile (255 free, 254 leave alone); into: arrays to update in place"""
    y=ycc(img); q=ycc(pal8(pal).astype('f4')/255); t,s,c=into if into else (np.zeros((360,16),'u1'),np.zeros(360,'u1'),np.zeros(360,'f4')); pv=None if prev is None else np.ascontiguousarray(prev); _enc(y.ctypes.data,q.ctypes.data,t.ctypes.data,s.ctypes.data,c.ctypes.data,None if pv is None else pv.ctypes.data,hyst,None if force is None else np.ascontiguousarray(force,'u1').ctypes.data); return t,s,c
def dec(t,s,pal): o=np.zeros((144,160,3),'u1'); q=np.ascontiguousarray(pal8(pal)); _dec(t.ctypes.data,s.ctypes.data,q.ctypes.data,o.ctypes.data); return o
init()
