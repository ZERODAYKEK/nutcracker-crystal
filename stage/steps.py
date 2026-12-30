"""Step vocabulary. Every step paints onto a Dancer between two times (seconds). side=+1 works the right leg, -1 the left."""
import numpy as np
from body import *
def W(side): return ('lR','lL','aR','aL') if side>0 else ('lL','lR','aL','aR')      # working leg, supporting leg, working arm, other arm
def flat(d,t0,t1,which='lLlR',foot='stand'): d.pose(t0,t1,lL=foot if 'lL' in which else None,lR=foot) if False else [d.pose(t0,t1,**{c:foot}) for c in('lL','lR') if c in which]
def neutral(d,t0,t1): d.pose(t0,t1,pel=(0,0,0),che=(0,0,0),hea=(0,0,0))
def close(d,t0,t1,side=1,arms='low',up=False):
    w,s,aw,as_=W(side); d.pose(t0,t1,**{w:'pointe' if up else 'fifF',s:'pointeB' if up else 'fifB'}); neutral(d,t0,t1); 
    if arms: d.pose(t0,t1,arms=arms)
def plie(d,t0,t1,k='demi'): m=(t0+t1)/2; d.pose(t0,m,legs=k); d.pose(m,t1,legs='stand')
def port(d,t0,t1,seq,e='s'):
    """seq: list of (aL,aR) or a single name for both; evenly spread"""
    n=len(seq); dt=(t1-t0)/n
    for i,q in enumerate(seq):
        a,b=(q,q) if isinstance(q,str) else q; d.pose(t0+i*dt,t0+(i+1)*dt,e,aL=a,aR=b)
def arabesque(d,t0,t1,side=1,arms='open',up=True,rise=.38,low=False,hold=.80,penche=False,close_=True):
    w,s,aw,as_=W(side); T=t1-t0; a=t0+.10*T; r=t0+rise*T; h=t0+hold*T
    d.pose(t0,a,**{s:'demi',w:'coupeB'}); d.pose(a,r,**{s:'pointe' if up else 'stand',w:'arablow' if low else 'arab'}); d.pose(a,r,pel=(0,17 if not low else 9,0),che=(0,-25 if not low else -14,0),hea=(0,-6,0))
    A_={'open':('arabF','arabS'),'first':('arabS','arabF'),'fifth':('fifth','fifth'),'both':('arabF','arabF'),'second':('second','second'),'back':('arabB','arabB'),'offer':('offer','arabB')}[arms]; d.pose(t0+.04*T,r+.05*T,**{as_:A_[0],aw:A_[1]})
    if penche: m=(r+h)/2; d.pose(r,m,**{w:'penche'}); d.pose(r,m,pel=(0,62,0),che=(0,-26,0),hea=(0,-14,0)); d.pose(m,h,**{w:'arab'}); d.pose(m,h,pel=(0,17,0),che=(0,-25,0),hea=(0,-6,0))
    if close_: d.pose(h,t1,**{w:'fifB',s:'fifF'}); neutral(d,h,t1); d.pose(h,t1+.05*T,arms='low')
def attitude(d,t0,t1,side=1,up=True,rise=.4,hold=.85,close_=True,arms=None):
    w,s,aw,as_=W(side); T=t1-t0; a=t0+.1*T; r=t0+rise*T; h=t0+hold*T; d.pose(t0,a,**{s:'demi',w:'coupeB'}); d.pose(a,r,**{s:'pointe' if up else 'stand',w:'attB'}); d.pose(a,r,pel=(0,12,0),che=(0,-22,-6*side),hea=(12*side,-8,-8*side)); q=arms or ('fifth','second'); d.pose(t0+.05*T,r,**{as_:q[1],aw:q[0]})
    if close_: d.pose(h,t1,**{w:'fifB',s:'fifF'}); neutral(d,h,t1); d.pose(h,t1,arms='low')
def develope(d,t0,t1,side=1,to='devS',up=True,arms='second',close_=True,hold=.82):
    w,s,aw,as_=W(side); T=t1-t0; d.pose(t0,t0+.28*T,**{w:'passe',s:'pointe' if up else 'stand'}); d.pose(t0,t0+.28*T,arms='first'); d.pose(t0+.28*T,t0+.62*T,**{w:to}); lean=-9 if to in('devS','secS','high') else 0; d.pose(t0+.28*T,t0+.62*T,pel=(0,-6 if to in('devF','batF') else 0,lean*side*.6),che=(0,-5,lean*side),hea=(20*side,-4,-8*side)); d.pose(t0+.26*T,t0+.6*T,**({'arms':arms} if isinstance(arms,str) else {as_:arms[0],aw:arms[1]}))
    if close_: d.pose(t0+hold*T,t1,**{w:'fifF',s:'fifB'}); neutral(d,t0+hold*T,t1); d.pose(t0+hold*T,t1,arms='low')
def battement(d,t0,t1,side=1,to='batF',arms=None):
    w,s,aw,as_=W(side); m=t0+.45*(t1-t0); d.pose(t0,m,'o',**{w:to,s:'stand'}); d.pose(t0,m,pel=(0,-6 if to=='batF' else 8,0),che=(0,-6 if to=='batF' else -14,0)); d.pose(m,t1,**{w:'fifF'}); neutral(d,m,t1)
    if arms: d.pose(t0,m,**{as_:arms[0],aw:arms[1]})
def pirouette(d,t0,t1,side=1,turns=2,arms='first',prep=.24,leg='passe',finish='tendu',up=True):
    """en dehors on the supporting leg"""
    w,s,aw,as_=W(side); T=t1-t0; p=t0+prep*T; q=t0+.86*T; d.pose(t0,p,**{s:'demi',w:'tenS' if finish!='fourth' else 'tenB'}); d.pose(t0,p,**{as_:'first',aw:'second'}); neutral(d,t0,p); d.pose(p,p+.12*T,'o',**{s:'pointe' if up else 'stand',w:leg}); d.pose(p,p+.14*T,'o',arms=arms); d.spin(p,q,turns*side,e='o' if turns<3 else 'c')
    if finish=='tendu': d.pose(q-.03*T,t1,**{w:'tenB',s:'demi'}); d.pose(q,t1,**{as_:'offer',aw:'arabS'})
    elif finish=='close': d.pose(q-.03*T,t1,**{w:'fifB',s:'fifF'}); d.pose(q,t1,arms='demi')
    elif finish=='kneel': kneel(d,q-.03*T,t1,side)
def turns_a_la_seconde(d,t0,t1,side,n): 
    w,s,aw,as_=W(side); d.pose(t0,t0+.2,**{s:'pointe',w:'secS',aw:'second',as_:'second'}); d.spin(t0,t1,n*side,e='l')
def fouettes(d,t0,beat,n,side=1):
    w,s,aw,as_=W(side)
    for i in range(n): a=t0+i*beat; d.pose(a,a+.22*beat,'o',**{s:'demi',w:'batF'}); d.pose(a+.20*beat,a+.46*beat,**{s:'pointe',w:'secS'}); d.pose(a+.48*beat,a+.72*beat,'o',**{w:'passe'}); d.pose(a,a+.42*beat,arms='second'); d.pose(a+.46*beat,a+.74*beat,'o',arms='first'); d.spin(a+.12*beat,a+beat,side,e='c')
def chaines(d,t0,t1,x,y,n,side=1):
    d.pose(t0,t0+.18,legs='pointe'); d.pose(t0,t0+.2,arms='first'); d.go(x,y,t0,t1,'c'); d.spin(t0,t1,n*side,e='l'); dt=(t1-t0)/n
    for i in range(n): d.pose(t0+i*dt,t0+(i+.45)*dt,arms='demi'); d.pose(t0+(i+.5)*dt,t0+(i+.95)*dt,arms='first')
def bourree(d,t0,t1,x=None,y=None,arms=None,face=None,rate=8.5,e='c'):
    d.pose(t0,t0+.22,lL='pointe',lR='pointeB'); d.bourree(t0,t1,rate)
    if x is not None: d.go(x,y,t0,t1,e)
    if face is not None: d.face(face,t0,min(t1,t0+.6))
    if arms: port(d,t0,t1,arms) if isinstance(arms,list) else d.pose(t0,min(t1,t0+.7),arms=arms)
def run(d,t0,t1,x,y,n=6,arms='arabB',style='run',face=True,lift=.14):
    p0=d.v['pos'][max(d.f(t0)-1,0)].copy(); d.go(x,y,t0,t1,'c')
    if face: h=np.degrees(np.arctan2(x-p0[0],-(y-p0[1]))); d.face(h,t0,t0+.25*(t1-t0))
    if arms: d.pose(t0,t0+.3*(t1-t0),arms=arms) if isinstance(arms,str) else d.pose(t0,t0+.3*(t1-t0),aL=arms[0],aR=arms[1])
    d.pose(t0,t0+.2,che=(0,4,0)); d.gait(np.linspace(t0,t1,n+1),style,lift=lift,plant=.55); d.pose(t1-.12,t1+.08,che=(0,0,0))
def walk(d,t0,t1,x,y,n=4,face=True,arms=None,lift=.07,turnout=.45,rel=None):
    p0=d.v['pos'][max(d.f(t0)-1,0)].copy(); d.go(x,y,t0,t1,'c')
    if face: h=np.degrees(np.arctan2(x-p0[0],-(y-p0[1]))); d.face(h,t0,t0+.3*(t1-t0))
    if arms: d.pose(t0,t0+.4*(t1-t0),arms=arms) if isinstance(arms,str) else d.pose(t0,t0+.4*(t1-t0),aL=arms[0],aR=arms[1])
    d.gait(np.linspace(t0,t1,n+1),'walk',lift=lift,turnout=turnout,rel=rel)
def jete(d,t0,t1,dx,dy,side=1,h=.42,arms=('arabF','arabS'),run_=True,face=True):
    """grand jete: gather, split in the air, land in plie"""
    w,s,aw,as_=W(side); T=t1-t0; p=d.v['pos'][max(d.f(t0)-1,0)].copy(); 
    if face: d.face(np.degrees(np.arctan2(dx,-dy)),t0,t0+.2*T)
    d.go(p[0]+dx,p[1]+dy,t0,t0+.86*T,'l'); d.pose(t0,t0+.18*T,**{s:'demi',w:'coupe'}); d.pose(t0,t0+.18*T,arms='low'); up0,up1=t0+.24*T,t0+.76*T; d.pose(t0+.18*T,t0+.42*T,'o',**{w:'jetF',s:'jetB'}); d.pose(t0+.18*T,t0+.42*T,'o',che=(0,-14,0),pel=(0,4,0),hea=(0,-6,0)); d.pose(t0+.18*T,t0+.44*T,'o',**{as_:arms[0],aw:arms[1]}); d.jump(up0,up1,h); d.pose(t0+.66*T,t0+.80*T,**{w:'demi',s:'arablow'}); d.pose(t0+.84*T,t1,**{w:'fifF',s:'fifB'}); neutral(d,t0+.7*T,t1); d.pose(t0+.8*T,t1+.1*T,arms='demi')
def saute(d,t0,t1,h=.25,air='pointe',arms=None,turn=0):
    T=t1-t0; d.pose(t0,t0+.26*T,legs='demi'); d.pose(t0+.26*T,t0+.40*T,'o',legs=air); d.jump(t0+.30*T,t0+.76*T,h); d.pose(t0+.68*T,t0+.82*T,legs='demi'); d.pose(t0+.82*T,t1,legs='stand')
    if arms: d.pose(t0+.2*T,t0+.45*T,'o',arms=arms) if isinstance(arms,str) else d.pose(t0+.2*T,t0+.45*T,'o',aL=arms[0],aR=arms[1])
    if turn: d.spin(t0+.28*T,t0+.78*T,turn,spot=False,e='l')
def pasdechat(d,t0,t1,dx=.5,side=1,h=.22):
    w,s,aw,as_=W(side); T=t1-t0; p=d.v['pos'][max(d.f(t0)-1,0)].copy(); d.go(p[0]+dx,p[1],t0+.1*T,t0+.8*T); d.pose(t0,t0+.2*T,legs='demi'); d.pose(t0+.2*T,t0+.40*T,'o',**{w:'passe'}); d.pose(t0+.30*T,t0+.52*T,'o',**{s:'passe'}); d.jump(t0+.24*T,t0+.76*T,h); d.pose(t0+.58*T,t0+.76*T,**{w:'demi'}); d.pose(t0+.64*T,t0+.82*T,**{s:'fifF'}); d.pose(t0+.82*T,t1,**{w:'fifB',s:'fifF'}); d.pose(t0+.1*T,t0+.4*T,**{aw:'second',as_:'first'}); d.pose(t0+.75*T,t1,arms='low')
def entrechat(d,t0,t1,h=.30,n=3):
    T=t1-t0; d.pose(t0,t0+.24*T,legs='demi'); d.jump(t0+.28*T,t0+.78*T,h); k=.5*T/n
    for i in range(n): a=t0+.28*T+i*k; f,b=('fifF','fifB') if i%2 else ('fifB','fifF'); q=lambda nm:np.concatenate([LEG[nm][:7],unit(A(.03,.1,-1))]); d.pose(a,a+k*.9,'c',lL=q(f),lR=q(b))
    d.pose(t0+.72*T,t0+.84*T,legs='demi'); d.pose(t0+.84*T,t1,legs='stand'); d.pose(t0,t0+.4*T,arms='demi'); d.pose(t0+.7*T,t1,arms='low')
def balance(d,t0,t1,side=1,dist=.38,arms='sweep'):
    """one waltz bar rocked to the side"""
    w,s,aw,as_=W(side); T=t1-t0; h=d.v['hdg'][max(d.f(t0)-1,0),0]; r=A(-np.cos(h),-np.sin(h))*side*dist; p=d.v['pos'][max(d.f(t0)-1,0)].copy(); d.go(p[0]+r[0],p[1]+r[1],t0,t0+.6*T,'o'); d.pose(t0,t0+.30*T,'o',**{w:'demi',s:'coupeB'}); d.pose(t0+.34*T,t0+.55*T,**{w:'coupeB' if False else 'pointe',s:'pointeB'}); d.pose(t0+.68*T,t1,**{w:'demi',s:'coupeB'}); d.pose(t0,t0+.6*T,che=(-10*side,0,10*side),hea=(18*side,-4,10*side))
    if arms=='sweep': d.pose(t0,t0+.75*T,**{aw:'second',as_:'first'})
    if arms=='high': d.pose(t0,t0+.75*T,**{aw:'fifthopen',as_:'second'})
    if arms=='low': d.pose(t0,t0+.75*T,**{aw:'sidelow',as_:'low'})
def waltzturn(d,t0,t1,x,y,bars,turn=1,arms=None):
    """travels to x,y turning half a circle a bar; long step then two on the toes"""
    n=int(bars*3); d.go(x,y,t0,t1,'l'); d.spin(t0,t1,turn*bars/2,spot=False,e='l'); d.gait(np.linspace(t0,t1,n+1),'waltz',lift=.09,plant=.6,rel=[0,.10,.10],turnout=.5); bt=(t1-t0)/bars
    for i in range(int(bars)):
        a=t0+i*bt; 
        if arms is None: d.pose(a,a+bt*.9,'c',aL=('fifthopen','second')[i%2],aR=('second','fifthopen')[i%2]); 
        elif i==0: d.pose(a,a+bt*.8,arms=arms)
        d.pose(a,a+bt*.8,'c',che=(0,-5,(8,-8)[i%2]),hea=(0,-4,(9,-9)[i%2]))
def cambre(d,t0,t1,deg=42,arms='fifth',side=0):
    m=t0+.5*(t1-t0); d.pose(t0,t0+.25*(t1-t0),arms=arms) if arms is not None else None; d.pose(t0+.12*(t1-t0),m,pel=(0,-7,0),che=(0,-deg,side*18),hea=(0,-20,side*8)); d.pose(m,t1,pel=(0,0,0),che=(0,0,0),hea=(0,0,0))
def kneel(d,t0,t1,side=1): w,s,aw,as_=W(side); d.pose(t0,t1,**{s:'kneelF',w:'kneelB'})
def rise(d,t0,t1): d.pose(t0,t1,lL='fifF',lR='fifB')
def curtsy(d,t0,t1,side=1,arms='demi'):
    w,s,aw,as_=W(side); T=t1-t0; d.pose(t0,t0+.45*T,**{s:L((.12,.16,-.97),.70,(.75,.66,0),(.60,.79,-.10)),w:L((-.10,-.42,-.90),.74,(.8,.5,0),(.05,-.75,-.66))}); d.pose(t0,t0+.45*T,arms=arms,pel=(0,12,0),che=(0,12,0),hea=(0,16,0)); d.pose(t0+.62*T,t1,**{s:'fifF',w:'fifB'}); d.pose(t0+.6*T,t1,pel=(0,0,0),che=(0,0,0),hea=(0,0,0)); d.pose(t0+.7*T,t1,arms='low')
def bow(d,t0,t1,side=1,arms=('heart','arabB')):
    w,s,aw,as_=W(side); T=t1-t0; d.pose(t0,t0+.4*T,pel=(0,34,0),che=(0,22,0),hea=(0,14,0)); d.pose(t0,t0+.35*T,**{aw:arms[0],as_:arms[1]}); d.pose(t0,t0+.35*T,**{w:'tenF',s:'stand'}); d.pose(t0+.62*T,t1,pel=(0,0,0),che=(0,0,0),hea=(0,0,0),legs='stand'); d.pose(t0+.7*T,t1,arms='rest')
# ---- character steps
def march(d,t0,t1,x,y,n,stiff=True,lift=.20,face=True,arms=True):
    p0=d.v['pos'][max(d.f(t0)-1,0)].copy(); d.go(x,y,t0,t1,'l')
    if face and (abs(x-p0[0])+abs(y-p0[1])>.05): d.face(np.degrees(np.arctan2(x-p0[0],-(y-p0[1]))),t0,t0+.25)
    tm=np.linspace(t0,t1,n+1); d.gait(tm,'march',lift=lift,plant=.45,turnout=.12,side=.075)
    if arms:
        dt=(t1-t0)/n; F=L((.10,.62,-.78),.985,(.4,-.9,0),(.05,.66,-.75)); B=L((.12,-.42,-.90),.985,(.4,-.9,0),(.08,-.45,-.88))
        for i in range(n): a=t0+i*dt; f=i%2==0; d.pose(a,a+dt*.7,'c',aL=B if f else F,aR=F if f else B)
def doll(d,t0,beat,n,seed=0):
    """clockwork: snaps between straight-limbed positions"""
    R=np.random.default_rng(seed); st=[('fwd','rest'),('rest','fwd'),('flex','flexlow'),('flexlow','flex'),('second','second'),('fwd','fwd')]
    for i in range(n): a=t0+i*beat; q=st[R.integers(len(st))]; d.pose(a,a+.10,'o',aL=q[0],aR=q[1]); d.pose(a,a+.10,'o',hea=((-28,0,28)[R.integers(3)],0,(-8,0,8)[R.integers(3)]),che=((-14,0,14)[R.integers(3)],0,0))
def squatkicks(d,t0,beat,n,arms='fold'):
    d.pose(t0-.18,t0,legs='squat',arms=arms,che=(0,10,0))
    for i in range(n): a=t0+i*beat; w,s=('lR','lL') if i%2==0 else ('lL','lR'); d.pose(a,a+.40*beat,'o',**{w:'kick',s:'squat'}); d.jump(a,a+.62*beat,.07); d.pose(a+.52*beat,a+.95*beat,**{w:'squat'})
def toetouch(d,t0,t1,h=.62):
    T=t1-t0; tl=L((.72,.55,.02),.97,(.4,-.6,-.6),(.75,.60,.1)); d.pose(t0,t0+.26*T,legs='demi',arms='low'); d.pose(t0+.26*T,t0+.48*T,'o',legs='split',arms=tl); d.pose(t0+.26*T,t0+.48*T,'o',pel=(0,14,0),che=(0,20,0),hea=(0,-12,0)); d.jump(t0+.28*T,t0+.80*T,h); d.pose(t0+.58*T,t0+.76*T,legs='demi',arms='second'); neutral(d,t0+.6*T,t0+.8*T); d.pose(t0+.82*T,t1,legs='stand')
def splitjump(d,t0,t1,h=.60,side=1,turn=0,arms='vee'):
    w,s,aw,as_=W(side); T=t1-t0; d.pose(t0,t0+.26*T,legs='demi',arms='low'); d.pose(t0+.26*T,t0+.48*T,'o',**{w:'jetF',s:'jetB'}); d.pose(t0+.26*T,t0+.46*T,'o',arms=arms,che=(0,-10,0)); d.jump(t0+.28*T,t0+.80*T,h); d.pose(t0+.60*T,t0+.77*T,legs='demi'); neutral(d,t0+.6*T,t0+.8*T); d.pose(t0+.82*T,t1,legs='stand',arms='hip'); 
    if turn: d.spin(t0+.28*T,t0+.8*T,turn,spot=False,e='l')
def tucks(d,t0,t1,h=.55,arms='second',turn=0):
    T=t1-t0; k=L((.38,.42,-.82),.34,(.86,.50,0),(.35,-.20,-.92)); d.pose(t0,t0+.26*T,legs='demi',arms='low'); d.pose(t0+.26*T,t0+.46*T,'o',legs=k,arms=arms); d.jump(t0+.28*T,t0+.80*T,h); d.pose(t0+.62*T,t0+.78*T,legs='demi'); d.pose(t0+.82*T,t1,legs='stand',arms='hip'); 
    if turn: d.spin(t0+.28*T,t0+.8*T,turn,spot=False,e='l')
def heelclick(d,t0,beat,n):
    for i in range(n): a=t0+i*beat; w,s=('lR','lL') if i%2==0 else ('lL','lR'); d.pose(a,a+.32*beat,'o',**{w:'heelS' if i%4<2 else 'heelF',s:'demi'}); d.jump(a+.0*beat,a+.36*beat,.05); d.pose(a+.55*beat,a+.95*beat,legs='stand'); d.pose(a,a+.4*beat,che=(0,0,(7,-7)[i%2]),hea=((14,-14)[i%2],0,(8,-8)[i%2]))
def spinfast(d,t0,t1,n,leg='passe',arms='fold'): d.pose(t0,t0+.15,lL='pointe',lR=leg); d.pose(t0,t0+.2,arms=arms); d.spin(t0,t1,n,e='c'); d.pose(t1-.12,t1+.05,legs='wide')
def sway(d,t0,beat,n,amp=9,arms=None):
    for i in range(n): q=1 if i%2==0 else -1; d.pose(t0+i*beat,t0+(i+1)*beat,'c',pel=(0,0,-amp*.6*q),che=(8*q,0,amp*1.5*q),hea=(10*q,0,-amp*.8*q))
# ---- partnering and contact (after solve)
def _ik(a,c,l1,l2,pole):
    dv=c-a; D=np.linalg.norm(dv,axis=1); D2=np.clip(D,1e-4,(l1+l2)*.9995); n=dv/np.maximum(D,1e-6)[:,None]; x=(l1*l1-l2*l2+D2*D2)/(2*D2); h=np.sqrt(np.maximum(l1*l1-x*x,0)); p=pole-n*(pole*n).sum(1,keepdims=True); p=unit(p); return a+n*x[:,None]+p*h[:,None],a+n*D2[:,None]
def touch(s,d,arm,tgt,fps,t0,t1,ramp=.25,palm=.35):
    """bring one hand of a solved dancer to world points tgt [T,3] between t0 and t1"""
    T=len(s['J']); t=np.arange(T)/fps; w=np.clip(np.minimum(t-t0,t1-t)/ramp+1 if False else np.minimum((t-t0)/ramp,(t1-t)/ramp),0,1); w=w*w*(3-2*w); w=w[:,None]; o=5 if arm=='L' else 9; J=s['J'].astype(float); sh,el,wr,ha=J[:,o],J[:,o+1],J[:,o+2],J[:,o+3]; k=d.sc; l1,l2,hl=d.dim['ua']*k,d.dim['fa']*k,d.dim['hand']*k; dirh=unit(tgt-sh); wt=tgt-dirh*hl*palm; wt=wr*(1-w)+wt*w; pole=el-(sh+wr)/2; pole=unit(pole+A(0,0,-.05)); el2,wr2=_ik(sh,wt,l1,l2,pole); hd=unit(tgt-wr2+1e-6); hd0=unit(ha-wr); h2=wr2+unit(hd0*(1-w)+hd*w)*hl; J[:,o+1]=np.where(w>0,el2,el); J[:,o+2]=np.where(w>0,wr2,wr); J[:,o+3]=np.where(w>0,h2,ha); s['J']=J.astype('f4')
def waist(sf,side,k=1.,out=.12,back=.0,up=.07): F=sf['F'].astype(float); return sf['J'][:,0].astype(float)+F[:,0:3]*side*out*k-F[:,3:6]*back+F[:,6:9]*up
def circ(cx,cy,r,a0,a1): return lambda u:(cx+r*np.sin(np.radians(a0+(a1-a0)*u)),cy-r*np.cos(np.radians(a0+(a1-a0)*u)))      # 0 deg = towards the audience
