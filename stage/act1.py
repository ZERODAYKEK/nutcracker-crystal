from moves import *
def tuning():
    M=Movement('00_tuning',1); c=M.add(K.gent(0),scale=1.02,y=-1.35,h=180,name='maestro'); c.v['lift'][:]=-1.62; c.pose(0,.1,arms='rest'); t=M.total
    c.pose(t-3.4,t-2.4,aL='flex',aR='flex'); c.pose(t-1.3,t-.7,aL='vee',aR='vee'); c.breathe(1); M.cut(0,'theatre')
    def title(im,q,cam):
        a=np.clip((q-3.2)/1.6,0,1)
        if a>0: a=round(a*8)/8; im=text(im,'the',80,56,16,(1,.90,.62),a); im=text(im,'nutcracker',80,73,24,(1,.93,.72),a)
        b=np.clip((q-6.0)/1.2,0,1)
        if b>0: im=text(im,'music by p. i. tchaikovsky',80,92,11.5,(1,.86,.62),round(b*8)/8)
        return im
    M.posts.append(title); return M
def conduct(M,c,t0,bars,big=1.):
    """two in a bar"""
    dn=L((.40,.70,-.42),.88,(.8,-.2,-.6),(-.1,.98,-.1)); out=L((.86,.45,.10),.90,(.4,-.3,-.8),(.5,.75,.4)); up=L((.42,.52,.70),.90,(.8,-.3,-.3),(.1,.6,.8))
    for b in bars:
        a,m,z=M.t(b),M.t(b,1),M.t(b+1); h=(m-a)
        c.pose(a-.30*h,a+.02,'i',aR=dn); c.pose(a+.05*h,a+.52*h,'o',aR=out if b%2 else up); c.pose(m-.34*h,m+.02,'i',aR=dn); c.pose(m+.05*h,m+.55*h,'o',aR=up)
        if b%4 in(0,1): c.pose(a-.30*h,a+.02,'i',aL=dn); c.pose(a+.05*h,a+.8*h,'o',aL=up if b%4 else out)
        if b%4==1: c.pose(a,a+h,che=(((b//4)%3-1)*16,3,0),hea=(((b//4)%3-1)*20,0,0))
def overture():
    M=Movement('01_overture',2); M.fgw=2.4; t=M.t; T=M.total; ex=[]
    # --- the pit
    c=M.add(K.gent(0),scale=1.02,y=-1.35,h=180); c.v['lift'][:]=-1.62; c.pose(0,.05,arms='vee'); conduct(M,c,0,range(1,17)); c.hide[c.f(t(17)):c.f(t(133))]=1; c.hide[c.f(t(161)):]=1
    if 1: conduct(M,c,0,range(133,161))
    # --- the street: families arrive through the snow
    fam=[]; R=np.random.default_rng(4)
    groups=[(K.lady(0),0,1.,K.gent(1),K.girl(0),-1),(K.gent(2),0,1.,K.lady(1),K.boy(0),1),(K.lady(2),0,1.,K.gent(0),K.girl(2),-1)]
    for g,(a,_,sc,b,kid,sd) in enumerate(groups):
        s0=t(17)-1.5+g*6.2; y=1.0-.35*g
        for k,(cs,q) in enumerate(((a,1.),(b,1.04),(kid,.70))):
            d=M.add(cs,scale=q,child=q<.8,x=sd*(6.2+k*.72),y=y+.12*k,h=0,lod=1); d.pose(0,.05,arms='rest'); d.hide[:]=1; i0,i1=d.f(t(17)),d.f(t(45)); d.hide[i0:i1]=0; n=int((t(45)-s0)/.46); n+=n%2; te=s0+n*.46
            f=lambda u,k=k,sd=sd,y=y:(sd*(6.2+k*.72)+(-sd*(6.2-.35*sd*0+k*.35)-0)*np.minimum(u/.62,1)*(1.0),y+.12*k+np.where(u>.62,(u-.62)/.38*(4.95-y),0))
            d.pathfn(f,s0,te,True); d.gait(np.linspace(s0,te,n+1),'walk',lift=.07,turnout=.25); d.breathe(1)
            for w in range(n): z=s0+w*.46; d.pose(z,z+.4,'c',aL=('sidelow','rest')[w%2],aR=('rest','sidelow')[w%2]) if k==2 else None
    # --- the workshop: the toymaker finishes his nutcracker
    u=M.add(K.C['uncle'](),scale=1.05,y=.95,x=-.10,h=0,name='uncle'); u.pose(0,.05,arms='rest'); u.hide[:]=1; u.hide[u.f(t(45)):u.f(t(89))]=0; ham=L((.18,.62,-.10),.62,(.9,-.2,-.5),(-.35,.75,.55)); hit=L((.02,.80,-.52),.80,(.9,-.1,-.4),(-.35,.85,-.35)); hold=L((-.18,.80,-.55),.80,(.9,-.1,-.4),(-.5,.8,-.2)); u.pose(t(44),t(45),aL=hold,aR=ham,che=(0,16,0),hea=(0,18,0))
    for b in range(46,61):
        for k in (0,1): z=t(b,k); u.pose(z-.09,z,'i',aR=hit); u.pose(z+.03,z+.24,'o',aR=ham)
        if b%4==2: u.pose(t(b),t(b,1),hea=((-1)**(b//4)*10,18,4),che=((-1)**(b//4)*5,16,0))
    look=L((-.42,.88,-.12),.60,(.9,.0,-.6),(-.35,.80,.35)); u.pose(t(61),t(62,1),aL=look,aR=look,che=(0,-2,0),hea=(0,2,0)); u.pose(t(65),t(66),hea=(14,0,8)); u.pose(t(69),t(70),hea=(-14,0,-8)); 
    for k,b in enumerate(range(73,77)): u.pose(t(b),t(b,1),che=((9,-9)[k%2],-3,0),aL=look,aR=look)
    up=L((-.30,.62,.62),.74,(.9,.0,-.4),(-.35,.45,.70)); u.pose(t(77),t(79),aL=up,aR=up,che=(0,-10,0),hea=(0,-12,0)); u.spin(t(80),t(84),1,spot=False,e='s'); u.pose(t(85),t(87),aL=look,aR=look,che=(0,4,0),hea=(0,8,0)); ui=[i for i,q in enumerate(M.cast) if q['d'] is u][0]
    M.props.append(doll(ui,lambda q:t(61)<=q<t(89),both=True,off=(0,.0,-.20)))
    M.props.append(doll_at((-.02,.30,.905),0,lambda q:t(45)<=q<t(61)))
    # --- the front door
    v=M.add(K.C['uncle'](),scale=1.05,x=-5.4,y=1.2,h=90); v.pose(0,.05,arms='rest'); v.hide[:]=1; v.hide[v.f(t(89)):v.f(t(105))]=0; s0,s1=t(89)-.8,t(100); n=26; v.pathfn(lambda q:(-5.4+5.2*np.minimum(q/.70,1),1.2+np.where(q>.70,(q-.70)/.30*1.75,0)),s0,s1); v.gait(np.linspace(s0,s1,n+1),'walk',lift=.07,turnout=.3); v.pose(s0,s0+.1,aL='hold',aR='hold'); v.pose(t(101),t(102),aR='up'); 
    for k in range(3): v.pose(t(102,k*.5),t(102,k*.5+.2),aR='flex'); v.pose(t(102,k*.5+.25),t(102,k*.5+.45),aR='up')
    vi=len(M.cast)-1; M.props.append(giftbox(vi,lambda q:t(89)<=q<t(105)))
    for g,(cs,q,x) in enumerate(((K.girl(3),.68,-2.2),(K.boy(1),.70,-1.6),(K.lady(0),1.,-1.0))):
        d=M.add(cs,scale=q,child=q<.8,x=x-3.4,y=2.2,lod=1); d.hide[:]=1; d.hide[d.f(t(89)):d.f(t(105))]=0; d.pose(0,.05,arms='rest'); a0,a1=t(89)-1,t(95); d.pathfn(lambda w,x=x:(x-3.4+3.6*w-.2*x*w*0,2.2+1.0*np.maximum(0,w-.6)),a0,a1); d.gait(np.linspace(a0,a1,17),'walk',lift=.07); d.pose(a1,a1+.4,hea=(0,-8,0)); saute(d,t(96)+g*.2,t(97)+g*.2,.14,'pointe','vee') if q<.8 else None; saute(d,t(98)+g*.2,t(99)+g*.2,.14,'pointe','vee') if q<.8 else None
    # --- behind the parlour doors: Clara cannot wait
    cl=M.add(K.C['claradress'](),scale=.80,child=True,x=-1.2,y=.9,h=30,name='clara'); mo=M.add(K.lady(1),scale=1.02,x=1.25,y=2.1,h=-60); fa=M.add(K.gent(1),scale=1.06,x=1.95,y=2.5,h=-70); br=M.add(K.boy(1),scale=.76,child=True,x=.4,y=1.4,h=-50)
    for d in (cl,mo,fa,br): d.hide[:]=1; d.hide[d.f(t(105)):d.f(t(133))]=0; d.pose(0,.05,arms='rest'); d.breathe(1)
    mo.pose(t(105),t(106),aR='offer'); mo.pose(t(108),t(110),aR='fifthopen'); mo.pose(t(113),t(114),arms='waistF',hea=(0,14,0)); mo.sm=.08; fa.pose(t(106),t(108),aL='shade'); fa.pose(t(112),t(114),aL='rest',aR='offer')
    for k,b in enumerate(range(105,113,2)): run(cl,t(b),t(b+2)-.05,(-.2,-1.3,.0,-.7)[k],(.3,1.3,1.0,.5)[k],6,'demi',lift=.16); run(br,t(b)+.15,t(b+2)+.1,(.9,-.2,-1.2,.9)[k],(.6,.6,1.4,1.2)[k],6,'rest',lift=.16)
    cl.face(0,t(113)-.2,t(113)+.2); br.face(-40,t(113),t(113)+.3)
    for k in range(4): pasdechat(cl,t(113+k),t(114+k),(.42,-.42)[k%2],(1,-1)[k%2],.18); br.pose(t(113+k),t(113+k)+.2,arms='flex'); br.pose(t(113+k,1),t(113+k,1)+.2,arms='hold')
    pirouette(cl,t(117)-.1,t(121),1,3,'fifth',finish='close'); [saute(br,t(117+k),t(118+k),.16,'pointe','vee') for k in (0,2)]
    for k in range(4): balance(cl,t(121+2*k),t(123+2*k),(1,-1)[k%2],.35)
    br.face(90,t(121),t(121)+.3); march(br,t(121),t(125),1.3,.9,8); march(br,t(125),t(129),-.4,.8,8); br.face(20,t(129),t(129)+.3); chaines(cl,t(129),t(132),.4,.9,3,1); cl.pose(t(132),t(132,1),arms='fifthopen'); 
    # --- curtain
    for b,c_ in ((1,'theatre'),(17,'street_a'),(45,'workshop_a'),(61,'workshop_b'),(89,'street_b'),(105,'parlor_b'),(121,'parlor_b|1.3|.04|.10'),(133,'theatre'),(161,'apron')): M.cut(t(b) if b>1 else 0,c_)
    M.fxs+= [snowfall(80,((-6,6),(-6,5),(0,6)),1,.024,.70,'street_a'),snowfall(46,((-4.5,2),(-3,4),(0,4)),2,.020,.70,'street_b')]
    caption(M,t(18),t(26),['christmas eve'],128,13); caption(M,t(46),t(54),['the toymaker'],130,13)
    def title(im,q,cam):
        if q<t(6): a=np.clip((t(5,1)-q)/.8,0,1); a=round(a*8)/8; im=text(im,'the',80,56,16,(1,.90,.62),a) if a>0 else im; im=text(im,'nutcracker',80,73,24,(1,.93,.72),a) if a>0 else im; im=text(im,'music by p. i. tchaikovsky',80,92,11.5,(1,.86,.62),a) if a>0 else im
        for a0,a1,l in ((7,15.5,('performed by','a game boy color')),(134,145,('every picture, every note','is a button press')),(147,158,('the nutcracker suite','opus 71a, complete')),(163,174,('act one',))):
            a=np.clip(min((q-t(a0))/.6,(t(a1)-q)/.6),0,1); a=round(a*6)/6
            if a>0: y=74-6*(len(l)-1); im=text(im,l[0],80,y,13 if len(l)>1 else 20,(1,.92,.70),a); im=text(im,l[1],80,y+15,13,(1,.92,.70),a) if len(l)>1 else im
        return im
    M.posts.append(title); M.posts.append(curtain(t(174),T-.35,'parlor_a')); return M
def doll_at(pos,h,when,scale=.24,cos=None,wig=.0):
    c=cos or K.C['nutcracker'](); d=Dancer(8,male=True,h=h*D2R); d.pose(0,.05,arms='rest'); s=d.solve(); vec=c.vec(scale,1,1); J=np.ascontiguousarray(s['J'][4]*scale+np.array(pos),'f4')
    def f(r,t,i,M):
        if when(t): r.dancer(J,s['F'][4],s['S'][4]*0,vec,c.add(r),3999)
    return f
def curtain(t0,t1,behind,y0=16,y1=117,close_=False):
    """two halves of the painted curtain slide apart in front of the next scene"""
    cache={}
    def f(im,t,cam):
        if not t0<=t: return im
        if 'b' not in cache:
            r=Rast(3); q=getset(behind); r.bg(q['col'],q['pos'],q['gloss']); r.cam(q['cam']); r.light(**{**q['lt'],'shade':0,'refl':0}); r.begin(); cache['b']=srgb(r.render())
        u=ease((t-t0)/(t1-t0),'s'); u=1-u if close_ else u; b=cache['b']; h=y1-y0; b=b[20:20+h]; o=im.copy(); e=80*(1-u*.94); x=np.arange(160)+.5; new=b.copy(); 
        for sd in (0,1):
            xx=x if sd==0 else 160-x; m=xx<e; src=np.clip(xx/e*80,0,79.4); src=src if sd==0 else 160-src; k=np.clip(src.astype(int),0,159); cur=im[y0:y1][:,k]*(.72+.28*np.cos(xx/e*np.pi*(2+5*u))[None,:,None]*np.minimum(1,u*3)+.28*(1-np.minimum(1,u*3))); new[:,m]=cur[:,m]
        o[y0:y1]=new; return o
    return f
def giftbox(idx,when):
    from rd import lin
    def f(r,t,i,M):
        q=M.solved[idx]
        if not when(t) or q['hide'][i]: return
        a,_=hand(q,i,'L'); b,_=hand(q,i,'R'); h=q['hdg'][i]; o=(a+b)/2+A(np.sin(h),-np.cos(h),0)*.02+A(0,0,.08); x=(np.cos(h),np.sin(h),0); f0=np.concatenate([o,x,(-np.sin(h),np.cos(h),0),(0,0,1)]); m=r.mat(lin('#c82434'),spec=.3); g=r.mat(lin('#ffd870'),spec=.6); r.prop(4,f0,[.17,.13,.12],m,idx+1); r.prop(4,f0,[.030,.133,.123],g,idx+1); r.prop(4,f0,[.173,.026,.123],g,idx+1)
    return f
# ------------------------------------------------------------------ March: the party
def march_():
    M=Movement('02_march',3); t=M.t; T=M.total
    kids=[M.add(c,scale=s,child=True,x=-6.5-.6*i,y=.3,h=90,lod=1) for i,(c,s) in enumerate(((K.girl(0),.74),(K.boy(0),.77),(K.girl(2),.72),(K.boy(1),.75),(K.girl(3),.73),(K.boy(2),.78)))]
    clara=M.add(K.C['claradress'](),scale=.82,child=True,x=-6.0,y=.3,h=90,name='clara'); mo=M.add(K.lady(1),scale=1.02,x=-1.55,y=3.1,h=20,lod=1); fa=M.add(K.gent(1),scale=1.06,x=-.85,y=3.35,h=10,lod=1); m2=M.add(K.lady(0),scale=1.0,x=3.4,y=2.3,h=-35,lod=1); f2=M.add(K.gent(2),scale=1.05,x=3.9,y=2.8,h=-40,lod=1)
    un=M.add(K.C['uncle'](),scale=1.06,x=-6.5,y=1.6,h=90,name='uncle'); s1=M.add(K.C['soldier'](),scale=.94,x=-1.0,y=.9,h=0); s2=M.add(K.C['soldier'](),scale=.94,x=1.0,y=.9,h=0)
    allk=[clara]+kids; [d.pose(0,.05,arms='rest') for d in M_all(M)]; [d.breathe(1) for d in (mo,fa,m2,f2,un)]
    for d in (s1,s2): d.hide[:]=1; d.hide[d.f(t(41)):d.f(t(49))]=0
    un.hide[:un.f(t(49))]=1
    def file(b0,b1,x0,y0,x1,y1,gap=.62):
        """march in a line, four steps a bar"""
        for i,d in enumerate(allk): sg=np.sign(x1-x0); march(d,t(b0),t(b1),x1-sg*gap*i,y1+.0*i,int((b1-b0)*4),lift=.24)
    def scamper(b,F,face=0,jumps=True):
        """strings: run to new places in two bars, hop on the accents"""
        for i,d in enumerate(allk):
            x,y=F[i%len(F)]; run(d,t(b-1,3.25),t(b+2)-.05,x,y,10,'demi' if d.v is not None else None,lift=.15); d.face(face,t(b+2)-.1,t(b+2)+.2)
            if jumps: a=t(b+2,2); z=t(b+2,3); saute(d,a-.18,z-.10,.10,'stand','flexlow'); saute(d,z-.12,t(b+3,.6),.26,'pointe','vee'); d.pose(t(b+3,1),t(b+3,2),arms='rest'); 
    # a: they march in, turn the corner, and spill across the room
    for i,d in enumerate(allk): d.v['pos'][:]=(-3.6-.62*i,.35)
    for i,d in enumerate(allk): march(d,0.05,t(5),2.35-.62*i,.35,17,lift=.24)
    scamper(5,[(0,.3)]+ring(6,1.75,0,1.35,.5/6)); 
    for i,d in enumerate(allk):                      # ring dance around Clara
        if i==0: [balance(d,t(9+k),t(10+k),(1,-1)[k%2],.3,'high') for k in range(4)]; continue
        p=d.v['pos'][-1]; a0=np.arctan2(p[0],-(p[1]-1.35)/.62)/(2*np.pi); orbit(d,t(9),t(13)-.1,0,1.35,1.75,a0,1.0); d.gait(np.linspace(t(9),t(13)-.1,17),'march',lift=.18,plant=.5,turnout=.2); d.pose(t(9),t(9,1),arms='second'); d.pose(t(12),t(13),arms='rest')
    scamper(13,[(0,.1)]+[(-2.2,.4),(2.2,.4),(-1.45,1.1),(1.45,1.1),(-.75,1.75),(.75,1.75)])
    # middle: grown-ups take the floor, children skip in pairs behind
    for d in (mo,fa,m2,f2): pass
    walk(mo,t(16),t(17,2),-.55,1.0,4); walk(fa,t(16),t(17,2),-1.25,1.05,4,arms='rest'); walk(m2,t(16),t(17,2),1.35,1.0,4); walk(f2,t(16),t(17,2),.65,1.05,4,arms='rest')
    for k,(i,d) in enumerate(enumerate(allk)): x=(-2.6,-2.1,2.6,2.1,-3.0,3.0,0)[i]; walk(d,t(16,2),t(18),x,2.2+.25*(i%2)-(.0 if i else 0),5); d.face(-np.sign(x)*28,t(18),t(18,1)); [d.pose(t(18+q//2,2*(q%2)),t(18+q//2,2*(q%2)+.8),'c',arms=('hold','flex')[q%2]) for q in range(12)]
    for a,b,s in ((mo,fa,-1),(m2,f2,1)):
        a.face(70 if s<0 else -110,t(17,2),t(18)); a.face(-80,t(17,2),t(18)); b.face(80,t(17,2),t(18)); curtsy(a,t(18),t(19,2),1); bow(b,t(18),t(19,2),1)
        c=(np.array(a.v['pos'][-1])+np.array(b.v['pos'][-1]))/2; 
        for d,a0 in ((a,.25),(b,-.25)): r=.36; orbit(d,t(19,2),t(23,2),c[0],c[1],r,a0*(1 if d is a else 1),1.5,1.0,False); d.gait(np.linspace(t(19,2),t(23,2),17),'walk',lift=.07); h0=d.v['hdg'][d.f(t(19,2))-1,0]; i0,i1=d.f(t(19,2)),d.f(t(23,2)); d.v['hdg'][i0:i1,0]=h0+np.linspace(0,3*np.pi,i1-i0); d.v['hdg'][i1:]=h0+3*np.pi; d.pose(t(19,2),t(20,1),aL='fifthopen',aR='waistF'); d.pose(t(23),t(24),arms='rest')
        a.face(0,t(23,2),t(24)); b.face(0,t(23,2),t(24))
    walk(mo,t(24),t(26),-1.9,3.0,6); walk(fa,t(24),t(26),-1.2,3.3,6); walk(m2,t(24),t(26),3.3,2.4,6); walk(f2,t(24),t(26),3.9,2.8,6); [d.face(20 if d in (mo,fa) else -35,t(26),t(27)) for d in (mo,fa,m2,f2)]
    # fortissimo: two files cross
    for i,d in enumerate(allk): s=1 if i%2 else -1; k=i//2; march(d,t(25),t(27),s*(1.9-.0*k),.1+.55*k,8,lift=.24); march(d,t(27),t(29),-s*1.9,.1+.55*k,8,lift=.24)
    scamper(29,[(0,-.1)]+[(-.75,.35),(.75,.35),(-1.5,.8),(1.5,.8),(-2.25,1.25),(2.25,1.25)])
    for i,d in enumerate(allk): d.face(0,t(33)-.1,t(33)+.1); p=d.v['pos'][-1].copy(); march(d,t(33),t(35),p[0],p[1],8,lift=.26,face=False); pirouette(d,t(35),t(37),(1,-1)[i%2],2,'first',finish='close')
    scamper(37,[(0,.4)]+[(x,1.5) for x in (-2.4,-1.6,-.8,.8,1.6,2.4)]); 
    # trio: two clockwork soldiers
    for i,d in enumerate(allk): x=(0,-2.9,-2.5,2.6,3.0,-3.2,3.4)[i]; walk(d,t(40,2),t(41,3),x,(2.6,1.3,1.9,1.9,1.3,2.4,2.4)[i],6); d.face(-np.sign(x)*50,t(41,3),t(42,1)); [d.pose(t(42+q,0),t(42+q,1),'c',arms=('hold','flex')[q%2]) for q in range(6)]
    for j,d in enumerate((s1,s2)):
        beat=(t(42)-t(41))/4; d.pose(t(41)-.1,t(41),arms='rest',legs='par'); doll(None) if False else None; doll_(d,t(41),beat,28,3); d.face(0,0,.1); 
        for b in range(41,48): d.face((30,-30,90,-90,0,180,0)[b-41]*(1 if j==0 or b in(45,46,47) else -1),t(b)-.02,t(b)+.12)
        for b in (42,44,46): saute(d,t(b,2),t(b,3.4),.10,'par'); 
        march(d,t(47),t(48,2),(-1,1)[j]*.55,.7,6,lift=.30,face=False); d.pose(t(48,2),t(48,2)+.12,'o',aR='shade',aL='rest')
    # Drosselmeyer and the present
    walk(un,t(49)-.5,t(53),-.9,1.0,17,arms=('offer','heart')); march_ring=[(-2.7,.6),(-2.1,1.7),(2.4,.7),(2.9,1.5),(-1.1,2.5),(1.5,2.4)]
    for i,d in enumerate(kids): x,y=march_ring[i]; run(d,t(49)+.1*i,t(51),x,y,8,'demi'); d.face(np.degrees(np.arctan2(-.4-x,-(.9-y))),t(51),t(51,2)); [saute(d,t(52+q,(i%2)*2),t(52+q,(i%2)*2+1.8),.15,'pointe','vee') for q in (0,2)] 
    run(clara,t(50),t(52),.35,.75,8,'demi'); clara.face(-70,t(52),t(52,2)); un.face(70,t(53),t(53,2)); un.pose(t(53),t(54),che=(0,18,0),hea=(0,12,0),arms='offer'); clara.pose(t(54),t(55),arms='offer'); un.pose(t(56),t(57),che=(0,0,0),hea=(0,6,0),arms='rest'); bow(un,t(57),t(59),1)
    H_=L((.30,.35,.80),.92,(.8,-.3,-.2),(.1,.2,.97)); clara.pose(t(55,2),t(56),arms='heart',hea=(0,14,0)); clara.face(0,t(57),t(57,2)); clara.pose(t(57),t(58),aR=H_,aL='second',hea=(-14,-10,0)); un.face(40,t(59),t(60)); walk(un,t(60),t(62),-2.2,2.0,8,arms='rest'); un.face(45,t(62),t(62,2))
    # Clara dances with him held high
    k0=61
    for k in range(4): balance(clara,t(57+k),t(58+k),(1,-1)[k%2],.35,None)
    clara.go(0,.6,t(61),t(62)); 
    for k in range(4): orb=t(61+k); 
    orbit(clara,t(61),t(65),0,1.0,1.25,0.0,1.0); clara.gait(np.linspace(t(61),t(65),25),'run',lift=.15,plant=.5); clara.face(0,t(65),t(65,1)); 
    for k in range(4): pasdechat(clara,t(65+k//2,2*(k%2)),t(65+k//2,2*(k%2)+2),(.45,-.45)[k%2],(1,-1)[k%2],.2); 
    clara.pose(t(65),t(65,1),aR=H_); pirouette(clara,t(67),t(69),1,2,'fifth',finish='close'); clara.pose(t(69),t(69,1),aR=H_,aL='second',hea=(-10,-8,0))
    for i,d in enumerate(kids): [d.pose(t(57+q//2,2*(q%2)),t(57+q//2,2*(q%2)+.8),'c',arms=('hold','flex')[q%2]) for q in range(22)]
    # the whole room marches behind her
    for i,d in enumerate(allk): march(d,t(69,1) if i==0 else t(68,2),t(73),1.9-.62*i,.35,16 if i else 15,lift=.24,arms=i>0)
    clara.pose(t(69,1),t(69,2),aR=H_,aL='hip')
    for i,d in enumerate(allk): 
        if i: march(d,t(73),t(75),(-1.9,-1.2,-.5,.5,1.2,1.9)[i-1],1.45,8,lift=.24,face=False); d.face(0,t(73),t(73,2)); march(d,t(75),t(77),(-1.9,-1.2,-.5,.5,1.2,1.9)[i-1],.75,8,lift=.28,face=False)
        else: march(d,t(73),t(77),0,.0,16,lift=.24,arms=False,face=False); d.face(0,t(73),t(73,2))
    for i,d in enumerate(kids): saute(d,t(79,2)-.15,t(79,3)-.1,.10,'stand','flexlow'); saute(d,t(79,3)-.1,t(80,.8),.28,'pointe','vee'); [d.pose(t(77+q//2,2*(q%2)),t(77+q//2,2*(q%2)+.8),'c',arms=('hold','flex')[q%2]) for q in range(4)]
    pirouette(clara,t(77),t(80,2),1,3,'fifth',finish='close'); clara.pose(t(80,2),t(81),aR=H_,aL='hip')
    for i,d in enumerate(allk): p=d.v['pos'][-1].copy(); march(d,t(81),t(85),p[0]*1.05,p[1]+(.0 if i else .15),16,lift=.28,face=False,arms=i>0); 
    for i,d in enumerate(kids): d.face((60,-60)[i%2],t(83),t(83)+.15); d.face(0,t(84),t(84)+.15); saute(d,t(87,1.4),t(87,2.5),.08,'stand','flexlow'); saute(d,t(87,2.7),t(88,.2),.22,'pointe','vee'); d.pose(t(88,2.6),t(88,3),'o',arms='vee')
    clara.pose(t(81),t(81,1),aR=H_,aL='second'); spinfast(clara,t(85),t(87,2),4,'passe','fifth'); clara.pose(t(88,2.4),t(88,3),'o',aR=H_,aL='second',lR='tenS'); 
    for d in (mo,m2): d.pose(t(88,2),t(89),arms='heart')
    bow(un,t(84),t(87),1); un.pose(t(88,2),t(88,3),aR='vee')
    ci=[q['d'] for q in M.cast].index(clara); ui=[q['d'] for q in M.cast].index(un); M.props+= [doll(ui,lambda q:t(49)<=q<t(55),hand_='R',scale=.27,off=(0,0,.12)),doll(ci,lambda q:q>=t(55),hand_='R',scale=.27,off=(0,0,.12))]
    M.fgw=1.8
    for b,c_ in ((1,'parlor_a'),(9,'parlor_b'),(13,'parlor_a|1.25|-.01|.11'),(17,'parlor_b'),(25,'parlor_a'),(33,'parlor_a|1.25|-.01|.11'),(41,'parlor_b'),(49,'parlor_a|1.15|-.01|.07'),(53,'parlor_b'),(61,'parlor_a|1.25|-.01|.11'),(65,'parlor_b'),(69,'parlor_a'),(77,'parlor_a|1.25|-.01|.11'),(85,'parlor_a')): M.cut(t(b) if b>1 else 0,c_)
    return M
def M_all(M): return [q['d'] for q in M.cast]
def doll_(d,t0,beat,n,seed=0):
    R=np.random.default_rng(seed); st=[('fwd','rest'),('rest','fwd'),('flex','flexlow'),('flexlow','flex'),('second','second'),('fwd','fwd')]
    for i in range(n): a=t0+i*beat; q=st[R.integers(len(st))]; d.pose(a,a+.10,'o',aL=q[0],aR=q[1]); d.pose(a,a+.10,'o',hea=((-28,0,28)[R.integers(3)],0,(-8,0,8)[R.integers(3)]),che=((-14,0,14)[R.integers(3)],0,0)); (d.pose(a,a+.12,'o',lR=('march','par')[i%2]) if i%4<2 else d.pose(a,a+.12,'o',lL=('march','par')[i%2]))
