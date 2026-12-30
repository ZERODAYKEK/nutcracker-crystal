"""Renders the parts of the film, joins them and lays the captured sound under them.
build.py full <part|all|join>     build.py short"""
import sys, os, json, subprocess, numpy as np
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[R_+'/video',R_+'/show']
import compose as V, sound as A
TAG=os.environ.get('TAG','final'); FPS=60; SR=48000; TICK=V.TICK; SRC=V.SRC; OUT=V.OUT
cap=V.Capture(TAG); tl=V.PR.timeline()[0]; off=cap.show0+V.SHOW_OFF(cap)
def at(piece,t):
    """picture that shows second t of a movement"""
    e=[q for q in tl if q['piece']==piece][0]; return off+e['g0']+int(round(t*SRC))
def film(i):
    """film frame, counted from picture 0, at which picture i comes up"""
    return int(np.ceil((cap.tick[i]-cap.tick[0])/TICK*FPS-1e-6))
def plan():
    """[(name, kind, first picture of the run, offset in film frames, film frames)]. route, show and epilogue are one unbroken run from power-on"""
    P=[('s0_open','open',at('04_snow',205.4),0,int(10.2*FPS))]; c=[0,film(cap.show0)]+[film(off+e['g0']-int(e['gap']*.45)) for e in tl[1:]]+[film(cap.epi0),film(cap.n-1)+1]
    names=[('s1_route','route')]+[('s2_%02d'%k,'show') for k in range(len(tl))]+[('s3_alph','epi')]; P+=[(a,k,0,x,y-x) for (a,k),x,y in zip(names,c[:-1],c[1:])]
    P.append(('s9_credits','credits',at('10_sugarplum',9.07),0,int(11*FPS))); return P
def render(name):
    _,kind,a,j0,n=[q for q in plan() if q[0]==name][0]
    if kind=='open': r=V.cold_open(cap,name,dur=n/FPS)[1]
    elif kind=='credits': r=V.outro(name,n/FPS)[1]
    else: r=V.scene(name,cap,a,kind,n,j0,fout=(1.0 if kind=='epi' else 0))[1]
    assert r==n,(name,r,n); print(name,n,'frames',flush=True)
def gains():
    """film level of the show and of the game's own sound"""
    return json.load(open(R_+'/video/levels.json'))
def clip(x,a,n,fi=.006,fo=.006,j0=0):
    """captured sound for n film frames, from film frame j0 of a run that starts at picture a"""
    s=int(round(cap.tick[a]/TICK*SR))+int(round(j0/FPS*SR)); m=int(round(n/FPS*SR)); y=np.zeros((m,2),'f4'); q=x[s:s+m]; y[:len(q)]=q
    for k,w in ((max(int(fi*SR),1),0),(max(int(fo*SR),1),1)): r=np.linspace(0,1,k)[:,None]; y[-k:]*=r[::-1] if w else 1; y[:k]*=1 if w else r
    return y
def limit(y,top=.84,look=.004,rel=.06):
    """holds the loudest peaks under `top`. the gain moves on a 1 ms grid and starts falling before the peak arrives"""
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    k=SR//1000; m=len(y)//k; pk=np.abs(y[:m*k]).reshape(m,k*2).max(1); g=np.minimum(1,top/np.maximum(pk,1e-6)); a=int(look*1000); g=uniform_filter1d(minimum_filter1d(g,2*a+1),2*a+1); r=int(rel*1000); h=g[::-1].copy(); g=np.minimum(g,uniform_filter1d(minimum_filter1d(g,r),r+1)*.35+g*.65)
    G=np.interp((np.arange(len(y),dtype='f4')+.5)/k-.5,np.arange(m),g).astype('f4'); return np.clip(y*G[:,None],-.97,.97),float(20*np.log10(g.min())),float((g<.99).mean())
def track():
    """route, show and epilogue are one unbroken piece of captured sound; only its level changes, in the silence at either end of the show"""
    x=A.load(TAG); g=gains(); P=plan(); o=[clip(x,P[0][2],P[0][4],.01,.6)*g['show']]; run=[q for q in P if q[1] in('route','show','epi')]; n=sum(q[4] for q in run); y=clip(x,0,n,.01,1.0); T=lambda i:(cap.tick[i]-cap.tick[0])/TICK
    a,b=T(cap.show0),T(cap.epi0); f=T(off); ts=[0,a-.02,a+.08,f+.08,f+.40,b-.10,b+.10,n/FPS]; lv=[g['game'],g['game'],g['game']*.25,g['game']*.25,g['show'],g['show'],g['game'],g['game']]      # the sound chip clicks once when the player switches it on, at f
    e=np.interp(np.arange(len(y),dtype='f4')/SR,ts,lv).astype('f4'); y*=e[:,None]; o+=[y,clip(x,P[-1][2],P[-1][4],.4,1.6)*g['show']*.8]; o=np.concatenate(o); z,db,share=limit(o); print('loudest peak held back by %.1f dB; limiter active %.1f%% of the time'%(-db,share*100)); return z
def wav(y,path):
    import wave; q=np.clip(np.round(y*32767),-32768,32767).astype('<i2'); w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(q.tobytes()); w.close()
def join(parts,y,out):
    l=OUT+'_list.txt'; open(l,'w').write(''.join(f"file '{OUT}{p}.mp4'\n" for p in parts)); wav(y,OUT+'_track.wav'); t=OUT+'_join.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',l,'-i',OUT+'_track.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-shortest',t],check=True); os.replace(t,out); print(out,os.path.getsize(out)//1000000,'MB')
# ---- the short cut, under 2:20
SPEED=[1.8,2.0,3.4,3.0,2.8,4.2,2.2,3.4,3.1]                                       # seconds of film for each of the nine steps
BEST=[('01_overture',.0,4.75),('02_march',.35,6.84),('03_midnight',10.6,19.7),('04_snow',235.84,244.4),('05_coffee',34.4,40.4),('06_tea',12.71,16.85),('07_trepak',6.1,11.96),('08_marzipan',44.97,50.11),('09_flowers',73.1,82.5),('10_sugarplum',8.0,17.64),('11_bows',22.34,29.4)]
ALPH=[]                                                                           # filled from video/alph.json: [first picture, seconds]
def short_plan():
    P=[('x0_open','open',at('04_snow',205.8),6.6,1.)]; T=[q[0] for q in V.STEPS]+[cap.tick[cap.show0]/TICK]
    for k,d in enumerate(SPEED): P.append(('x1_%d'%k,'route',int(np.searchsorted(cap.tick,T[k]*TICK)),d,(T[k+1]-T[k])/d))
    P+=[('x2_%02d'%k,'show',at(p,a),b-a,1.) for k,(p,a,b) in enumerate(BEST)]; P+=[('x3_%d'%k,'epi',int(a),d,1.) for k,(a,d) in enumerate(json.load(open(R_+'/video/alph.json')))]; P.append(('x9_end','end',0,5.2,1.)); return [(a,b,c,int(round(d*FPS)),e) for a,b,c,d,e in P]
def short_render(names=None):
    for name,kind,a,n,sp in short_plan():
        if names and name not in names: continue
        if kind=='open': V.cold_open(cap,name,local=205.8,dur=n/FPS,cues=(1.3,3.7))
        elif kind=='end': V.endcard(name,[('r',96,V.CREAM,'The full show is 27 minutes long.',34),('l',40,(222,206,196),'Music by P. I. Tchaikovsky. Sets, dancers, choreography and orchestration made for this.',20),('l',40,(222,206,196),'Built on the ideas of Lazy Chill Zone, CasualPokePlayer, gifvex, MrWint and pret.',0)],n/FPS)
        else: V.scene(name,cap,a,kind,n,0,sp,small='Three minutes of button presses, sped up' if kind=='route' else None,fin=.12 if kind=='show' else 0,fout=.12 if kind=='show' else 0)
        print(name,n,flush=True)
def short_track():
    """each excerpt keeps its own sound; the sped-up presses run under the end of the Trepak, so that its last chord lands on the jump"""
    x=A.load(TAG); g=gains(); P=short_plan(); o=[]; r=sum(q[3] for q in P if q[1]=='route'); end=TREPAK_END; done=False
    for name,kind,a,n,sp in P:
        if kind=='route':
            if not done: o.append(clip(x,at('07_trepak',end-r/FPS+.35),r,.08,.25)*g['show']); done=True
        elif kind=='show': o.append(clip(x,a,n,.03,.12)*g['show'])
        elif kind=='open': o.append(clip(x,a,n,.01,.4)*g['show'])
        elif kind=='epi': o.append(clip(x,a,n,.05,.12)*g['game'])
        else: o.append(clip(x,at('10_sugarplum',17.64),n,.1,1.4)*g['show']*.7)
    z,db,share=limit(np.concatenate(o)); print('limiter: up to %.1f dB, %.1f%% of the time'%(-db,share*100)); return z
TREPAK_END=56.6
if __name__=='__main__':
    c=sys.argv[1]
    if c=='plan': [print(q,'%.1f s'%(q[4]/FPS)) for q in plan()]; print('total %.1f s'%(sum(q[4] for q in plan())/FPS))
    if c=='full':
        if sys.argv[2]=='join': join([q[0] for q in plan()],track(),OUT+'nutcracker-full.mp4')
        else: [render(n) for n in ([q[0] for q in plan()] if sys.argv[2]=='all' else sys.argv[2:])]
    if c=='short':
        if len(sys.argv)>2 and sys.argv[2]=='plan': q=short_plan(); [print(v,'%.2f s'%(v[3]/FPS)) for v in q]; print('total %.1f s'%(sum(v[3] for v in q)/FPS))
        elif len(sys.argv)>2 and sys.argv[2]=='join': join([q[0] for q in short_plan()],short_track(),OUT+'nutcracker-short.mp4')
        else: short_render(sys.argv[2:])
