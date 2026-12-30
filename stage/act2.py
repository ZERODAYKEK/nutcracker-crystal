from moves import *
from plum import movement as sugarplum
def coffee_():
    """Coffee: slow, winding, by lantern light. 103 bars of 3/8 felt in one"""
    M=Movement('05_coffee',6); t=M.t; T=M.total
    d=M.add(K.coffee(0,True),y=.7,h=25,name='coffee'); d.sm=.11; d.breathe(1.4,.22); hv=L((.86,.20,.30),.80,(.3,-.6,-.7),(.35,.10,.93)); hd=L((.86,.20,-.25),.86,(.2,-.4,.9),(.45,.15,-.88)); ov=L((-.10,.30,.95),.80,(1,-.1,.1),(-.55,.05,.80)); ovb=L((.10,.05,.99),.90,(.9,-.4,0),(-.35,-.30,.88))
    w=lambda a,b,n,dur=2: [d.pose(t(a+i*(b-a)/n),t(a+(i+1)*(b-a)/n),'c',aL=(hv,hd)[i%2],aR=(hd,hv)[i%2],che=(8*(-1)**i,-4,9*(-1)**i),pel=(0,0,-6*(-1)**i),hea=(10*(-1)**i,-4,-7*(-1)**i)) for i in range(n)]
    # she is kneeling, folded, and unwinds with the first bars
    d.pose(0,.05,lL='kneelF',lR='kneelB',arms='cross',pel=(0,34,0),che=(0,30,0),hea=(0,26,0)); d.pose(t(2),t(7),pel=(0,0,0),che=(0,-10,0),hea=(0,-6,0),arms=ov); d.pose(t(7),t(9),arms='second'); w(9,14,4); 
    d.pose(t(14),t(16),lL='stand',lR='tenF',che=(0,-6,0),pel=(0,0,0)); d.pose(t(14),t(17),aL=ov,aR='second'); d.face(-25,t(16),t(18)); w(17,22,5); develope(d,t(22),t(27),1,'devF',False,('fifth','second'),hold=.80); d.face(60,t(26),t(28)); arabesque(d,t(28),t(33)-.2,1,'offer',False,penche=True,rise=.24,hold=.86)
    # winds again: she travels, one long step to a bar
    d.face(-70,t(33)-.3,t(34)); walk(d,t(33),t(41),-1.55,.9,8,False,None,.05,.5); w(33,41,8); d.face(20,t(41),t(42)); 
    cambre(d,t(42),t(46),60,ov); d.pose(t(46),t(48),aL='second',aR='shade'); develope(d,t(46),t(50)-.1,-1,'high',False,('second','fifth'),hold=.80)
    # 50-60: she turns across the floor with the veil flying
    d.pose(t(50)-.2,t(50,.6),arms='second'); d.pose(t(50),t(50,1),lL='pointe',lR='coupe'); d.go(.35,.75,t(50),t(55)); d.spin(t(50),t(55),5,1,'l'); port(d,t(50),t(55),['second',(ov,'second'),(ov,ov)]); d.face(70,t(55),t(56)); arabesque(d,t(55),t(58),-1,'open',False,rise=.3,hold=.9); d.face(0,t(58),t(59)); kneel(d,t(58),t(60),1); d.pose(t(58),t(60),aL='second',aR=hd)
    # 61-69: down on one knee: arms only, answered by the attendants
    w(60,66,5); d.pose(t(66),t(69),che=(0,-46,0),hea=(0,-26,0),arms=ov); d.pose(t(69),t(71),che=(0,0,0),hea=(0,0,0),arms='heart'); d.pose(t(70),t(72),lL='stand',lR='tenB')
    # oboe and bassoon: serpentine
    d.face(-80,t(71),t(72)); walk(d,t(72),t(78),-1.2,.5,6,False,None,.05,.5); w(72,78,6); d.face(80,t(78),t(79)); walk(d,t(78),t(84),.6,.6,6,False,None,.05,.5); w(78,84,6); d.face(0,t(83,1),t(85))
    attitude(d,t(84),t(89),1,False,rise=.25,hold=.9,arms=(ov,'second')); d.spin(t(85,1),t(88),1,False,'c')
    # farewell: folds back into the dark
    port(d,t(89),t(95),[(hv,hd),(ov,ov),'second']); kneel(d,t(93),t(97),1); d.pose(t(96),t(101),pel=(0,34,0),che=(0,32,0),hea=(0,28,0),arms='cross'); d.go(0,.7,t(89),t(93))
    # attendants
    pos=((-2.0,2.3),(2.0,2.3),(-3.0,1.5),(3.0,1.5)); at=[]
    for i,(x,y) in enumerate(pos):
        a=M.add(K.coffee(i+1,False),scale=.97,x=x,y=y,h=-np.sign(x)*35,lod=1); a.sm=.11; a.breathe(1,.22); s=np.sign(x); k=i//2; at.append(a); a.pose(0,.05,lL='kneelF',lR='kneelB',arms='low'); of=.45*k
        for q in range(int((T-6)/3.34)): b=q*2+5; (a.pose(t(b)+of,t(b+2)+of,'c',aL=(hv,hd)[(q+(s>0))%2],aR=(hd,hv)[(q+(s>0))%2],che=(7*(-1)**q,-3,9*(-1)**q*s),hea=(8*(-1)**q,0,-6*(-1)**q*s)) if t(b+2)+of<t(97) else None)
        a.pose(t(22)+of,t(25)+of,lL='stand',lR='tenS' if s>0 else 'stand'); a.pose(t(24)+of,t(25)+of,legs='stand'); a.face(-s*70,t(25),t(26)); walk(a,t(26)+of,t(34)+of,x*.80,y+.65*(1 if k==0 else -.2),8,False,None,.05,.5); a.face(-s*15,t(34),t(35)); [develope(a,t(b)+of,t(b+4)+of-.1,int(s)*(1 if j%2 else -1),'devS' if j%2 else 'devF',False,'second') for j,b in enumerate((36,42,46))]
        walk(a,t(50)+of,t(56)+of,x,y,6,False,None,.05,.5); a.face(-s*35,t(56),t(57)); kneel(a,t(58)+of,t(60)+of,int(s)); a.pose(t(60)+of*2,t(63)+of*2,che=(0,-40,0),hea=(0,-22,0),arms=ov); a.pose(t(64)+of,t(66)+of,che=(0,0,0),hea=(0,0,0)); a.pose(t(69)+of,t(71)+of,legs='stand'); orbit(a,t(71)+of,t(87)+of*.5,0,1.35,abs(x)*.98,np.arctan2(x,-(y-1.35)/.62)/(2*np.pi),1.0*(1 if k else -1),.50); a.gait(np.linspace(t(71)+of,t(87)+of*.5,17),'walk',lift=.05,turnout=.5); a.face(-s*30,t(87)+of,t(89)+of); kneel(a,t(91)+of,t(95)+of,int(s)); a.pose(t(95)+of,t(101),pel=(0,30,0),che=(0,28,0),hea=(0,26,0),arms='low')
    for b,c in ((1,'coffee_a|1.15|0|.06'),(9,'coffee_b'),(17,'coffee_a|1.25|0|.08'),(22,'coffee_c'),(28,'coffee_b'),(33,'coffee_a|1.12|0|.06'),(42,'coffee_b|1.42|-.145|.10'),(50,'coffee_a|1.2|0|.08'),(58,'coffee_b'),(64,'coffee_c'),(71,'coffee_a|1.12|0|.06'),(84,'coffee_b'),(89,'coffee_a|1.25|0|.08')): M.cut(t(b) if b>1 else 0,c)
    R=np.random.default_rng(3); n=46; ph=R.random((n,4))
    def steam(tm,cam):
        """slow coils of steam over the cup and the pot"""
        o=np.zeros((n,8)); u=(ph[:,0]+tm*.10)%1; src=np.where((np.arange(n)%3==0)[:,None],np.array([[-1.75,3.4,2.2]]),np.array([[3.7,3.9,1.05]])); src[np.arange(n)%6==1]=(2.55,3.2,.55); a=ph[:,1]*6.28+u*7; r=.10+.35*u; o[:,0]=src[:,0]+r*np.sin(a); o[:,1]=src[:,1]; o[:,2]=src[:,2]+u*1.9; o[:,3]=.10+.26*u; k=np.sin(np.pi*u)**1.5*.10; o[:,4:7]=np.array([1.,.78,.62])*k[:,None]; o[:,7]=2; return o
    M.fxs.append(steam); caption(M,t(1,1),t(5),['coffee'],130,14); return M
def tea_():
    """Tea: porcelain, blossom, parasols. 32 bars of 4/4"""
    M=Movement('06_tea',7); t=M.t; T=M.total; ld=[M.add(K.tea(0),scale=.97,x=-.65,y=.5,h=0),M.add(K.tea(1),scale=.97,x=.65,y=.5,h=0)]; co=[M.add(K.tea(i%2),scale=.94,x=(-1.9,1.9,-3.0,3.0)[i],y=(1.9,1.9,1.3,1.3)[i],h=0,lod=1) for i in range(4)]
    pt=('hoop','demi'); up=L((.28,.38,.62),.80,(.9,-.2,-.4),(.0,.25,.96)); beat=t(2)-t(1); q4=beat/4
    for d in ld+co: d.pose(0,.05,aR=up,aL='hip'); d.breathe(.6)
    def hops(d,b0,b1,dx=0.,s=1,st=.5):
        """tiny quick steps on the toes, one to a half-beat"""
        a,b=t(b0),t(b1); d.pose(a-.05,a+.12,lL='pointe',lR='pointeB'); n=int(round((b1-b0)*8)); x,y=d.v['pos'][-1]; d.go(x+dx,y,a,b,'c')
        for k in range(n): z=a+k*(b-a)/n; w=('lL','lR')[k%2]; d.pose(z-.04,z+.07,'o',**{w:'coupe'}); d.pose(z+.10,z+.19,**{w:'pointe'}); 
        for k in range(int((b1-b0)*4)): z=a+k*q4; d.pose(z-.05,z+.12,'o',hea=((13,-13)[k%2],0,(9,-9)[k%2]),che=(0,0,(5,-5)[k%2]))
    def flourish(d,b,s=1,big=0):
        """answers the flute's run: a whirl that opens like a flower"""
        a=t(b); 
        if big==0: d.pose(a-.1,a+.15,lL='pointe',lR='passe'); d.pose(a,a+.3,aL='fifthopen',aR=up); d.spin(a,t(b,2.6),2*s,e='c'); d.pose(t(b,2.6),t(b,3),lR='pointeB'); arabesque(d,t(b,3),t(b+1,1),s,'second',up=True,low=True,rise=.35,hold=.8,close_=True)
        elif big==1: tucks(d,a-.12,t(b,1.6),.42,'vee'); saute(d,t(b,1.6),t(b,3.2),.34,'pointe',(('second'),up),turn=s); d.pose(t(b,3.2),t(b,3.8),aR=up,aL='hip')
        else: chaines(d,a,t(b,3.4),d.v['pos'][-1,0],d.v['pos'][-1,1],3,s); 
        d.pose(t(b+1,.6),t(b+1,1),aR=up,aL='hip')
    ALL=ld+co; side=[-1,1,-1,1,-1,1]
    for i,d in enumerate(ALL): plie(d,t(1),t(1,2)); plie(d,t(1,2),t(2)); hops(d,2,3,side[i]*(-.25 if i<2 else .0))
    for k,b in enumerate((3,7,11,15,19,23)):
        for i,d in enumerate(ld): flourish(d,b,side[i],(0,1,0,1,2,1)[k])
        for i,d in enumerate(co): s=side[i+2]; d.pose(t(b)+.06*i,t(b,2)+.06*i,che=(0,-6,s*16*(-1)**k),hea=(0,-6,s*12*(-1)**k)); d.pose(t(b,2)+.06*i,t(b+1)+.06*i,che=(0,0,0),hea=(0,0,0)); d.spin(t(b+1)+.06*i,t(b+1,3)+.06*i,s,spot=True); d.pose(t(b+1),t(b+1,.6),lL='pointe',lR='passe'); d.pose(t(b+1,2.6),t(b+1,3.2),lR='pointeB')
        for i,d in enumerate(ld): (hops(d,b+1.25,b+2,side[i]*(.5,-.5)[k%2]),)
    X=(((-1.15,.35),(1.15,.35)),((-.45,.95),(.45,.95)),((-1.3,.6),(1.3,.6)),((-.6,.3),(.6,.3)),((-1.,.8),(1.,.8)),((-.65,.4),(.65,.4)))
    Y=(((-2.6,1.2),(2.6,1.2),(-1.6,2.2),(1.6,2.2)),((-1.4,1.6),(1.4,1.6),(-2.6,1.6),(2.6,1.6)),((-2.4,.9),(2.4,.9),(-1.5,2.3),(1.5,2.3)),((-1.8,1.5),(1.8,1.5),(-2.9,1.5),(2.9,1.5)),((-2.2,1.9),(2.2,1.9),(-2.8,.9),(2.8,.9)),((-1.7,1.4),(1.7,1.4),(-2.7,1.4),(2.7,1.4)))
    for k,b in enumerate((5,9,13,17,21,25)):                 # plucked strings
        for i,d in enumerate(ld): x,y=X[k][i]; bourree(d,t(b),t(b+1),x,y,arms=None,face=0,rate=10); d.pose(t(b),t(b,1),aL=('offer','second')[k%2],aR=up); hops(d,b+1,b+2 if k<5 else b+1.9,0); 
        for i,d in enumerate(co): x,y=Y[k][i]; bourree(d,t(b),t(b+1),x,y,arms=None,face=0,rate=10); hops(d,b+1,b+2,0)
    a0=t(27)                                                  # the last rush
    for i,d in enumerate(ALL):
        r=1.0 if i<2 else 2.3; p=d.v['pos'][-1]; an=np.arctan2(p[0],-(p[1]-1.1)/.58)/(2*np.pi); orbit(d,a0,t(31),0,1.1,r,an,(1.5 if i<2 else -1.),.58); d.gait(np.linspace(a0,t(31),33),'run',lift=.11,plant=.5); d.pose(a0,a0+.4,aR='up',aL='second'); d.face(0,t(31),t(31,1)); saute(d,t(31,.8),t(31,2.6),.25,'pointe',('second',up)); d.pose(t(31,2.7),t(31,3)+.05,'o',lR='tenF',lL='demi',aL='second',aR='up',che=(0,-8,0),hea=(side[i]*12,-6,0)); d.pose(t(32,1),t(33),pel=(0,16,0),che=(0,14,0),hea=(0,12,0),aL='offer')
    cols=(('#fff4e0','#e8504a'),('#fff4e0','#2f9a68')); M.props+= [parasol(i,cols[i%2] if i<2 else cols[(i+1)%2]) for i in range(6)]
    for b,c in ((1,'tea_a|1.15|0|.05'),(5,'tea_b'),(9,'tea_a|1.25|0|.07'),(13,'tea_b'),(17,'tea_a|1.15|0|.05'),(21,'tea_b'),(25,'tea_a|1.2|0|.06')): M.cut(t(b) if b>1 else 0,c)
    caption(M,t(1),t(3),['tea'],130,14); return M
def candy_():
    """Candy Canes: the Trepak. 80 bars of 2/4"""
    M=Movement('07_trepak',8); t=M.t; T=M.total; ld=M.add(K.candy(0),scale=1.04,x=0,y=.6,h=0,name='cane'); P=((-1.35,1.25),(1.35,1.25),(-2.55,1.75),(2.55,1.75)); co=[M.add(K.candy(1 if i<2 else 0),scale=1.0,x=x*2.6,y=y,h=0,lod=1) for i,(x,y) in enumerate(P)]; A_=[ld]+co; b_=lambda b,q=0:t(b,q)
    for d in A_: d.pose(0,.05,arms='hip',legs='wide'); d.sm=.028
    sd=lambda i:(-1 if i%2 else 1)
    def accent(ds,b,kind):
        for i,d in enumerate(ds): a,z=t(b)-.17,t(b+1,.7); (toetouch(d,a,z,.66) if kind=='toe' else splitjump(d,a,z,.62,sd(i)) if kind=='split' else tucks(d,a,z,.60,'vee') if kind=='tuck' else tucks(d,a,z,.55,'fold',turn=sd(i)) if kind=='turn' else splitjump(d,a,z,.6,sd(i),turn=sd(i)))
    # 1-8 the leader alone
    accent([ld],1,'toe'); heelclick(ld,t(2),(t(3)-t(2))/2,2); accent([ld],3,'split'); heelclick(ld,t(4),(t(5)-t(4))/2,2); squatkicks(ld,t(5),(t(6)-t(5))/2,5); spinfast(ld,t(7,1),t(9)-.2,3,'coupe','fold')
    # 9-16 the others burst in
    for i,d in enumerate(co): d.face(-90*np.sign(P[i][0]) if 0 else np.degrees(np.arctan2(-P[i][0],.0001)),0,.1); run(d,t(7,1)+.05*i,t(9)-.1,P[i][0],P[i][1],5,'second'); d.face(0,t(9)-.15,t(9)+.05)
    accent(A_,9,'tuck'); [heelclick(d,t(10),(t(11)-t(10))/2,2) for d in A_]; accent(A_,11,'toe'); [heelclick(d,t(12),(t(13)-t(12))/2,2) for d in A_]; [squatkicks(d,t(13),(t(14)-t(13))/2,5) for d in co]; saute(ld,t(13),t(14),.45,'pointe','fold',turn=2); saute(ld,t(14),t(15),.45,'pointe','fold',turn=2); spinfast(ld,t(15),t(17)-.2,4,'passe','fifth'); [spinfast(d,t(15,1),t(17)-.2,2,'coupe','fold') for d in co]
    # 17-24 two and two
    accent([ld]+co[:2],17,'split'); accent(co[2:],17,'toe'); [heelclick(d,t(18),(t(19)-t(18))/2,2) for d in A_]; accent([ld]+co[:2],19,'toe'); accent(co[2:],19,'split'); [heelclick(d,t(20),(t(21)-t(20))/2,2) for d in A_]
    for i,d in enumerate(co): x,y=P[i]; run(d,t(21),t(23),-x,y,8,'second',lift=.2); d.face(0,t(23)-.1,t(23)+.08); tucks(d,t(23)-.1,t(24),.4,'vee'); d.pose(t(24),t(24,1),arms='hip',legs='wide')
    squatkicks(ld,t(21),(t(22)-t(21))/2,4); spinfast(ld,t(23),t(25)-.2,4,'secS','second')
    # 25-32 full force
    accent(A_,25,'toe'); accent(A_,27,'turn'); [heelclick(d,t(26),(t(27)-t(26))/2,2) for d in A_]; [heelclick(d,t(28),(t(29)-t(28))/2,2) for d in A_]; [squatkicks(d,t(29),(t(30)-t(29))/2,5,('fold','second')[i%2]) for i,d in enumerate(A_)]; [spinfast(d,t(31,1),t(33)-.15,3,'coupe','fold') for d in A_]
    # 33-48 the basses growl: low stalking ring round the leader
    for i,d in enumerate(co):
        an=np.arctan2(d.v['pos'][-1,0],-(d.v['pos'][-1,1]-1.15)/.62)/(2*np.pi); r=np.hypot(d.v['pos'][-1,0],(d.v['pos'][-1,1]-1.15)/.62); orbit(d,t(33),t(41),0,1.15,1.95,an,1.0); d.gait(np.linspace(t(33),t(41),33),'run',lift=.18,plant=.5,bend=.90); d.pose(t(33),t(33,1),che=(0,16,0),pel=(0,10,0),arms='second'); [d.pose(t(33+q),t(33+q)+.15,'o',aL=('hip','up')[(q//2)%2],aR=('up','hip')[(q//2)%2]) for q in range(0,8,2)]; neutral(d,t(40,1),t(41)); d.face(0,t(41)-.1,t(41)+.1)
        [accent([d],41+2*q,('tuck','split')[q%2]) if (i%2)==(q%2) else heelclick(d,t(41+2*q),(t(42)-t(41))/2,4) for q in range(4)]
    [saute(ld,t(33+q),t(34+q)-.03,.22,'stand',('hip','up') if q%2 else ('up','hip')) for q in range(4)]; squatkicks(ld,t(37),(t(38)-t(37))/2,7); [tucks(ld,t(41+2*q)-.15,t(42+2*q,.6),.62,'vee',turn=(1,-1)[q%2]) for q in range(4)]; [heelclick(ld,t(42+2*q,.7),(t(42)-t(41))/2,2) for q in range(4)]
    # 49-56 crashes
    kinds=('toe','split','turn','toe')
    for q in range(4): accent(A_ if q%2==0 else [ld]+co[2:],49+2*q,kinds[q]); [heelclick(d,t(50+2*q,.8),(t(42)-t(41))/2,1) for d in A_]
    # 57-80 coda, faster and faster
    [squatkicks(d,t(57),(t(58)-t(57))/2,7,('fold','hip')[i%2]) for i,d in enumerate(A_)]
    for i,d in enumerate(co): s=np.sign(P[i][0]); run(d,t(61),t(63),s*(1.1+.9*(i//2)),.9+.7*(i//2),8,'second',lift=.2); d.face(0,t(63)-.1,t(63)+.08); accent([d],63,'toe'); accent([d],65,'split'); an=np.arctan2(d.v['pos'][-1,0],-(d.v['pos'][-1,1]-1.15)/.62)/(2*np.pi); orbit(d,t(67),t(73),0,1.15,2.1,an,-1.5); d.gait(np.linspace(t(67),t(73),37),'run',lift=.2,plant=.5); d.pose(t(67),t(67,1),arms='second'); d.face(0,t(73)-.05,t(73)+.1)
    spinfast(ld,t(61),t(63)-.1,5,'secS','second'); accent([ld],63,'turn'); accent([ld],65,'toe'); [tucks(ld,t(67+q)-.12,t(68+q)-.05,.5,'vee',turn=1) for q in range(0,6)]
    for i,d in enumerate(A_):
        dt=(t(74)-t(73))/2; squatkicks(d,t(73),dt,8); 
        if i==0: spinfast(d,t(77),t(80),7,'passe','fifth')
        else: spinfast(d,t(77),t(80),5,'coupe','fold')
        d.face(0,t(80)-.1,t(80)+.05); d.pose(t(80,.2),t(80,.8),'o',arms='vee',lL='kneelF',lR='kneelB') if i else (d.pose(t(80,.0),t(80,.7),'o',arms='vee',legs='wide',che=(0,-14,0),hea=(0,-12,0)))
    for b,c in ((1,'candy_b'),(8,'candy_a|1.12|0|.05'),(17,'candy_b'),(25,'candy_a|1.2|0|.07'),(33,'candy_a|1.12|0|.05'),(41,'candy_b'),(49,'candy_a|1.2|0|.07'),(57,'candy_b'),(63,'candy_a|1.12|0|.05'),(73,'candy_a|1.25|0|.08')): M.cut(t(b) if b>1 else 0,c)
    caption(M,t(1),t(4),['candy canes'],131,14)
    n=90; R=np.random.default_rng(8); q=R.random((n,6))
    def confetti(tm,cam):
        d=tm-t(80,.2)
        if d<0: return None
        o=np.zeros((n,8)); o[:,0]=(q[:,0]-.5)*7+.2*np.sin(tm*3+q[:,3]*6); o[:,1]=-1+q[:,1]*4; o[:,2]=np.maximum(5.2+q[:,2]*2-d*(1.6+q[:,3]),.02); o[:,3]=.03+.02*q[:,4]; c=np.array([(1.,.15,.2),(1,1,1),(.1,.75,.4),(1,.8,.2)])[(q[:,5]*4).astype(int)]; o[:,4:7]=c; o[:,7]=.4; return o
    M.fxs.append(confetti); return M
def marzipan_():
    """Marzipan: the Dance of the Reed Flutes"""
    M=Movement('08_marzipan',9); t=M.t; T=M.total; X=((0,.45),(-1.15,.95),(1.15,.95),(-2.2,1.5),(2.2,1.5)); D=[M.add(K.marzipan(i),scale=(1. if i<3 else .97),x=x,y=y,h=0,lod=int(i>2)) for i,(x,y) in enumerate(X)]; sd=(1,-1,1,-1,1)
    fl=dict(aL='fluteL',aR='fluteR'); [d.pose(0,.05,**fl) for d in D]; [d.breathe(.5) for d in D]; beat=(t(3)-t(2))/4
    def pique(d,b,q0,n,s,dx=0):
        """crisp little picks at the floor, two to a bar"""
        x,y=d.v['pos'][-1]; d.go(x+dx,y,t(b,q0),t(b,q0)+n*2*beat,'c')
        for k in range(n): a=t(b,q0)+k*2*beat; w,o=('lR','lL') if (k%2==0)==(s>0) else ('lL','lR'); d.pose(a-.12,a+.10,'o',**{o:'pointe',w:'passe'}); d.pose(a+.26,a+.50,**{w:'pointeB'}); d.pose(a-.1,a+.2,che=((6,-6)[k%2],-3,(6,-6)[k%2]*s),hea=((14,-14)[k%2]*s,0,(7,-7)[k%2]*s))
    def theme(b,face=0,mir=1):
        """flutes: four bars of steps, then a pose that hangs in the air"""
        for i,d in enumerate(D):
            s=sd[i]*mir; d.pose(t(b)-.2,t(b)+.1,**fl); pique(d,b,0,4,s,.30*s*0+.22*mir); d.pose(t(b+2)-.1,t(b+2)+.2,lL='pointe',lR='pointeB'); d.bourree(t(b+2),t(b+3)); d.spin(t(b+2),t(b+3),s,e='c'); develope(d,t(b+3)-.05,t(b+4)-.05,s,'tenF',True,None if 0 else 'demi',hold=.85); d.pose(t(b+4)-.1,t(b+4)+.2,**fl); pique(d,b+4,0,4,-s,-.22*mir); d.face(60*s,t(b+6)-.2,t(b+6)+.2); arabesque(d,t(b+6),t(b+8)-.05,s,'open',low=i>2,rise=.28,hold=.84); d.face(0,t(b+8)-.3,t(b+8)+.1)
    for d in D: plie(d,t(1),t(2)); plie(d,t(2),t(3)-.05)
    theme(3,0,1); theme(11,0,-1)
    # english horn: canon of long lines
    for i,d in enumerate(D):
        o=(0,.35,.35,.7,.7)[i]; s=sd[i]; d.pose(t(19)-.2+o,t(19,1)+o,arms='demi'); [balance(d,t(19+k)+o,t(20+k)+o,s*(1,-1)[k%2],.30,'high') for k in range(2)]; attitude(d,t(21)+o,t(23)+o-.05,s,rise=.35,hold=.85); bourree(d,t(23)+o,t(25)+o,arms=['first','fifth','second'],face=0); pirouette(d,t(25),t(27)-.05,s,2,'first',finish='close')
    # theme again in a V that turns inside out
    V=((0,1.5),(-1.0,1.0),(1.0,1.0),(-2.0,.5),(2.0,.5))
    for i,d in enumerate(D): bourree(d,t(26),t(27),*V[i],None,0)
    theme(27,0,1); theme(35,0,-1)
    # trumpets in F sharp minor: the pastry turns military
    for i,d in enumerate(D):
        s=sd[i]; d.pose(t(43)-.2,t(43)+.1,arms='hip'); L_=((-2.0,.7),(-1.0,.7),(0,.7),(1.0,.7),(2.0,.7))[(2,1,3,0,4)[i]]; march(d,t(42,2),t(45),*L_,10,lift=.22,face=False,arms=False); d.pose(t(43),t(43)+.2,arms='hip')
        for k in range(4): a=t(45+k); w=('lR','lL')[k%2]; d.pose(a-.1,a+.12,'o',**{w:'batF'}); d.pose(a+.35*beat*2,a+2*beat,**{w:'pointe'}); w=('lL','lR')[k%2]; a=t(45+k,2); d.pose(a-.1,a+.12,'o',**{w:'batF'}); d.pose(a+.7*beat,a+2*beat,**{w:'pointeB'}); d.pose(t(45+k)-.05,t(45+k)+.15,'o',hea=((40,-40)[k%2],0,0))
        for k in range(2): a=t(49+k)+.12*i; pirouette(d,a,a+(t(50)-t(49))*.95,1,1,'first',finish='close',prep=.2)
        d.face(90,t(51)-.1,t(51)+.15); march(d,t(51),t(53),L_[0]*.6+.55,.7,8,lift=.24,face=False,arms=False); d.face(-90,t(53)-.05,t(53)+.2); march(d,t(53),t(55),L_[0]*.6-.55,.7,8,lift=.24,face=False,arms=False); d.face(0,t(55)-.05,t(55)+.2); d.pose(t(55),t(55,1),arms='hip')
        for k in range(3): o=.12*(4-abs(L_[0]))*0+.10*(L_[0]+2); saute(d,t(55+k)+o,t(55+k,3.4)+o,.20,'pointe',('second','fifthopen') if k%2 else ('fifthopen','second')); 
        bourree(d,t(58),t(59),*X[i],arms='demi',face=0)
        balance(d,t(59),t(60),s,.25,'high'); balance(d,t(60),t(61)-.1,-s,.25,'high')
    theme(61,0,1)
    for i,d in enumerate(D): s=sd[i]; d.pose(t(69)-.2,t(69)+.1,**fl); pique(d,69,0,4,s); pirouette(d,t(71),t(73),s,3 if i==0 else 2,'fifth' if i==0 else 'first',finish='close'); d.pose(t(73),t(73,1),**fl); pique(d,73,0,3,-s); d.face(65*s if i else 40,t(74,2),t(75)); arabesque(d,t(75)-.05,T,s,'open',low=i>0,rise=.22,hold=3,close_=False)
    M.props+= [flute(i,lambda q:any(a<=q<b for a,b in fz)) for i in range(5)]; fz=[(0,t(6)-.1),(t(7)-.05,t(9)-.1),(t(11)-.1,t(14)-.1),(t(15)-.05,t(17)-.1),(t(27)-.05,t(30)-.1),(t(31)-.05,t(33)-.1),(t(35)-.05,t(38)-.1),(t(39)-.05,t(41)-.1),(t(61)-.05,t(64)-.1),(t(65)-.05,t(67)-.1),(t(69)-.05,t(71)-.05),(t(73)+.1,t(75)-.1)]
    for b,c in ((1,'marzipan_a|1.12|0|.05'),(7,'marzipan_b'),(11,'marzipan_a|1.2|0|.07'),(19,'marzipan_b'),(23,'marzipan_a|1.12|0|.05'),(31,'marzipan_b'),(35,'marzipan_a|1.15|0|.06'),(43,'marzipan_a|1.25|0|.08'),(51,'marzipan_b'),(55,'marzipan_a|1.2|0|.07'),(61,'marzipan_a|1.12|0|.05'),(67,'marzipan_b'),(71,'marzipan_a|1.2|0|.07')): M.cut(t(b) if b>1 else 0,c)
    caption(M,t(1),t(3,2),['marzipan'],130,14); M.grade=light_plot((0,1,1,1),(69,1,1,1),(77,.80,.72,1),(95,.80,.72,1),(103,1,1,1)); return M
def sweets_():
    """the second act opens: Clara and the prince are welcomed to the kingdom of sweets"""
    M=Movement('04b_sweets',13); t=M.t; T=M.total; cl=M.add(K.C['clara'](),scale=.96,x=-4.4,y=1.0,h=80); pr=M.add(K.C['prince'](),scale=1.06,x=-5.1,y=1.2,h=80); sp=M.add(K.C['sugar'](),x=1.0,y=2.6,h=-25); o=[]
    for d,a in ((cl,'demi'),(pr,'rest'),(sp,'demi')): d.pose(0,.05,arms=a); d.breathe(.8)
    walk(cl,.1,t(3),-.95,1.0,12,arms=('heart','sidelow'),lift=.05); walk(pr,.1,t(3),-1.65,1.25,12,arms='rest',lift=.05); cl.pose(t(1,2),t(2,1),hea=(-20,-10,0)); cl.pose(t(2,2),t(3),hea=(16,-12,0),aL='chin'); pr.pose(t(2),t(3),aL='fifthopen'); pr.pose(t(3,1),t(4),aL='rest')
    bourree(sp,t(1),t(3),.55,1.15,arms=['first','fifth','second'],face=-15); sp.face(-45,t(3),t(3,2)); curtsy(sp,t(3,1),t(4,2),1,'second'); curtsy(cl,t(4),t(5,1),-1); bow(pr,t(4),t(5,1),1); cl.face(60,t(3),t(3,2)); pr.face(60,t(3),t(3,2))
    sp.pose(t(4,3),t(5,2),aR='fifthopen',aL='offer'); sp.face(10,t(5),t(5,2)); cl.face(15,t(5,1),t(6)); pr.face(15,t(5,1),t(6)); cl.pose(t(5,1),t(6),arms='heart',che=(0,-6,0),hea=(0,-10,0)); develope(sp,t(5,1),t(6,3),1,'devS',arms=('second','fifth'),hold=.9,close_=True); pr.pose(t(5,2),t(6),aR='heart',aL='sidelow')
    P=((K.marzipan(1),-3.3,3.2),(K.tea(0),-2.5,3.5),(K.candy(0),-1.7,3.75),(K.coffee(0),1.7,3.75),(K.tea(1),2.5,3.5),(K.marzipan(0),3.3,3.2),(K.candy(1),2.95,2.5),(K.flower(0),-2.95,2.5))
    for i,(c,x,y) in enumerate(P): d=M.add(c,scale=.97,x=x,y=y,h=-x*9,lod=1); d.pose(0,.05,arms='rest' if c.k.get('male') else 'demi'); d.breathe(1); d.pose(t(5)+.07*i,t(5,2)+.07*i,aL='fifthopen' if x<0 else 'second',aR='fifthopen' if x>0 else 'second'); (bow if c.k.get('male') else curtsy)(d,t(3)+.05*i,t(4,2)+.05*i,1)
    for d in (cl,pr): i=M_ix(M,d)
    M.cut(0,'palace_a|1.12|0|.05'); M.cut(t(3),'palace_b'); M.cut(t(5),'palace_a|1.2|0|.07')
    def card(im,q,cam):
        a=np.clip(min((q-1.0)/.6,(t(3)-.3-q)/.6),0,1); a=round(a*6)/6; return text(text(im,'act two',80,30,19,(1,.98,.92),a),'the kingdom of sweets',80,47,12,(1,.98,.92),a) if a>0 else im
    M.posts.append(card); M.fxs.append(snowfall(40,((-4.5,4.5),(-1,6),(0,5)),9,.020,.18,None,(1.9,1.5,1.7))); return M
def M_ix(M,d): return [q['d'] for q in M.cast].index(d)
