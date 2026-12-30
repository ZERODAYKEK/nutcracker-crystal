import numpy as np, ctypes, os
FS=2097152/57
L=ctypes.CDLL(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/build/libenc.so')
def ath(f):
    k=np.maximum(f,30)/1000
    return 3.64*k**-0.8-6.5*np.exp(-0.6*(k-3.3)**2)+1e-3*k**4
def bark(f): return 13*np.arctan(.00076*f)+3.5*np.arctan((f/7500)**2)
def filters(x,hop=256,nfft=1024,order=32,cap_db=15,play_db=88,offset=12.0):
    """per-block noise filters: put the noise where the music (or the ear) hides it. x in full scale = 60 units"""
    n=len(x); fr=(n+hop-1)//hop; w=np.hanning(nfft)
    f=np.arange(nfft//2+1)*FS/nfft; b=bark(f)
    # spreading matrix on a coarse bark grid
    nb=80; edges=np.linspace(0,b[-1]+1e-6,nb+1); idx=np.clip(np.digitize(b,edges)-1,0,nb-1); bc=(edges[:-1]+edges[1:])/2
    dz=bc[:,None]-bc[None,:]; spr=10**((15.81+7.5*(dz+.474)-17.5*np.sqrt(1+(dz+.474)**2))/10)
    cnt=np.maximum(np.bincount(idx,minlength=nb),1)
    A=10**((ath(f)-play_db)/10)*(60**2/2)*(np.sum(w)**2/2/2)     # absolute threshold in the same power units
    out=np.zeros((fr,order),np.float32); pad=np.concatenate([np.zeros((nfft//2,2)),x,np.zeros((nfft,2))])
    for s in range(0,fr,2048):
        e=min(fr,s+2048); ii=(np.arange(s,e)*hop+hop//2)[:,None]+np.arange(nfft)
        P=(np.abs(np.fft.rfft(pad[ii,0]*w,axis=1))**2+np.abs(np.fft.rfft(pad[ii,1]*w,axis=1))**2)/2
        B=np.zeros((e-s,nb)); 
        for k in range(nb):
            m=idx==k
            if m.any(): B[:,k]=P[:,m].mean(1)
            else: B[:,k]=np.nan
        # fill empty bands
        for k in range(nb):
            if np.isnan(B[0,k]): B[:,k]=B[:,k-1] if k else 0
        T=(B@spr.T)/spr.sum(1).mean()*10**(-offset/10)
        lg=np.log(np.maximum(T[:,idx]+A,1e-9)); 
        # smooth along frequency, then make it a minimum-phase monic filter by the cepstrum; back off until the gain is bearable
        lg=lg-lg.mean(1,keepdims=True); done=np.zeros(e-s,bool); g=np.ones(e-s)
        for it in range(12):
            c=np.fft.irfft((lg*g[:,None])/2,n=nfft,axis=1); m=np.zeros(nfft); m[1:nfft//2]=2; cc=c*m
            h=np.fft.irfft(np.exp(np.fft.rfft(cc,axis=1)),n=nfft,axis=1)[:,:order+1]
            pw=10*np.log10((h**2).sum(1)/h[:,0]**2); bad=pw>cap_db
            if not bad.any(): break
            g[bad]*=np.maximum(.6,(cap_db/pw[bad])**.7)
        out[s:e]=(h[:,1:]/h[:,:1]).astype(np.float32)
    return out
def encode(x,ev_n,ev_d,lam=.1,**k):
    x=np.stack([x.mean(1),(x[:,0]-x[:,1])/2],1).astype(np.float32); x=np.ascontiguousarray(x); nf=filters(np.repeat(x[:,:1],2,1),**k); n=len(x); D=np.zeros(n,np.uint8); V=np.zeros(len(ev_n),np.uint8); y=np.zeros((n,2),np.float32)
    ev_n=np.ascontiguousarray(ev_n,np.int64); ev_d=np.ascontiguousarray(ev_d,np.int32); p=lambda a:a.ctypes.data_as(ctypes.c_void_p)
    L.encode(p(x),ctypes.c_int64(n),p(nf),ctypes.c_int64(len(nf)),nf.shape[1],k.get('hop',256),p(ev_n),p(ev_d),ctypes.c_int64(len(ev_n)),ctypes.c_float(lam),p(D),p(V),p(y))
    return D,V,np.stack([y[:,0]+y[:,1],y[:,0]-y[:,1]],1),nf
def report(x,y,ch=(0,1)):
    """weighted noise figures: A-weighted SNR and noise-to-mask by band"""
    e=y-x; n=len(x); N=4096; w=np.hanning(N); k=n//N; f=np.arange(N//2+1)*FS/N
    X=np.zeros(N//2+1); E=np.zeros(N//2+1)
    for h in ch:
        a=x[:k*N,h].reshape(k,N)*w; b=e[:k*N,h].reshape(k,N)*w
        X+=(np.abs(np.fft.rfft(a,axis=1))**2).mean(0); E+=(np.abs(np.fft.rfft(b,axis=1))**2).mean(0)
    f2=f**2; Aw=(12194**2*f2**2/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2)))**2
    s=[]
    for lo,hi in ((60,250),(250,1000),(1000,3000),(3000,6000),(6000,10000),(10000,18000)):
        m=(f>=lo)&(f<hi); s.append('%d-%d: sig %.0f noise %.0f'%(lo,hi,10*np.log10(X[m].sum()/k/N/N*8+1e-9),10*np.log10(E[m].sum()/k/N/N*8+1e-9)))
    return 'A-SNR %.1f dB, flat %.1f dB | '%(10*np.log10((X*Aw).sum()/(E*Aw).sum()),10*np.log10(X.sum()/E.sum()))+' | '.join(s)
