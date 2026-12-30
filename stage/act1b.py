from moves import *
def midnight():
    M=Movement('03_midnight',4); T=M.total; t=lambda b:M.t(1,b)          # 24 beats, a stroke every second beat
    cl=M.add(K.C['clara'](),scale=.94,x=-3.4,y=1.5,h=80,name='clara'); cl.sm=.06; cl.breathe(1); cl.pose(0,.05,arms='heart'); walk(cl,.2,t(5),-1.35,.9,8,arms='heart',lift=.05); cl.face(60,t(5),t(6)); cl.pose(t(6),t(7),arms='chin',che=(0,-6,0),hea=(0,-12,0)); 
    walk(cl,t(9),t(11),-1.9,.7,3,face=False,arms=('shade','back')); cl.pose(t(11),t(12.5),che=(0,-16,0),hea=(0,-20,0)); cl.pose(t(15),t(17),arms='vee'); cl.pose(t(18),t(20),arms='heart',che=(0,-4,0),hea=(0,-4,0)); cl.face(75,t(18),t(19)); cl.pose(t(21),t(22),arms='offer',aL='heart')
    nu=M.add(K.C['nutcracker'](),scale=1.0,x=.35,y=1.4,h=-35,name='nut'); nu.pose(0,.05,arms='rest'); pr=M.add(K.C['prince'](),scale=1.06,x=.35,y=1.4,h=-35,name='prince'); pr.pose(0,.05,arms='rest'); 
    sm=.30; flip=t(21.2); nu.hide[nu.f(flip):]=1; pr.hide[:pr.f(flip)]=1; pr.pose(flip,flip+.8,arms='second',che=(0,-8,0)); pr.pose(t(22.6),t(23.4),aR='heart',aL='second',pel=(0,14,0),che=(0,10,0),hea=(0,10,0))
    for k in range(6): a=t(13+k); nu.pose(a,a+.09,'o',**[dict(aR='flex'),dict(aL='flex'),dict(hea=(28,0,0)),dict(hea=(-28,0,0)),dict(arms='rest',lR='march'),dict(lR='par',aR='shade',hea=(0,0,0))][k])
    # the toy grows with the tree
    g0,g1=t(8),t(20)
    def grow(M_):
        q=M_.solved[1]; n=len(q['J']); u=ease((np.arange(n)/FPS-g0)/(g1-g0),'s'); k=.24+(1-.24)*u; o=np.stack([np.full(n,.35),np.full(n,1.4),0*k],1); q['J']=((q['J']-o[:,None])*k[:,None,None]+o[:,None]).astype('f4'); M_.nk=k
    M.hooks.append(grow); M.cast[1]['grow']=True
    # the tree itself: painted apart from the room and scaled about its foot
    def bg(r,tm):
        a,b=getset('night_bare',r.ss),getset('tree_only',r.ss); u=ease((tm-g0)/(g1-g0),'s'); k=1+1.9*u; H_,W_=a['col'].shape[:2]; fx,fy=.7325*W_,.745*H_; ys=((np.arange(H_)+.5-fy)/k+fy).astype(int); xs=((np.arange(W_)+.5-fx-u*.10*W_)/k+fx).astype(int); ok=(ys[:,None]>=0)&(ys[:,None]<H_)&(xs[None]>=0)&(xs[None]<W_); ys,xs=np.clip(ys,0,H_-1),np.clip(xs,0,W_-1); c=b['col'][ys][:,xs]; m=(np.abs(b['pos'][ys][:,xs]).sum(-1)>1e-6)&ok; col=np.where(m[...,None],c*(1+.25*u),a['col']*(1-.25*u)); pos=a['pos'].copy(); pos[m]=(2.2,4.6,3.); return col.astype('f4'),pos,np.where(m,0,a['gloss']).astype('f4'),a['cam'],a['lt']
    M.bg=bg; [M.cut(x,'night_bare') for x in (0,t(8),t(11),t(14),t(17),t(20))]
    def sparks(tm,cam):
        d=tm-flip
        if not -.9<d<1.8: return None
        R=np.random.default_rng(5); n=70; th=R.random(n)*6.28; ph=np.arccos(R.uniform(-1,1,n)); v=R.uniform(.5,1.9,n); o=np.zeros((n,8)); e=max(d,0); s=v*(1-np.exp(-2.4*e))/1.6 if d>0 else (1.1+.4*v)*(-d); o[:,0]=.35+np.sin(ph)*np.cos(th)*s; o[:,1]=1.2+np.sin(ph)*np.sin(th)*s*.6; o[:,2]=np.maximum(1.0+np.cos(ph)*s-.5*e*e,.03); k=np.clip(1-e/1.7,0,1) if d>0 else 1+d; o[:,3]=.05*(.5+R.random(n)); o[:,4:7]=np.array([3.2,2.5,1.4])*k; o[:,7]=1.9; return o
    M.fxs.append(sparks)
    M.white=lambda tm:(np.exp(-max(tm-flip,0)*4.5) if tm>=flip else np.exp((tm-flip)*8))*.95 if -.6<tm-flip<1.6 else 0.
    caption(M,t(.6),t(5.4),['midnight'],130,13); return M
def pair(M,f,m,t0,t1,cx,cy,hd,dist=.40,side=0):
    """partners stand close: he behind her"""
    h=np.radians(hd); f.go(cx,cy,t0,t1); m.go(cx-np.sin(h)*dist-np.cos(h)*side,cy+np.cos(h)*dist-np.sin(h)*side,t0,t1); f.face(hd,t0,t1); m.face(hd,t0,t1)
def snow_():
    """Pas de Deux: the prince leads Clara through the winter forest. 75 bars of 4/4"""
    M=Movement('04_snow',5); t=M.t; T=M.total; H_=M.hold=[]
    f=M.add(K.C['clara'](),scale=.98,x=-.5,y=4.2,h=0,name='clara'); m=M.add(K.C['prince'](),scale=1.08,x=.25,y=4.25,h=0,name='prince'); f.sm=.07; m.sm=.06; f.breathe(1); m.breathe(1); m.pose(0,.05,arms='rest'); f.pose(0,.05,arms='low')
    con=[]                                                # (who holds, arm, what, t0, t1)
    def holdwaist(a,b): con.append(('waist',a,b))
    def holdhand(ma,fa,a,b): con.append(('hand',ma,fa,a,b))
    # 1-2 they walk out of the trees hand in hand
    walk(f,.3,t(3),-.42,1.1,8,face=False,arms=None,lift=.05); walk(m,.3,t(3),.42,1.15,8,face=False,arms=None,lift=.05); m.pose(.3,1.5,aL='offer',aR='rest'); f.pose(.3,1.5,aL='low',aR='offer') if 0 else f.pose(.3,1.5,aL='sidelow',aR='rest'); m.pose(.3,1.4,aR='sidelow'); con.append(('hand','R','L',.8,t(3)))
    # 3-6 first theme: he shows her the snow
    m.pose(t(3),t(4),aL='fifthopen',aR='sidelow',che=(-10,-6,-6),hea=(-16,-8,0)); f.pose(t(3),t(4),aR='heart',hea=(-14,-10,0)); f.face(70,t(4),t(4,2)); arabesque(f,t(4,1),t(6)-.1,1,'open',hold=.86); m.go(-.35,1.35,t(4),t(4,3)); m.face(70,t(4),t(4,3)); m.pose(t(4),t(4,3),arms='waistF',che=(0,0,0),hea=(0,0,0)); holdwaist(t(4,1),t(6)-.3)
    # 7-10 promenade in attitude
    f.face(20,t(6),t(6,2)); f.go(0,1.0,t(6),t(6,3)); attitude(f,t(6,2),t(10)-.2,1,rise=.14,hold=.93,arms=('fifth','offer')); a0,a1=t(7,1),t(9,3); f.spin(a0,a1,1,spot=False,e='c'); m.pose(t(6),t(7),aL='rest',aR='offer'); orbit(m,t(6,1),t(7,1),0,1.0,.78,-.38,.22,1.,False); orbit(m,a0,a1,0,1.0,.78,-.16,-1.0,1.,False); m.gait(np.linspace(t(6,1),a1,18),'walk',lift=.05); 
    def facing(M_):                                   # he keeps looking at her while he circles
        pass
    i0,i1=m.f(t(6,1)),m.f(a1); p=m.v['pos'][i0:i1]; m.v['hdg'][i0:i1,0]=np.unwrap(np.arctan2(0-p[:,0],-(1.0-p[:,1]))); m.v['hdg'][i1:]=m.v['hdg'][i1-1]; con.append(('hand','R','L',t(6,3),t(10)-.3))
    # 11-14 supported pirouettes, dip
    m.face(0,t(9,3),t(10,1)); m.go(0,1.42,t(9,3),t(10,2)); f.face(0,t(10)-.3,t(10,1)); f.go(0,1.0,t(10)-.3,t(10,1)); pirouette(f,t(10,1),t(12),1,4,'fifth',finish='close'); m.pose(t(10),t(10,2),arms='waistF'); holdwaist(t(10,1),t(12,2)); f.pose(t(12),t(12,2),legs='pointe',arms='fifth'); 
    for k,s in ((0,1),(1,-1)): f.pose(t(12,2+2*k),t(12,3.6+2*k),pel=(0,0,10*s),che=(8*s,-14,26*s),hea=(10*s,-10,10*s)); m.pose(t(12,2+2*k),t(12,3.6+2*k),pel=(0,4,8*s),che=(0,2,10*s)); f.pose(t(12,2+2*k),t(12,3.6+2*k),**{('aR','aL')[k]:'fifthopen',('aL','aR')[k]:'second'}); holdwaist(t(12,2),t(13,3))
    neutral(f,t(13,2),t(14)); neutral(m,t(13,2),t(14)); 
    # 14-18 lift: she is carried in a slow half circle
    lift_(M,f,m,t(14),t(18),(-1.1,1.4),(1.1,1.4),h0=70,h1=70,arch='arab',con=con,height=.62)
    # 18-26 the snowflakes arrive; duet travels through them
    f.face(-60,t(18),t(18,2)); m.face(-60,t(18),t(18,2)); run(f,t(18,2),t(20),-1.2,.7,7,'demi'); run(m,t(18,2)+.15,t(20)+.1,-.6,1.2,7,'rest'); f.face(75,t(20),t(20,2)); arabesque(f,t(20,1),t(22)-.2,1,'offer',penche=True,rise=.25,hold=.88); m.go(-.55,.95,t(20),t(20,2)); m.face(-105,t(20),t(20,2)); m.pose(t(20),t(20,3),aL='offer',aR='second'); con.append(('hand','L','L',t(20,2),t(22)-.5)); 
    f.face(0,t(22)-.2,t(22,1)); develope(f,t(22),t(24)-.1,-1,'devS',arms=('fifth','second')); m.go(f.v['pos'][-1,0],1.12,t(22)-.2,t(22,2)); m.face(0,t(22)-.2,t(22,2)); m.pose(t(22),t(22,2),arms='waistF'); holdwaist(t(22,1),t(24)-.4); 
    walk(f,t(24),t(26),1.9,2.4,6,arms=('sidelow','heart')); f.face(-40,t(26),t(26,2)); f.pose(t(26),t(27),arms='heart')
    # 24-34 the prince alone
    m.face(0,t(24),t(24,2)); m.pose(t(24),t(24,2),arms='second'); run(m,t(24,2),t(26),-1.9,.7,6,'second'); jete(m,t(26),t(26,3),1.5,0,1,.52); jete(m,t(26,3)+.02,t(27,2)+.1,1.5,0,1,.55); m.face(0,t(27,2),t(28)); saute(m,t(28),t(28,3),.42,'pointe','fifth',turn=2); saute(m,t(28,3),t(29,2),.42,'pointe','fifth',turn=2); m.pose(t(29,2),t(30),arms='second',lR='tenB',lL='demi'); m.go(0,.9,t(29,3),t(30,2)); pirouette(m,t(30),t(32),1,5,'first',finish='kneel'); m.pose(t(31,3),t(32,2),aL='offer',aR='second',che=(0,-10,0)); m.face(35,t(32),t(32,3)); walk(f,t(31,2),t(33,2),.62,.95,6,arms=('offer','sidelow')); f.face(-50,t(33,2),t(34)); rise(m,t(33),t(33,3)); m.pose(t(33),t(33,3),arms='rest',che=(0,0,0))
    # 34-41 strings: supported turns and swaying
    pair(M,f,m,t(33,3),t(34,2),0,.95,0); m.pose(t(34),t(34,2),arms='waistF')
    for k in range(3):
        b=34+k*2; s=(1,-1,1)[k]; pirouette(f,t(b,1),t(b+1,1),s,3,'first',finish='close',prep=.2); develope(f,t(b+1,1),t(b+2,.6),s,('devS','devF','devS')[k],arms=('second','fifth','second')[k],hold=.8); holdwaist(t(b,1),t(b+2))
    bourree(f,t(40,1),t(41),0,.95,arms='fifth',face=0); holdwaist(t(40),t(41))
    # 41-50 the great crescendo: diagonals
    run(f,t(41),t(42),-2.0,2.5,7,'arabB'); run(m,t(41),t(42),-1.2,2.9,7,'arabB'); 
    for k in range(4):
        b=42+k; q=1 if k<2 else -1; [jete(d,t(b,1)+.10*j,t(b,3.2)+.10*j,(1.15,1.0)[j]*q,(-.55,-.45)[j] if k<2 else (.35,.30)[j],1 if k%2 else -1,(.42,.55)[j]) for j,d in enumerate((f,m))]
    f.face(0,t(46),t(46,2)); m.face(0,t(46),t(46,2)); chaines(f,t(46,1),t(48),-.2,.8,6,1); m.go(-.2,1.25,t(46,2),t(47,3)); m.pose(t(46),t(46,2),arms='second'); m.pose(t(47,2),t(48),arms='waistF'); pirouette(f,t(48),t(49,2),1,4,'fifth',finish='close'); holdwaist(t(48),t(49,2)); f.pose(t(49,2),t(50),arms='second',legs='demi'); m.pose(t(49,2),t(50,1),legs='demi',pel=(0,8,0))
    # 51-58 climax: overhead
    press(M,f,m,t(50,1),t(54,2),(-.2,1.25),(.2,1.1),con,turns=1.0,arch='arab'); 
    f.face(-70,t(54,2),t(55)); run(f,t(54,3),t(56),-1.3,.8,6,'arabB'); m.go(.7,1.3,t(54,3),t(55,3)); m.face(-75,t(54,3),t(55,2)); m.pose(t(55),t(55,3),aL='invite',aR='invite',legs='wide'); f.face(75,t(56),t(56,2)); 
    press(M,f,m,t(56,2),t(60),(.7,1.3),(-.2,1.2),con,turns=-.75,arch='attitude',run_in=True)
    # 60-66 calm again
    f.face(0,t(60),t(60,3)); m.face(0,t(60),t(60,3)); pair(M,f,m,t(60),t(60,3),0,1.0,0); m.pose(t(60),t(60,3),arms='waistF'); holdwaist(t(60,2),t(63)); f.pose(t(60,2),t(61,2),aL='fifth',aR='second',che=(10,-22,18),hea=(14,-14,10),legs='pointe'); f.pose(t(61,2),t(62,2),aL='second',aR='fifth',che=(-10,-22,-18),hea=(-14,-14,-10)); neutral(f,t(62,2),t(63,2)); f.pose(t(62,2),t(63,2),arms='low')
    fish(M,f,m,t(63,2),t(66,3),con)
    # 67-75 they go on through the snow
    f.face(0,t(66,3),t(67,2)); m.face(0,t(66,3),t(67,2)); m.go(.42,1.0,t(66,3),t(67,3)); f.go(-.40,.95,t(66,3),t(67,3)); m.pose(t(67),t(68),aR='sidelow',aL='rest'); f.pose(t(67),t(68),aL='sidelow',aR='heart'); con.append(('hand','R','L',t(67,2),t(74))); m.pose(t(68),t(69),hea=(24,2,0)); f.pose(t(68),t(69),hea=(-24,-6,0)); f.pose(t(70),t(71),hea=(0,-4,0)); m.pose(t(70),t(71),hea=(0,0,0)); f.face(180,t(70),t(70,3)) if 0 else None
    walk(f,t(70),t(74,2),-.40,4.4,14,face=True,arms=None,lift=.05); walk(m,t(70),t(74,2),.42,4.45,14,face=True,arms=None,lift=.05); con[-1]=('hand','R','L',t(67,2),t(69,3)); con.append(('hand2','L','R',t(71),T))
    m.pose(t(70),t(71),aL='sidelow',aR='rest'); f.pose(t(70),t(71),aR='sidelow',aL='heart')
    # ---- corps of snowflakes
    n=8; co=[M.add(K.romantic(i),scale=.97,x=(-6.6 if i%2 else 6.6),y=1.6+.55*(i//2),h=0,lod=1,name='flake%d'%i) for i in range(n)]
    for i,d in enumerate(co): d.sm=.06; d.pose(0,.05,arms='demi'); d.hide[:d.f(t(18))]=1; d.breathe(.7)
    ln=lambda s,k:(s*(2.35+.30*k),1.5+.62*k)
    for i,d in enumerate(co):
        s=-1 if i%2 else 1; k=i//2; x,y=ln(s,k); bourree(d,t(18)+.35*k,t(20,2)+.2*k,x,y,arms=['demi','second','fifthopen'],face=-s*20); d.face(-s*35,t(20,2),t(21)); 
        for q in range(2): port(d,t(20,2+0)+q*8*.0+(t(22)-t(20))*q,t(20,2)+(t(22)-t(20))*(q+1),[('second','fifthopen') if (q+k)%2 else ('fifthopen','second'),'first'])
        bourree(d,t(24)+.1*k,t(26),-x*.98,y,arms=['fifth','second'],face=0); 
        for q in range(3): b=26+2*q; balance(d,t(b),t(b,2),s*(1 if q%2 else -1),.28); balance(d,t(b,2),t(b+1),-s*(1 if q%2 else -1),.28); d.face(-s*60,t(b+1)-.2,t(b+1,1)); arabesque(d,t(b+1),t(b+2)-.1,1 if s>0 else -1,'open',up=False,low=q%2==0,hold=.8); d.face(0,t(b+2)-.2,t(b+2,.5))
        walk(d,t(32),t(34),s*(1.5+.62*k),2.5+.18*k,7,arms='demi'); d.face(-s*30,t(34),t(34,2))
        # wreath around the pair
        a0=(i+.5)/n; X,Y=2.35*np.sin(2*np.pi*a0),1.35-1.45*np.cos(2*np.pi*a0); Y=max(Y,-.1)
        for q in range(3): b=34+2*q; port(d,t(b)+.12*k,t(b+2)+.12*k,['first',('fifthopen','second') if q%2 else ('second','fifthopen'),'second','demi']); d.pose(t(b)+.12*k,t(b+1)+.12*k,che=(0,-8,s*12*(1 if q%2 else -1)),hea=(0,-8,s*10*(1 if q%2 else -1))); d.pose(t(b+1)+.12*k,t(b+2)+.12*k,che=(0,0,0),hea=(0,0,0)); d.pose(t(b)+.12*k,t(b,3)+.12*k,**{('lR' if s>0 else 'lL'):('tenF','tenB','tenS')[q]}); d.pose(t(b+1)+.12*k,t(b+1,3)+.12*k,legs='fifF')
        run(d,t(40),t(42),s*(2.6+.1*k),.7+.75*k,8,'arabB'); d.face(0,t(42),t(42,2))
        for q in range(4): b=42+q; saute(d,t(b,(k%2)*.0)+.09*k,t(b,2)+.09*k,.22,'pointe',('second','fifthopen') if q%2 else ('fifthopen','second')); balance(d,t(b,2)+.09*k,t(b+1)+.09*k,s*(1 if q%2 else -1),.22,None)
        chaines(d,t(46)+.08*k,t(48),s*(2.9-.5*k),2.2+.25*k,6,s); d.face(0,t(48),t(48,2)); bourree(d,t(48),t(50),arms=['demi','first','fifth'],face=0); d.pose(t(50),t(50,3),che=(0,-12,0),hea=(0,-12,0)); neutral(d,t(51),t(52))
        # climax: the whole wood turns around the lift
        orbit(d,t(51),t(54,2),0,1.45,2.75,(i+.5)/n,1.0 if 1 else 0,.55); d.gait(np.linspace(t(51),t(54,2),29),'run',lift=.13,plant=.5); d.pose(t(51),t(51,2),aL='second',aR='fifthopen'); d.face(0,t(54,2),t(55)); 
        for q in range(2): b=55+q; jete(d,t(b,0)+.08*k,t(b,2.4)+.08*k,s*-1.0*(1 if q%2 else -1)*.8,0,1,.30) ; d.face(0,t(b,2.4),t(b,3.4))
        orbit(d,t(57),t(60),0,1.45,2.75,np.arctan2(d.v['pos'][-1,0],-(d.v['pos'][-1,1]-1.45)/.55)/(2*np.pi),-1.0,.55); d.gait(np.linspace(t(57),t(60),25),'run',lift=.12,plant=.5); d.pose(t(57),t(57,2),aL='fifthopen',aR='second'); th=((i if s<0 else i)/7-.5)*np.pi*.92; X_,Y_=2.75*np.sin(th),1.35+1.25*np.cos(th); run(d,t(60),t(61,.6),X_,Y_,5,'demi',lift=.10); d.face(-X_*16,t(61,.4),t(61,2)); s=1 if X_<0 else -1; kneel(d,t(61,1)+.12*k,t(62,1)+.12*k,s); d.pose(t(61)+.12*k,t(62,2)+.12*k,aL='second' if s>0 else 'offer',aR='offer' if s>0 else 'second',pel=(0,10,0),che=(0,14,0),hea=(0,16,0))
        rise(d,t(66)+.1*k,t(67)+.1*k); neutral(d,t(66),t(67)); x=s*(1.35+.45*k); bourree(d,t(67),t(69),x,1.2+.72*k,arms=['demi','second'],face=-s*60); port(d,t(69),t(72),['fifthopen','fifth','second']); bourree(d,t(72),t(74,3),s*(4.6+.3*k),1.4+.7*k,arms=['demi','low'],face=0)
    def holds(M_):
        F,P=M_.solved[0],M_.solved[1]
        for c in con:
            if c[0]=='waist': [touch(P,m,a,waist(F,s,.98,.10,.03,.10),FPS,c[1],c[2]) for a,s in(('L',-1),('R',1))]
            else: tg=F['J'][:,8 if c[2]=='L' else 12].astype(float); touch(P,m,c[1],tg*.6+F['J'][:,7 if c[2]=='L' else 11]*.4,FPS,c[3],c[4],palm=.5)
    M.hooks.append(holds)
    cuts=((1,'snow_a|1.12|0|.05'),(4,'snow_b'),(7,'snow_a|1.45|0|.12'),(10,'snow_c'),(14,'snow_a|1.3|0|.08'),(18,'snow_a'),(20,'snow_b'),(24,'snow_a'),(27,'snow_a|1.25|0|.08'),(30,'snow_b'),(34,'snow_a|1.2|0|.08'),(37,'snow_c'),(41,'snow_a'),(46,'snow_a|1.25|0|.08'),(51,'snow_a'),(55,'snow_a|1.12|0|.04'),(60,'snow_a|1.2|0|.08'),(63,'snow_a|1.55|0|.13'),(67,'snow_a|1.2|0|.08'),(71,'snow_a'))
    M.skin=3                                                  # faces are small and the set is blue: keep their colour
    for b,c in cuts: M.cut(t(b) if b>1 else 0,c)
    M.fxs+= [snowfall(64,((-5,5),(-5.5,7),(0,5.4)),1,.022,.55,'snow')]
    caption(M,t(1,1),t(3),['the winter forest'],131,13); return M
def lift_(M,f,m,t0,t1,p0,p1,h0,h1,arch,con,height=.62):
    """carried lift at waist height, travelling"""
    T=t1-t0; a=t0+.16*T; b=t0+.32*T; c=t0+.82*T; d=t0+.94*T; h=np.radians(h0); off=.34
    f.go(p0[0],p0[1],t0,a); m.go(p0[0]-np.sin(h)*off*0+.0,p0[1]+.34,t0,a); f.face(h0,t0,a); m.face(h0,t0,a); m.pose(t0,a,arms='waistF',legs='stand'); f.pose(a-.1*T,a,legs='demi'); m.pose(a-.1*T,a,legs='demi',pel=(0,8,0)); neutral(m,a,b); m.pose(a,b,legs='stand')
    f.pose(a,b,lR=arch if arch!='attitude' else 'attB',lL='lifted' if arch=='arab' else 'tenF',pel=(0,18,0),che=(0,-28,0),hea=(0,-8,0)); f.pose(a,b+.1*T,aL='arabF',aR='arabS'); f.to('lift',height,a,b,'s'); f.go(p1[0],p1[1],b,c,'c'); m.go(p1[0],p1[1]+.34,b,c,'c'); m.gait(np.linspace(b,c,9),'walk',lift=.05); f.pose(b+.2*T,c,'c',aL='fifthopen',aR='arabB'); f.to('lift',0,c,d,'s'); f.pose(c,d,legs='pointe'); neutral(f,c,t1); f.pose(c,t1,arms='demi'); m.pose(d,t1,arms='rest'); con.append(('waist',t0+.02*T,d))
def press(M,f,m,t0,t1,p0,p1,con,turns=1.,arch='arab',run_in=False):
    """overhead lift, turning"""
    T=t1-t0; a=t0+.12*T; b=t0+.28*T; c=t0+.80*T; d=t0+.93*T; hd=m.v['hdg'][m.f(t0)-1,0]; base=75 if not run_in else -105
    if run_in: run(f,t0-.2,a,p0[0]-.25,p0[1]-.02,3,'second')
    else: f.go(p0[0],p0[1]-.02,t0,a)
    m.go(p0[0],p0[1]+.10,t0,a); f.face(75,t0,a); m.face(75,t0,a); m.pose(t0,a,arms='waistF',legs='demi',pel=(0,10,0)); f.pose(t0,a,legs='demi'); neutral(m,a,b); m.pose(a,b,arms='up',legs='wide',che=(0,-6,0),hea=(0,-14,0)); f.to('lift',1.36,a,b,'s'); f.go(p0[0],p0[1]+.06,a,b)
    f.pose(a,b,lR='arab' if arch=='arab' else 'attB',lL=L((.04,-.35,-.93),.99,(.6,.6,0),(.02,-.5,-.86)) if arch=='arab' else L((.06,.55,-.62),.62,(.4,.9,.2),(0,.2,-.98)),pel=(0,38,0),che=(0,-40,0),hea=(0,-22,0)); f.pose(a,b+.05*T,aL='vee' if arch=='arab' else 'second',aR='second' if arch=='arab' else 'fifthopen')
    for q in (f,m): q.go(p1[0],p1[1]+(.06 if q is f else .10),b,c,'c'); q.spin(b,c,turns,spot=False,e='c')
    m.gait(np.linspace(b,c,11),'walk',lift=.05); f.pose(b+.25*T,b+.5*T,aL='second',aR='vee'); f.to('lift',0,c,d,'s'); f.pose(c,d,legs='pointe',arms='second'); neutral(f,c,t1); m.pose(c,d,arms='waistF',legs='demi'); m.pose(d,t1,legs='stand',arms='rest'); neutral(m,c,t1); con.append(('waist',t0+.05*T,d))
def fish(M,f,m,t0,t1,con):
    """fish dive"""
    T=t1-t0; a=t0+.22*T; b=t0+.42*T; c=t0+.80*T; pirouette(f,t0,a+.02*T,1,2,'fifth',finish='close'); f.face(78,a-.05*T,a+.04*T); m.face(60,a,b); m.go(-.28,1.28,t0,a); m.pose(t0,a,arms='waistF'); f.go(.05,1.02,a,b); m.pose(a,b,lR='wide',lL=L((.15,.35,-.95),.86,(.4,.9,0),(.4,.9,-.1)),pel=(0,10,-6),che=(0,6,-8),hea=(0,10,0),aL='waistF',aR='waistF'); f.to('lift',.60,a,b); f.pose(a,b,pel=(0,88,0),che=(0,-48,0),hea=(0,-34,0),lR='fishB',lL='fishC',aL='vee',aR='second'); f.pose(b,c-.1*T,'c',aL='second',aR='vee',che=(0,-54,0)); f.to('lift',0,c,t1-.05*T); f.pose(c,t1-.05*T,legs='pointe',arms='demi'); neutral(f,c,t1-.03*T); neutral(m,c,t1); m.pose(c,t1,legs='stand'); con.append(('waist',t0,t1-.1*T))
