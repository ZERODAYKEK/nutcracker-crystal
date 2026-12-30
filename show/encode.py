"""Moving pictures -> player frames. Double-buffered; only tiles that differ from what the hidden buffer already holds are sent."""
import sys, os, numpy as np
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[R_+'/stage',R_+'/show']
import pack, pic
from pack import F, NT, TILES
from rd import Rast
ROWADDR=np.array([(0x8000 if i<180 else 0x8C00)+(i if i<180 else i-180)*16 for i in range(360)]); DEST=np.stack([ROWADDR>>8,ROWADDR&255],1).astype('u1')
ROW=np.arange(360)//20
def lead():
    f=pack.blank(1); f['pal']=0; f['spal']=0; f['sidx']=0x80|48; f['pidx']=0x80|((np.arange(18)+1)%2*24); f['dest'][:]=DEST[0]; f['vbk']=1; f['adst'][:]=(0x9C,0); f['nr50']=0x77; f['wave']=0x77; return f
class Enc:
    """keeps the state of both buffers across movements"""
    def __init__(s): s.tile=np.zeros((2,360,16),'u1'); s.attr=np.zeros((2,360),'u1'); s.err=np.zeros((2,360),'f4'); s.valid=np.zeros((2,360),bool); s.c=0; s.g=1; s.out=[lead()]; s.palshown=None; s.log=[]; s.tprev=None; s.slot=[None,None]
    def static(s,pal555): return pal555
def palbytes(p,k):
    """p [18,5,4,3] ints 0..31; k: brightness, or (brightness, white, colour of the light) -> row bytes [18,24], shared bytes [16]"""
    k,wh,li=k if isinstance(k,tuple) else (k,0.,None); q=p*k if li is None else p*(k*np.asarray(li,float)); q=np.clip(np.round(q+(31-q)*wh),0,31).astype(int); w=q[...,0]|q[...,1]<<5|q[...,2]<<10; b=np.stack([w&255,w>>8],-1).astype('u1'); return b[:,:3].reshape(18,24),b[0,3:].reshape(16)
def attrs(bank,slot):
    r=ROW%2; k=np.where(slot<3,r*3+slot,6+slot.astype(int)-3); return (bank<<3|k).astype('u1')
class Shot:
    """one camera over a span of time: fixed palettes fitted on sample pictures"""
    def __init__(s,M,rast,t0,t1,n=16,fgw=4.0,seeds=3):
        t1=max(t1,t0+.05); n=int(np.clip((t1-t0)*1.1,4,n)); ts=t0+(np.arange(n)+.5)/n*(t1-t0); ims=[M.render(rast,t) for t in ts]; s.pal=pic.fit([a for a,_ in ims],[b for _,b in ims],fgw=getattr(M,'fgw',fgw),seeds=seeds); s.t0,s.t1=t0,t1
def encode(E,M,rast,g0,frames,fadefn=None,pal_seeds=3,quiet=True,tol=.0003,maxn=4,minn=1):
    """append `frames` player frames showing movement M whose music starts at global frame g0"""
    pic.skin(float(getattr(M,'skin',0)))
    fps=pack_fps(); cuts=sorted(set([0.]+[c[0] for c in M.cuts])); shots={}; end=g0+frames
    def shot(t):
        i=int(np.searchsorted(cuts,t+1e-6)-1)
        if i not in shots: shots[i]=Shot(M,rast,cuts[i],cuts[i+1] if i+1<len(cuts) else M.total,seeds=pal_seeds)
        return i,shots[i]
    fade0=fadefn or (lambda t:1.0); white=getattr(M,'white',None); grade=getattr(M,'grade',None); fade=(lambda t:(fade0(t),float(white(t)) if white else 0.,grade(t) if grade else None)) if white or grade else fade0; guess=minn; stat=[]
    cursh=E.palshown
    calm=0
    while E.g<end:
        h=1-E.c; ok=False; half=None
        for n in range(guess if calm<=0 or guess>1 else 2,maxn+1):
            tt=(E.g+n+(1 if n>1 else .5)-g0)/fps; i,sh=shot(max(tt,0)); newcut=E.slot[h]!=(id(M),i)
            if n==1 and newcut: continue
            im,cv=M.render(rast,max(tt,0)); tl,sl,co=pic.enc(im,sh.pal,None if newcut else E.attr[h])
            if n==1:                                              # only one half of the attribute map fits into one vertical blank
                d=(sl!=E.attr[h])|~E.valid[h]; half=int(d[180:].sum()>d[:180].sum()); o=slice(0,180) if half else slice(180,360); fo=np.full(360,254,'u1'); q=np.flatnonzero(d[o])+(0 if half else 180)
                if (~E.valid[h])[o].any(): continue
                if len(q): fo[q]=E.attr[h][q]; pic.enc(im,sh.pal,None,1.,fo,(tl,sl,co))
            same=(tl==E.tile[h]).all(1)&(sl==E.attr[h])&E.valid[h]&(not newcut)
            if not same.all() and not newcut and tol>0:        # an old tile that is still nearly right may stay
                same|=_near(im,sh.pal,E.tile[h],E.attr[h],co,tol)&E.valid[h]
            need=np.flatnonzero(~same)
            if len(need)<=NT*n: ok=True; break
            if n==1: calm=int(fps*.4)
        calm-=n
        if not ok: need=need[np.argsort(-co[need])][:NT*n]
        guess=max(minn,n-1 if len(need)<=NT*(n-1) else n) if n>2 or calm<=0 else 2
        fr=np.zeros(n,F); fr['exit']=1; fr['pidx']=0x80|((np.arange(18)+1)%2*24); fr['sidx']=0x80|48; m=E.c; fr['lcdc'][:,:9]=0x91|m<<3; fr['lcdc'][:,9:]=0x81|m<<3; fr['vbk']=h; fr['vbk'][n-1]=E.c
        E.tile[h][need]=tl[need]; E.attr[h][need]=sl[need]; E.valid[h][need]=True; E.slot[h]=(id(M),i)
        q=need if len(need) else np.array([0]); lst=np.full(NT*n,q[0]); lst[:len(q)]=q; fl=E.tile[h].reshape(360,8,2)[:,::-1].reshape(360,16)
        # the three tiles sent in a vertical blank already belong to the buffer that is hidden next
        p=E.out[-1]; p['dest'][-1,18*TILES:]=DEST[lst[:NT-18*TILES]]; p['tile'][-1,18*TILES:]=fl[lst[:NT-18*TILES]]; r=lst[NT-18*TILES:]; D=np.zeros((n,NT),int)+q[0]; D.reshape(-1)[:len(r)]=r; fr['dest']=DEST[D]; fr['tile']=fl[D]
        at=attrs(h,E.attr[h]); base=0x9800 if h==0 else 0x9C00; full=np.zeros(576,'u1'); full[(ROW*32+np.arange(360)%20)]=at
        for k in range(n): a=(k+n)%2 if n>1 else half; fr['attr'][k]=at_half(full,a); ad=base+(288 if a else 0); fr['adst'][k]=(ad>>8,ad&255)
        old=E.palshown if E.palshown is not None else sh.pal*0
        for k in range(n):                                    # colours for rows 1..17 of this frame, then row 0 and the shared pair of the next
            tk=(E.g+k-g0)/fps; rb,_=palbytes(old,fade(tk)); nxt=old if k<n-1 else sh.pal; rn,sn=palbytes(nxt,fade((E.g+k+1-g0)/fps)); fr['pal'][k,:17]=rb[1:]; fr['pal'][k,17]=rn[0]; fr['spal'][k]=sn
        E.out.append(fr); E.palshown=sh.pal; E.c=h; E.g+=n; stat.append((n,len(need)))
    E.log+=stat; return stat
def at_half(full,a):
    """9 rows x 20 cells of one half of the map, in the order the player writes them"""
    return full[(288 if a else 0)+(np.arange(9)[:,None]*32+np.arange(20)).ravel()]
def pack_fps(): return 8388608/140448
def _near(im,pal,tile,slot,co,tol):
    """error of the tiles already in memory against the new picture, compared with freshly encoded ones"""
    d=pic.ycc(pic.dec(tile,slot,pal).astype('f4')/255)-pic.ycc(im); d=d.reshape(18,8,20,8,3).transpose(0,2,1,3,4).reshape(360,4,2,4,2,3).mean((2,4)).reshape(360,16,3); e=(d**2).sum(-1); return (e.mean(-1)<tol*.55)&(e.max(-1)<tol*4)
def finish(out,nr50=None,wave=None):
    fr=np.concatenate(out); n=len(fr)
    if nr50 is not None: fr['nr50']=nr50[:n]; fr['wave']=wave[:n]
    else: fr['nr50']=0x77; fr['wave']=0x77
    fr['ahead'][:-1]=fr['tile'][1:,0,:pack.R]; return fr
