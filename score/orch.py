"""Small orchestrator: piano-score notes in, full orchestra out (MIDI -> MuseScore General soundfont -> hall)."""
import mido, numpy as np, os, subprocess, json, random
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/build'; os.makedirs(OUT,exist_ok=True)
SF='/usr/share/sounds/sf2/MuseScore_General_Full.sf2'
ASSET=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/ext/midi/MidiSheetMusic-Android/app/src/main/assets/Tchaikovsky__Nutcracker_-_%s.mid'
# name: bank, {articulation: program}, pan, volume, expression bank (0 = velocity only)
ST=dict(slow=49,fast=48,pizz=45,trem=44)
I={'vn1':(20,ST,34,100),'vn2':(25,ST,50,92),'va':(30,ST,74,96),'vc':(40,ST,88,100),'cb':(50,ST,98,100),
 'picc':(0,72,52,78),'fl':(0,73,54,96),'fl2':(0,73,48,88),'ob':(0,68,60,84),'eh':(0,69,58,92),'cl':(0,71,70,92),'cl2':(0,71,76,84),'bcl':(0,71,80,100),'bn':(0,70,74,92),'bn2':(0,70,80,88),
 'hn':(0,60,40,92),'hn2':(0,60,34,86),'tp':(0,56,82,76),'tp2':(0,56,86,70),'tb':(0,57,92,78),'tu':(0,58,96,84),'timp':(0,47,64,100),'harp':(0,46,24,104),'cel':(0,8,42,112),'glock':(0,9,44,70),'bells':(0,14,64,100),'perc':(128,48,70,96)}
EXPR={'slow':1,'trem':1}        # string sections: +1 bank; winds and brass: bank 17
WINDX={'fl','fl2','ob','eh','cl','cl2','bn','hn','hn2','bcl'}
RANGE=dict(vn1=(55,103),vn2=(55,100),va=(48,93),vc=(36,84),cb=(28,67),picc=(74,108),fl=(59,98),fl2=(59,98),ob=(58,91),eh=(52,84),cl=(50,94),cl2=(50,94),bcl=(34,79),bn=(34,76),bn2=(34,76),hn=(34,79),hn2=(34,79),tp=(54,86),tp2=(54,86),tb=(34,74),tu=(24,58),timp=(35,60),harp=(23,103),cel=(60,108),glock=(79,108),bells=(48,72))
def fold(inst,p):
    if inst not in RANGE: return p
    lo,hi=RANGE[inst]
    while p<lo: p+=12
    while p>hi: p-=12
    return p
class N:
    __slots__=('t','d','p','h','v')
    def __init__(s,t,d,p,h,v=80): s.t,s.d,s.p,s.h,s.v=t,d,p,h,v
    def copy(s,**k): n=N(s.t,s.d,s.p,s.h,s.v); [setattr(n,a,b) for a,b in k.items()]; return n
def load(path,names=None):
    m=mido.MidiFile(path); q=m.ticks_per_beat; out=[]; ti=0
    for t in m.tracks:
        nm=[x.name for x in t if x.type=='track_name']; nm=nm[0].split(':')[0] if nm else None
        if not any(x.type=='note_on' for x in t): continue
        h=(names[ti] if names else nm); ti+=1; a=0; on={}
        for x in t:
            a+=x.time
            if x.type=='note_on' and x.velocity>0: on.setdefault(x.note,[]).append((a,x.velocity))
            elif x.type in('note_off','note_on') and on.get(x.note):
                s,v=on[x.note].pop(0); out.append(N(s/q,max((a-s)/q,.05),x.note,h,v))
    return sorted(out,key=lambda n:(n.t,n.p))
def bars(ns,a,b,B,at=None):
    """bars a..b (1-based, inclusive) moved so that bar a starts at bar `at`"""
    lo,hi=(a-1)*B,b*B; sh=0 if at is None else (at-a)*B; return [n.copy(t=n.t+sh) for n in ns if lo-1e-6<=n.t<hi-1e-6]
def hand(ns,h): return [n for n in ns if n.h==h]
def groups(ns):
    g={}
    for n in ns: g.setdefault(round(n.t*96),[]).append(n)
    return [sorted(v,key=lambda n:n.p) for k,v in sorted(g.items())]
def top(ns): return [g[-1] for g in groups(ns)]
def bot(ns): return [g[0] for g in groups(ns)]
def rest(ns): return [n for g in groups(ns) for n in g[:-1]]            # all but the top
def upper(ns): return [n for g in groups(ns) for n in g[1:]]             # all but the bottom
def nth(ns,k): return [g[k] for g in groups(ns) if len(g)>abs(k)-(k<0)]
def rng(ns,lo=0,hi=127): return [n for n in ns if lo<=n.p<=hi]
def between(ns,a,b): return [n for n in ns if a-1e-6<=n.t<b-1e-6]
def longs(ns,d): return [n for n in ns if n.d>=d]
def shorts(ns,d): return [n for n in ns if n.d<d]
class Piece:
    def __init__(s,name,B,bpm,lead=.35,tail=2.2): s.name,s.B,s.bpm,s.lead,s.tail=name,B,bpm,lead,tail; s.ev=[]; s.tm=[(0,bpm)]; s.marks=[]; s.rng=random.Random(name); s.endbeat=0
    def tempo(s,bar,bpm): s.tm.append(((bar-1)*s.B,bpm))
    def ramp(s,b0,b1,x0,x1,steps=12):
        for i in range(steps+1): s.tm.append((((b0-1)+(b1-b0)*i/steps)*s.B,x0+(x1-x0)*i/steps))
    def mark(s,bar,label): s.marks.append(((bar-1)*s.B,label))
    def add(s,inst,ns,vel=80,art=None,oct=0,st=None,d=None,swell=False,acc=True,shift=0):
        """vel: number, or (v0,v1) for a crescendo over the passage. st: length factor"""
        if not ns: return
        t0=min(n.t for n in ns); t1=max(n.t for n in ns)+1e-6
        for n in ns:
            v=vel if not isinstance(vel,tuple) else vel[0]+(vel[1]-vel[0])*(n.t-t0)/(t1-t0)
            beat=n.t%s.B; v=v*(1.0+(.07 if acc and beat<1e-3 else 0)-(.05 if acc and abs(beat-round(beat))>.01 else 0)); dd=d if d else n.d*(st if st else 1.0)
            p=fold(inst,n.p+12*oct+shift)
            s.ev.append([n.t,dd,p,v,inst,art,swell]); s.endbeat=max(s.endbeat,n.t+n.d)
    def hit(s,inst,p,beats,vel,d=.4): 
        for b in beats: s.ev.append([b,d,p,vel,inst,None,False]); s.endbeat=max(s.endbeat,b+.2)
    def clock(s):
        tm=sorted(s.tm,key=lambda x:x[0]); tm2=[]
        for b,x in tm:
            if tm2 and abs(tm2[-1][0]-b)<1e-9: tm2[-1]=(b,x)
            else: tm2.append((b,x))
        bb=[x[0] for x in tm2]; sec=[0.0]
        for i in range(1,len(tm2)): sec.append(sec[-1]+(tm2[i][0]-tm2[i-1][0])*60/tm2[i-1][1])
        def f(b):
            i=max(0,np.searchsorted(bb,b+1e-9)-1); return sec[i]+(b-bb[i])*60/tm2[i][1]
        return f
    def render(s,gain=.5,quick=False):
        f=s.clock(); chan={}; tracks={}; total=s.lead+f(s.endbeat)+s.tail
        def ch(inst,art,expr):
            k=(inst,art,expr)
            if k not in chan:
                i=len(chan); port,c=divmod(i,15); c=c if c<9 else c+1; chan[k]=(port,c); b,pr,pan,vol=I[inst]
                if isinstance(pr,dict): pr=pr[art or 'fast']; b=b+1 if expr else b
                elif expr: b=17
                tr=[(0,mido.MetaMessage('midi_port',port=port)),(0,mido.Message('control_change',channel=c,control=0,value=b if b<128 else 0)),(0,mido.Message('program_change',channel=c,program=pr if b<128 else 48)),
                    (0,mido.Message('control_change',channel=c,control=7,value=vol)),(0,mido.Message('control_change',channel=c,control=10,value=pan)),(0,mido.Message('control_change',channel=c,control=91,value=0)),(0,mido.Message('control_change',channel=c,control=93,value=0))]
                tracks[k]=tr
            return tracks[k],chan[k][1]
        env={}
        seen={}
        for t,d,p,v,inst,art,sw in sorted(s.ev,key=lambda e:(e[0],-e[3])):
            p=fold(inst,p)
            if not 12<=p<=115: continue
            k0=(inst,art,p,round(t*48))
            if k0 in seen and inst!='perc': continue
            seen[k0]=1
            a=s.lead+f(t); b=s.lead+f(t+d); isstr=isinstance(I[inst][1],dict); art=art or ('fast' if isstr else None); expr=(isstr and art in EXPR) or (inst in WINDX and sw)
            tr,c=ch(inst,art,expr); a+=s.rng.gauss(0,.006); a=max(0,a); vv=int(np.clip(v+s.rng.gauss(0,2.5),12,122))
            if art=='pizz': b=a+max(.35,b-a)
            b=max(b,a+.05)
            if inst=='perc':
                tr.append((a,mido.Message('note_on',channel=9 if False else c,note=p,velocity=vv))); tr.append((a+.3,mido.Message('note_off',channel=c,note=p))); continue
            if expr:
                L=b-a; g=env.setdefault((inst,art),[]); 
                g.append((a-.01,vv*(.82 if L>.6 else .95)))
                if L>.6: g+= [(a+min(.45*L,.9),vv*1.06),(b-.06,vv*.86)]
                tr.append((a,mido.Message('note_on',channel=c,note=p,velocity=100)))
            else: tr.append((a,mido.Message('note_on',channel=c,note=p,velocity=vv)))
            tr.append((b,mido.Message('note_off',channel=c,note=p)))
        for (inst,art),pts in env.items():
            tr,c=ch(inst,art,True); pts.sort(); T=np.array([x[0] for x in pts]); V=np.array([x[1] for x in pts]); grid=np.arange(max(0,T[0]-.02),T[-1]+.05,.03); y=np.interp(grid,T,V); k=np.hanning(7); k/=k.sum(); y=np.convolve(np.pad(y,3,'edge'),k,'valid'); last=-1
            for g,q in zip(grid,y):
                q=int(np.clip(q,1,127))
                if q!=last: tr.append((g,mido.Message('control_change',channel=c,control=2,value=q))); last=q
        m=mido.MidiFile(ticks_per_beat=480); t0=mido.MidiTrack(); t0.append(mido.MetaMessage('set_tempo',tempo=480000)); m.tracks.append(t0)     # 1 tick = 1 ms
        for k,tr in tracks.items():
            mt=mido.MidiTrack(); last=0; pri={'note_off':0}
            tr=sorted(tr,key=lambda e:(round(e[0]*1000),0 if e[1].type=='midi_port' else 1 if e[1].type in('control_change','program_change') else 2 if e[1].type=='note_off' else 3))
            for a,x in tr: a=int(round(a*1000)); mt.append(x.copy(time=max(0,a-last))); last=max(last,a)
            m.tracks.append(mt)
        end=mido.MidiTrack(); end.append(mido.Message('control_change',channel=0,control=3,value=0,time=int(total*1000))); m.tracks.append(end)
        mp=f'{OUT}/{s.name}.mid'; m.save(mp); wav=f'{OUT}/{s.name}_dry.wav'
        subprocess.run(['fluidsynth','-ni','-q','-g',str(gain),'-r','44100','-R','0','-C','0','-o','synth.midi-channels=%d'%(16*(1+(len(chan)-1)//15)),'-o','synth.polyphony=1024','-o','synth.cpu-cores=2','-F',wav,SF,mp],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        s.total=total; s.beats=[(float(b),float(s.lead+f(b))) for b in np.arange(0,s.endbeat+.01,.5)]; s.chan=chan
        json.dump(dict(name=s.name,B=s.B,total=total,beats=s.beats,marks=[(s.lead+f(b),l,b/s.B+1) for b,l in sorted(s.marks)]),open(f'{OUT}/{s.name}.json','w')); return wav,total
def hall(seconds=1.9,sr=44100,seed=7):
    """synthetic concert-hall response: early reflections plus frequency-dependent decaying noise"""
    r=np.random.default_rng(seed); n=int(seconds*1.3*sr); t=np.arange(n)/sr; out=np.zeros((n,2)); from scipy.signal import butter,sosfilt
    for c in range(2):
        for lo,hi,rt,g in ((60,250,2.1,.9),(250,1000,2.0,1.0),(1000,3500,1.6,.75),(3500,9000,.95,.4)):
            x=sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),r.standard_normal(n)); out[:,c]+=g*x*10**(-3*t/rt)
        out[:int(.018*sr),c]*=0
        for k in range(14): d=.012+.07*r.random()**1.3; out[int(d*sr),c]+=r.choice([-1,1])*9*np.exp(-d*14)
    out*=np.minimum(1,t/.03)[:,None]*.7+.3; return out/np.sqrt((out**2).sum(0)).mean()
def finish(wav,total,wet=.42,target=-21.0,sr=44100):
    from scipy.io import wavfile; from scipy.signal import fftconvolve
    r,x=wavfile.read(wav); x=x.astype(np.float64)/32768; n=int(total*sr); x=x[:n] if len(x)>=n else np.vstack([x,np.zeros((n-len(x),2))])
    h=hall(); y=x+wet*np.stack([fftconvolve(x[:,c]*.75+x[:,1-c]*.25,h[:,c])[:n] for c in range(2)],1)
    fo=int(.9*sr); y[-fo:]*=np.cos(np.linspace(0,np.pi/2,fo))[:,None]**2; return y
