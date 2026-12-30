"""Skeleton, ballet positions, steps. A Dancer paints moves onto per-channel time lines, then solve() turns them into joints."""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import lfilter
FPS=4194304*2/140448/1.0     # double-speed ticks: 8388608/140448 = 59.7275 frames per second
D2R=np.pi/180
def A(*x): return np.array(x,dtype=np.float64)
def unit(a): a=np.asarray(a,float); return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
# ---- limbs: (dir[out,forward,up], length fraction, pole[3], end direction[3]) = 10 numbers
def L(d,l,p,e): return np.concatenate([unit(d),[l],unit(p),unit(e)])
ARM=dict(
 low=L((.09,.30,-.95),.962,(.95,-.35,.1),(-.50,.36,-.79)), rest=L((.13,.06,-.99),.965,(.4,-.9,0),(.02,.15,-.98)),
 first=L((-.16,.93,-.22),.80,(1,.1,-.25),(-.93,.30,-.05)), second=L((.95,.27,-.10),.955,(0,-.75,.35),(.86,.42,-.25)),
 demi=L((.72,.42,-.55),.94,(.3,-.8,.2),(.70,.45,-.55)), fifth=L((.06,.22,.97),.915,(1,-.15,.1),(-.72,.10,.55)), fifthopen=L((.42,.16,.89),.95,(.8,-.6,0),(.30,.10,.94)),
 arabF=L((.12,.98,.14),.992,(.6,0,-.7),(.05,.99,-.05)), arabS=L((.96,-.22,.06),.985,(0,-.2,-1),(.93,-.25,-.12)), arabB=L((.62,-.75,-.12),.985,(.2,0,-1),(.6,-.75,-.25)), up=L((.10,.10,.99),.992,(.9,-.3,0),(.05,.08,.99)), vee=L((.62,.10,.78),.985,(.5,-.8,0),(.60,.08,.80)),
 hip=L((.42,.10,-.90),.60,(1,-.35,0),(-.75,.45,-.35)), cross=L((-.35,.55,-.60),.55,(.8,.1,-.6),(-.95,.10,.30)), fold=L((-.30,.72,.06),.60,(.9,.2,-.1),(-.98,.12,-.05)), pray=L((-.30,.75,-.25),.62,(.9,-.1,-.5),(-.25,.35,.90)),
 fwd=L((.02,.99,-.02),.985,(.7,0,-.7),(0,.99,-.1)), back=L((.10,-.55,-.83),.975,(.2,.6,-.3),(.05,-.6,-.8)), sidelow=L((.62,.12,-.78),.975,(.2,-.9,0),(.80,.15,-.55)), flex=L((.80,.25,.25),.70,(.4,-.3,-.8),(-.10,.10,.98)), flexlow=L((.80,.25,-.35),.70,(.3,-.3,.85),(.15,.10,-.98)),
 offer=L((.20,.88,-.22),.93,(.7,-.1,-.6),(.05,.90,.30)), invite=L((.55,.80,.05),.95,(.4,-.2,-.8),(.45,.80,.22)), heart=L((-.42,.60,-.32),.50,(.9,-.2,-.4),(-.9,.05,.35)), shade=L((.28,.62,.62),.62,(1,0,-.1),(-.9,-.1,.25)), wrist=L((-.28,.70,.40),.66,(1,.1,-.2),(-.6,.0,.8)), chin=L((-.12,.55,.10),.48,(.8,.0,-.7),(-.35,-.1,.9)),
 hold=L((-.02,.90,-.30),.70,(.8,-.2,-.6),(-.4,.75,.2)), fluteL=L((-.50,.66,.30),.60,(1,.2,-.5),(-.55,-.10,.60)), fluteR=L((.34,.55,.42),.62,(1,-.2,-.5),(-.50,.15,.75)), waistF=L((-.05,.86,-.42),.86,(.9,-.2,-.2),(-.2,.9,-.1)), hoop=L((.50,.30,.81),.93,(.8,-.5,0),(.1,.1,.99)), hooplow=L((.52,.50,-.69),.93,(.6,-.7,0),(.3,.4,-.86)))
LEG=dict(
 stand=L((.015,0,-1),.997,(.62,.78,0),(.62,.78,-.10)), par=L((.02,0,-1),.995,(.05,1,0),(.12,.99,-.10)), fifF=L((-.075,.075,-1),.997,(.75,.65,0),(.88,.46,-.10)), fifB=L((-.075,-.075,-1),.997,(.75,.65,0),(.88,.46,-.10)),
 pointe=L((-.075,.03,-1),1.0,(.8,.6,0),(.03,.06,-1)), pointeB=L((-.075,-.04,-1),1.0,(.8,.6,0),(.03,.02,-1)), demi=L((.0,0,-1),.90,(.80,.60,0),(.68,.72,-.10)), plie=L((.03,0,-1),.84,(.82,.57,0),(.70,.70,-.10)), deep=L((.10,.05,-1),.52,(.86,.50,0),(.45,.30,-.85)),
 tenF=L((.02,.48,-.87),1.0,(.5,.8,.2),(.05,.72,-.69)), tenS=L((.52,.06,-.85),1.0,(.4,.8,.2),(.72,.08,-.69)), tenB=L((.06,-.48,-.87),1.0,(.8,-.2,.2),(.10,-.70,-.70)), ronF=L((.02,.62,-.60),1.0,(.5,.8,.4),(.02,.80,-.55)),
 passe=L((-.17,.13,-.97),.52,(1,.18,.05),(-.18,.02,-.98)), coupe=L((-.13,.10,-.98),.86,(1,.35,0),(-.06,.06,-1)), coupeB=L((-.12,-.14,-.98),.86,(1,.1,0),(-.05,-.12,-1)),
 arab=L((.03,-.985,.13),1.0,(.9,-.1,-.5),(.02,-.98,.16)), arablow=L((.04,-.80,-.60),1.0,(.9,-.1,-.3),(.03,-.85,-.50)), penche=L((.03,-.42,.90),1.0,(.9,-.3,-.3),(.02,-.42,.90)), attB=L((.26,-.90,.10),.76,(.97,-.15,.0),(-.55,-.70,.35)), attF=L((.05,.90,.05),.78,(.95,.25,-.1),(-.40,.80,.25)),
 devS=L((.90,.18,.38),1.0,(.2,.5,.8),(.90,.18,.38)), secS=L((.985,.12,.02),1.0,(.1,.6,.8),(.985,.12,.02)), devF=L((.04,.93,.36),1.0,(.7,.1,.7),(.04,.93,.36)), batF=L((.03,.99,.06),1.0,(.7,.1,.7),(.03,.99,.06)), high=L((.42,.22,.88),1.0,(.6,.5,-.2),(.42,.22,.88)),
 jetF=L((.03,.99,.03),1.0,(.7,.1,.7),(.03,.99,.0)), jetB=L((.05,-.985,.06),1.0,(.9,-.1,-.5),(.03,-.98,.05)), tuckF=L((.10,.78,-.42),.52,(.35,.80,.45),(.05,.30,-.95)), tuckB=L((.08,-.32,-.94),.56,(.3,.95,0),(.02,-.80,-.45)),
 squat=L((.22,.18,-.96),.40,(.62,.78,0),(.40,.50,-.76)), kick=L((.05,.97,-.12),1.0,(.5,.2,.8),(.02,.75,.66)), kickS=L((.90,.30,-.12),1.0,(.3,.5,.8),(.80,.30,.52)), heelF=L((.05,.50,-.86),1.0,(.4,.8,.2),(.05,.62,.78)), heelS=L((.52,.18,-.83),1.0,(.3,.8,.2),(.50,.25,.83)), split=L((.80,.44,.40),1.0,(.3,.6,.7),(.80,.44,.40)),
 kneelF=L((.10,.52,-.85),.735,(.20,.98,.1),(.05,.99,-.08)), kneelB=L((.02,-.52,-.855),.66,(.12,.99,0),(.02,-.95,-.30)), wide=L((.30,.05,-.95),.985,(.6,.8,0),(.72,.68,-.10)), widep=L((.42,.05,-.90),.90,(.8,.6,0),(.75,.65,-.10)), march=L((.03,.62,-.40),.70,(.1,.9,.6),(.02,.35,-.94)), lifted=L((-.03,.10,-1),1.0,(.7,.6,0),(.0,.12,-1)), fishB=L((.05,-.80,.60),.985,(.9,-.2,-.3),(.02,-.75,.66)), fishC=L((.02,-.72,.45),.60,(.95,-.2,-.2),(-.5,-.3,.8)))
CH=dict(pel=3,che=3,hea=3,aL=10,aR=10,lL=10,lR=10,jmp=1,pos=2,hdg=1,lift=1,tip=2)   # tip: whole-body pitch/roll in the air (lifts, barrel turns)
def ease(u,k='s'):
    u=np.clip(u,0,1)
    if k=='s': return u*u*u*(u*(6*u-15)+10)
    if k=='o': return 1-(1-u)**2.4
    if k=='i': return u**2.2
    if k=='l': return u
    if k=='c': return .5-.5*np.cos(np.pi*u)
    return u
class Dancer:
    def __init__(s,T,fps=FPS,scale=1.0,male=False,child=False,x=0,y=0,h=0,seed=0):
        s.T=T; s.fps=fps; s.sc=scale; s.male=male; s.child=child; s.v={k:np.zeros((T,n)) for k,n in CH.items()}; s.mods=[]; s.sm=.045
        s.v['aL'][:]=ARM['low']; s.v['aR'][:]=ARM['low']; s.v['lL'][:]=LEG['stand']; s.v['lR'][:]=LEG['stand']; s.v['pos'][:]=(x,y); s.v['hdg'][:]=h; s.rng=np.random.default_rng(seed+17); s.extra={}
        s.hide=np.zeros(T,bool); s.prop={}
        s.dim=dict(thigh=.440,shin=.432,foot=.165,hipw=.082,hipz=-.03,wa=.175,ch=.150,nk=.160,shw=.160,shz=.110,ua=.265,fa=.240,hand=.165,h1=.085,h2=.075)
        if male: s.dim.update(shw=.195,hipw=.085,ua=.285,fa=.260,hand=.175,wa=.185,ch=.160)
        if child: s.dim.update(thigh=.36,shin=.35,foot=.15,wa=.155,ch=.135,nk=.14,ua=.225,fa=.205,hand=.14,shw=.145,h1=.080,h2=.090)
    def f(s,t): return int(np.clip(round(t*s.fps),0,s.T))
    def to(s,ch,val,t0,t1,e='s'):
        """move channel to val between times t0 and t1, hold afterwards"""
        a=s.v[ch]; i0,i1=s.f(t0),max(s.f(t1),s.f(t0)+1); 
        if i0>=s.T: return s
        st=a[max(i0-1,0)].copy(); val=np.atleast_1d(np.asarray(val,float)); n=min(i1,s.T)-i0; u=ease((np.arange(n)+1)/(i1-i0),e)[:,None]; w=st+(val-st)*u
        if len(val)==10:                                      # limbs swing on arcs, not chords
            for o in (0,4,7):
                p,q=unit(st[o:o+3]),unit(val[o:o+3]); c=np.clip(p@q,-1,1); th=np.arccos(c)
                if th>2.9: q=unit(q+A(.3,.2,0)); th=np.arccos(np.clip(p@q,-1,1))
                w[:,o:o+3]=((np.sin((1-u)*th)*p+np.sin(u*th)*q)/np.sin(th)) if th>1e-3 else q
        a[i0:i0+n]=w; a[i0+n:]=val; return s
    def pose(s,t0,t1,e='s',**k):
        """k: aL/aR/arms, lL/lR/legs by name or vector; pel/che/hea in degrees (yaw,pitch,roll)"""
        for c,x in k.items():
            if c=='arms': s.pose(t0,t1,e,aL=x,aR=x); continue
            if c=='legs': s.pose(t0,t1,e,lL=x,lR=x); continue
            if isinstance(x,str): x=(ARM if c[0]=='a' else LEG)[x]
            if c in('pel','che','hea','tip'): x=np.array(x,float)*D2R
            s.to(c,x,t0,t1,e)
        return s
    def go(s,x,y,t0,t1,e='c'): return s.to('pos',(x,y),t0,t1,e)
    def face(s,deg,t0,t1,e='s',spin=0):
        cur=s.v['hdg'][max(s.f(t0)-1,0)][0]; tgt=deg*D2R; tgt=cur+(tgt-cur+np.pi)%(2*np.pi)-np.pi+spin*2*np.pi; return s.to('hdg',tgt,t0,t1,e)
    def jump(s,t0,t1,h):
        i0,i1=s.f(t0),s.f(t1); n=max(i1-i0,1); u=np.arange(n)/n; a=s.v['jmp'][i0:i1,0]; a[:]=np.maximum(a,(4*u*(1-u)*h)[:len(a)]); return s
    def pathfn(s,fn,t0,t1,face=True,lead=.12):
        """follow fn(u in 0..1)->x,y ; optionally face along the path"""
        i0,i1=s.f(t0),s.f(t1); u=(np.arange(i1-i0)+1)/max(i1-i0,1); x,y=fn(u); s.v['pos'][i0:i1]=np.stack([x,y],1); s.v['pos'][i1:]=(x[-1],y[-1])
        if face:
            dx,dy=np.gradient(x),np.gradient(y); h=np.unwrap(np.arctan2(dx,-dy)); cur=s.v['hdg'][max(i0-1,0)][0]; h=h+2*np.pi*np.round((cur-h[0])/(2*np.pi)); w=np.clip(np.arange(len(h))/(.35*s.fps),0,1); h=cur*(1-w)+h*w if len(h) else h; s.v['hdg'][i0:i1,0]=h; s.v['hdg'][i1:]=h[-1]
        return s
    def spin(s,t0,t1,turns,spot=True,e='c'):
        i0,i1=s.f(t0),s.f(t1); n=i1-i0; 
        if n<=0: return s
        u=ease(np.arange(1,n+1)/n,e); th=u*turns*2*np.pi; base=s.v['hdg'][max(i0-1,0),0]; s.v['hdg'][i0:i1,0]=base+th; s.v['hdg'][i1:]=base+turns*2*np.pi
        if spot:
            q=np.abs(th)%(2*np.pi)/(2*np.pi); sg=np.sign(turns); hy=np.where(q<.24,-q*2*np.pi,np.where(q>.62,(1-q)*2*np.pi,(-.24+(q-.24)/.38*.62)*2*np.pi)); s.mods.append(('head',i0,i1,np.clip(hy,-1.5,1.5)*sg))
        return s
    def bourree(s,t0,t1,rate=9.0,amp=.05): s.mods.append(('bourree',s.f(t0),s.f(t1),rate,amp)); return s
    def gait(s,times,style='walk',first=0,lift=.10,side=.085,plant=.62,turnout=.35,rel=None,bend=.985):
        s.mods.append(('gait',list(times),style,first,lift,side,plant,turnout,rel,bend)); return s
    def breathe(s,amp=1.0,rate=.28): s.mods.append(('breathe',amp,rate)); return s
    def shake(s,t0,t1,ch,idx,amp,rate): s.mods.append(('shake',s.f(t0),s.f(t1),ch,idx,amp,rate)); return s
    # ---------------------------------------------------------------- solve
    def solve(s):
        T,fps=s.T,s.fps; v={k:gaussian_filter1d(a,(s.sm if k not in('pos','hdg','jmp') else .02 if k=='jmp' else .05)*fps,axis=0,mode='nearest') for k,a in s.v.items()}; k=s.sc; d=s.dim; t=np.arange(T)/fps
        # drag: hands trail the arms, head trails the chest slightly
        for c in('aL','aR'): 
            a=v[c]; vel=np.gradient(a[:,:3],axis=0)*fps; vel=gaussian_filter1d(vel,.05*fps,axis=0); a[:,7:10]=unit(unit(a[:,7:10])-vel*.16); a[:,:3]=unit(a[:,:3]); a[:,4:7]=unit(a[:,4:7])
        for c in('lL','lR'): a=v[c]; a[:,:3]=unit(a[:,:3]); a[:,4:7]=unit(a[:,4:7]); a[:,7:10]=unit(a[:,7:10])
        pos,hd=v['pos'],v['hdg'][:,0]; gaits=[m for m in s.mods if m[0]=='gait']
        for m in s.mods:
            if m[0]=='head': v['hea'][m[1]:m[2],0]+=m[3][:T-m[1]]
            if m[0]=='breathe': p=s.rng.random()*6; b=np.sin(2*np.pi*m[2]*t+p); v['che'][:,1]+=-.018*m[1]*b; v['hea'][:,1]+=.010*m[1]*b; v['hea'][:,0]+=.03*m[1]*np.sin(2*np.pi*m[2]*.37*t+p*2)
            if m[0]=='bourree':
                i0,i1=m[1],min(m[2],T); q=2*np.pi*m[3]*t[i0:i1]; w=np.clip(np.minimum(np.arange(i1-i0),i1-i0-1-np.arange(i1-i0))/(.12*fps),0,1)
                for c,g in(('lL',1),('lR',-1)): a=v[c][i0:i1]; a[:,1]+=g*m[4]*np.sin(q)*w; a[:,3]-=.022*np.maximum(0,np.sin(q)*g)*w; a[:,:3]=unit(a[:,:3])
            if m[0]=='shake': i0,i1=m[1],min(m[2],T); v[m[3]][i0:i1,m[4]]+=m[5]*np.sin(2*np.pi*m[6]*t[i0:i1])
        fw=np.stack([np.sin(hd),-np.cos(hd),0*hd],1); rt=np.stack([-np.cos(hd),-np.sin(hd),0*hd],1); up=np.tile(A(0,0,1),(T,1)); root=np.stack([rt,fw,up],1)      # rows: x,y,z axes
        def rot(F,yaw,pitch,roll):
            x,y,z=F[:,0],F[:,1],F[:,2]; c,q=np.cos(yaw)[:,None],np.sin(yaw)[:,None]; x,y=x*c+y*q,y*c-x*q       # yaw>0 turns to the dancer's left ... (x right, y forward)
            c,q=np.cos(pitch)[:,None],np.sin(pitch)[:,None]; y,z=y*c-z*q,z*c+y*q                                # pitch>0 bends forward
            c,q=np.cos(roll)[:,None],np.sin(roll)[:,None]; z,x=z*c+x*q,x*c-z*q                                  # roll>0 leans to the right
            return np.stack([x,y,z],1)
        tip=v['tip']; root2=rot(root,0*hd,tip[:,0],tip[:,1]) if np.abs(tip).max()>1e-4 else root
        Fp=rot(root2,v['pel'][:,0],v['pel'][:,1],v['pel'][:,2]); Fc=rot(Fp,v['che'][:,0],v['che'][:,1],v['che'][:,2]); hy=v['hea']; Fh=rot(Fc,hy[:,0],hy[:,1]-.35*(v['pel'][:,1]*0+v['che'][:,1])*0,hy[:,2])
        P=np.zeros((T,3)); P[:,:2]=pos; J=np.zeros((T,21,3)); wx=lambda F,a,b,c:F[:,0]*a+F[:,1]*b+F[:,2]*c
        wai=P+Fp[:,2]*d['wa']*k; che=wai+Fc[:,2]*d['ch']*k; nec=che+Fc[:,2]*d['nk']*k; hea=nec+unit(Fc[:,2]+Fh[:,2])*d['h1']*k+Fh[:,2]*d['h2']*k
        J[:,0]=P; J[:,1]=wai; J[:,2]=che; J[:,3]=nec; J[:,4]=hea
        def ik(a,c,l1,l2,pole):
            dv=c-a; D=np.linalg.norm(dv,axis=1); D2=np.clip(D,1e-4,(l1+l2)*.9995); n=dv/np.maximum(D,1e-6)[:,None]; x=(l1*l1-l2*l2+D2*D2)/(2*D2); h=np.sqrt(np.maximum(l1*l1-x*x,0)); p=pole-n*(pole*n).sum(1,keepdims=True); p=unit(p); return a+n*x[:,None]+p*h[:,None]
        for o,c,sg in((5,'aL',-1),(9,'aR',1)):
            a=v[c]; W=lambda q:Fc[:,0]*(sg*q[:,0:1])+Fc[:,1]*q[:,1:2]+Fc[:,2]*q[:,2:3]; dr=W(a[:,0:3]); lift=np.maximum(0,a[:,2]); sh=che+Fc[:,0]*(sg*(d['shw']-.022*lift)[:,None]*k)+Fc[:,2]*((d['shz']+.040*lift)[:,None]*k)+Fc[:,1]*(.012*np.clip(a[:,1],-1,1)[:,None]*k)
            R=(d['ua']+d['fa'])*k; wr=sh+dr*(a[:,3:4]*R); el=ik(sh,wr,d['ua']*k,d['fa']*k,W(a[:,4:7])); J[:,o]=sh; J[:,o+1]=el; J[:,o+2]=wr; J[:,o+3]=wr+W(a[:,7:10])*d['hand']*k
        hips={}
        for o,c,sg in((13,'lL',-1),(17,'lR',1)):
            a=v[c]; F=root2; W=lambda q:F[:,0]*(sg*q[:,0:1])+F[:,1]*q[:,1:2]+F[:,2]*q[:,2:3]; hp=P+Fp[:,0]*(sg*d['hipw']*k)+Fp[:,2]*(d['hipz']*k); R=(d['thigh']+d['shin'])*k; an=hp+W(a[:,0:3])*(np.minimum(a[:,3:4],1)*R); kn=ik(hp,an,d['thigh']*k,d['shin']*k,W(a[:,4:7])); J[:,o]=hp; J[:,o+1]=kn; J[:,o+2]=an; J[:,o+3]=an+W(a[:,7:10])*d['foot']*k; hips[o]=(hp,W)
        for m in gaits: s._gait(m,J,pos,rt,fw,k,d,ik)
        low=np.minimum.reduce([J[:,16,2]-.012*k,J[:,20,2]-.012*k,J[:,15,2]-.068*k,J[:,19,2]-.068*k,J[:,14,2]-.040*k,J[:,18,2]-.040*k]); 
        # when an ankle is above a pointed toe the toe rules; flat feet are caught by the ankle term
        lowT=np.minimum.reduce([J[:,16,2]-.012*k,J[:,20,2]-.012*k,J[:,14,2]-.040*k,J[:,18,2]-.040*k,J[:,15,2]-.068*k*0-.030*k,J[:,19,2]-.030*k]); fl=np.minimum(lowT,low+0.0)
        z=-gaussian_filter1d(fl,.02*fps,mode='nearest')+v['jmp'][:,0]*k+v['lift'][:,0]; J[:,:,2]+=z[:,None]
        # cloth: lag from motion of the pelvis
        p=J[:,0]; vel=gaussian_filter1d(np.gradient(p,axis=0)*fps,.03*fps,axis=0); om=gaussian_filter1d(np.gradient(hd)*fps,.03*fps); lp=lambda x,tau:lfilter([1-np.exp(-1/(tau*fps))],[1,-np.exp(-1/(tau*fps))],x,axis=0)
        S=np.zeros((T,8)); S[:,0]=np.clip(.055*lp(np.abs(om),.22),0,.85); lag=np.clip(lp(vel[:,:2],.10)*.16,-.55,.55); S[:,1:3]=lag; S[:,3]=np.clip(-.055*lp(om,.10),-.8,.8); S[:,4]=np.clip(-lp(vel[:,2],.05)*.07,-.09,.12); S[:,5]=np.sin(2*np.pi*3.2*t)
        return dict(J=J.astype('f4'),F=np.concatenate([Fp.reshape(T,9),Fc.reshape(T,9),Fh.reshape(T,9)],1).astype('f4'),S=S.astype('f4'),hide=s.hide.copy(),root=pos.copy(),hdg=hd.copy())
    def _gait(s,m,J,pos,rt,fw,k,d,ik):
        _,tm,style,first,lift,side,plant,turnout,rel,bend=m; T,fps=s.T,s.fps; tm=np.array(tm); n=len(tm); fr=np.clip(np.round(tm*fps).astype(int),0,T-1)
        if n<3: return
        i0,i1=fr[0],fr[-1]; R=(d['thigh']+d['shin'])*k; ank=np.zeros((2,T,3)); fd=np.zeros((2,T,3)); 
        for q in range(2):
            sg=-1 if q==0 else 1; ks=[i for i in range(n) if (i+first)%2==q]; pts=[]
            for i in ks: mid=min(T-1,(fr[i]+(fr[i+1] if i+1<n else fr[i]))//2); r=0 if rel is None else rel[i%len(rel)]; pts.append((fr[i],np.append(pos[mid]+rt[mid,:2]*sg*side*k,(.075+r)*k),r))
            j0=pts[0]; ank[q,:j0[0]+1]=j0[1]
            for a,b in zip(pts,pts[1:]+[None]):
                if b is None: ank[q,a[0]:]=a[1]; break
                L_=b[0]-a[0]; sw=a[0]+int(L_*plant); ank[q,a[0]:sw]=a[1]; u=(np.arange(b[0]-sw)+1)/(b[0]-sw); e=ease(u,'c')[:,None]; seg=a[1]+(b[1]-a[1])*e; seg[:,2]+=lift*k*np.sin(np.pi*u)**.8; ank[q,sw:b[0]]=seg
            out=unit(fw*np.cos(turnout)+rt*sg*np.sin(turnout)); up=np.clip((ank[q,:,2]-.075*k)/(.10*k),0,1)[:,None]; fd[q]=unit(out*(1-.75*up)+A(0,0,-1)*(.08+.95*up))
        w=np.zeros(T); r=max(2,int(.12*fps)); w[i0:i1+1]=1; w=np.clip(gaussian_filter1d(w,r/2,mode='nearest'),0,1)[:,None]
        base=J[:,0,2]*0; need=np.minimum(ank[0,:,2],ank[1,:,2]); hz=need+R*bend
        for q in range(2):                                # hip height that keeps both feet reachable
            o=13+4*q; dx=ank[q,:,:2]-J[:,o,:2]; dd=np.minimum((dx**2).sum(1),(R*.97)**2); st=ank[q,:,2]<.12*k+(0 if rel is None else .1); hz=np.where(st,np.minimum(hz,ank[q,:,2]+np.sqrt((R*bend)**2-np.minimum(dd,(R*bend)**2*.98))),hz)
        hz=gaussian_filter1d(hz,.035*fps,mode='nearest')
        for q in range(2):
            o=13+4*q; hip=J[:,o].copy(); hz0=hip[:,2].copy(); tgt=ank[q].copy(); tgt[:,2]+=hz0-hz            # express the foot relative to this hip
            pole=unit(fw+rt*(-1 if q==0 else 1)*turnout*.8+A(0,0,.15)); an=J[:,o+2]*(1-w)+tgt*w; kn=ik(hip,an,d['thigh']*k,d['shin']*k,pole); J[:,o+1]=J[:,o+1]*(1-w)+kn*w; dv=an-hip; D=np.linalg.norm(dv,axis=1,keepdims=True); an=hip+dv*np.minimum(1,R*.9995/np.maximum(D,1e-6)); J[:,o+2]=an; f0=(J[:,o+3]-J[:,o+2]) if False else fd[q]*d['foot']*k; old=J[:,o+3].copy(); J[:,o+3]=np.where(w>0.5,an+f0,old)
