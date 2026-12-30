"""The running order. Frame numbers count Game Boy frames from the first frame of the player."""
import sys, os, json, numpy as np, time, importlib
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[R_+'/show',R_+'/stage']
FPS=8388608/140448; SPF=616; OUT=R_+'/build/show/'; os.makedirs(OUT,exist_ok=True)
# module, function, piece, silence before (s), fade in (s), fade out (s), group (same group = one continuous encoder state)
P=[('act1','tuning','00_tuning',1.0,1.6,0,'a'),('act1','overture','01_overture',.25,0,0,'a'),('act1','march_','02_march',.45,0,.8,'a'),('act1b','midnight','03_midnight',1.0,.9,1.0,'b'),('act1b','snow_','04_snow',1.1,1.6,2.0,'b'),
   ('act2','sweets_','04b_sweets',1.3,1.2,.9,'c'),('act2','coffee_','05_coffee',1.1,1.6,1.6,'c'),('act2','tea_','06_tea',1.1,.7,.7,'c'),('act2','candy_','07_trepak',1.0,.5,.8,'c'),('act2','marzipan_','08_marzipan',1.1,.9,1.0,'c'),
   ('act2b','flowers_','09_flowers',1.2,1.8,1.6,'d'),('plum','movement','10_sugarplum',1.3,1.6,1.6,'e'),('act2b','bows_','11_bows',1.0,.7,2.6,'e')]
def timeline():
    g=2; o=[]
    for m,f,p,gap,fi,fo,gr in P:
        tot=json.load(open(f'{R_}/score/build/{p}.json'))['total']; g+=int(round(gap*FPS)); n=int(np.ceil(tot*FPS)); o.append(dict(mod=m,fn=f,piece=p,g0=g,n=n,fi=fi,fo=fo,group=gr,gap=int(round(gap*FPS)))); g+=n
    return o,g+int(.9*FPS)
def fadefn(e):
    T=e['n']/FPS; fi,fo=e['fi'],e['fo']
    def f(t):
        k=1.
        if fi: k=min(k,np.clip(t/fi,0,1))
        if fo: k=min(k,np.clip((T-t)/fo,0,1))
        return float(k)**1.35
    return f
def audio():
    import soundfile as sf
def pcm():
    tl,total=timeline(); x=np.zeros((total*SPF,2),np.float32)
    for e in tl:
        y=np.load(f"{R_}/build/audio/{e['piece']}.npy"); a=e['g0']*SPF; y=y[:len(x)-a]; x[a:a+len(y)]+=y
    return x
def encode_group(gr,ss=3):
    import encode as EN; from rd import Rast
    tl,total=timeline(); L=[e for e in tl if e['group']==gr]; first=tl.index(L[0]); start=1 if first==0 else L[0]['g0']-L[0]['gap']; r=Rast(ss); E=EN.Enc(); E.g=start; stats={}
    # the lead-in record stands for the frame before `start`
    for i,e in enumerate(L):
        t0=time.time(); M=getattr(importlib.import_module(e['mod']),e['fn'])(); nx=tl[tl.index(e)+1] if tl.index(e)+1<len(tl) else None; stop=(e['g0']+e['n']) if nx is not None else total; st=EN.encode(E,M,r,e['g0'],stop-e['g0'],fadefn(e)); a=np.array(st); stats[e['piece']]=dict(updates=len(a),hist=np.bincount(a[:,0],minlength=5).tolist(),tiles=int(a[:,1].sum()),seconds=e['n']/FPS); print('%-14s frames %6d  updates %6d  1/2/3/4: %s  mean tiles %.0f  %.0f s'%(e['piece'],e['n'],len(a),stats[e['piece']]['hist'][1:],a[:,1].mean(),time.time()-t0),flush=True)
        from show import _S; _S.clear()
    fr=EN.finish(E.out); np.save(OUT+f'group_{gr}.npy',fr[1:]); json.dump(dict(start=start,end=E.g,stats=stats),open(OUT+f'group_{gr}.json','w')); print('group',gr,'frames',start,'to',E.g,flush=True)
def assemble():
    """join the groups, drop in the sound, close the stream"""
    import pack; tl,total=timeline(); al=pack.blank(total); al['pal']=0; al['spal']=0; al['sidx']=0x80|48; al['pidx']=0x80|((np.arange(18)+1)%2*24)
    for gr in dict.fromkeys(e['group'] for e in tl):
        if not os.path.exists(OUT+f'group_{gr}.json'): print('no pictures yet for group',gr); continue
        j=json.load(open(OUT+f'group_{gr}.json')); fr=np.load(OUT+f'group_{gr}.npy'); a=j['start']; n=min(len(fr),total-a); al[a:a+n]=fr[:n]
        # the frame before a group opens video bank 1 and already carries that group's first three tiles (two identical full pictures start every group)
        k=int(np.flatnonzero(fr['vbk']==0)[0]); T=18*pack.TILES; al['vbk'][a-1]=1; al['dest'][a-1,T:]=fr['dest'][k,T:]; al['tile'][a-1,T:]=fr['tile'][k,T:]
    v=np.load(OUT+'nr50.npy'); w=np.load(OUT+'wave.npy'); al['nr50']=v[:total]; al['wave']=w[:total]; al['ahead'][:-1]=al['tile'][1:,0,:pack.R]; al['exit']=1; al['exit'][-1]=0; return al
if __name__=='__main__':
    c=sys.argv[1]
    if c=='list':
        tl,total=timeline(); [print('%-14s frame %6d  %5.1f s  at %d:%05.2f'%(e['piece'],e['g0'],e['n']/FPS,e['g0']/FPS//60,e['g0']/FPS%60)) for e in tl]; print('total frames',total,'= %.2f min'%(total/FPS/60),'joypad states',total*6889)
    if c=='sound':
        sys.path.insert(0,R_+'/audio'); import pipe; x=pcm(); print('pcm',x.shape,np.abs(x).max()); t0=time.time(); v,w,y=pipe.frames(x,cap_db=8,lam=.2); np.save(OUT+'nr50.npy',v); np.save(OUT+'wave.npy',w); np.save(OUT+'model.npy',y.astype('f2')); print('sound encoded in %.0f s'%(time.time()-t0),v.shape)
    if c=='pictures': [encode_group(g) for g in sys.argv[2:]]
