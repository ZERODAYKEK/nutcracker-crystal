from moves import *
def flowers_():
    """Waltz of the Flowers, 372 bars"""
    M=Movement('09_flowers',10); t=M.t; T=M.total; n=8; F=[M.add(K.flower(i),scale=.97,x=0,y=1.2,h=0,lod=1,name='flower%d'%i) for i in range(n)]; D=M.add(K.C['dew'](),scale=1.0,x=0,y=4.4,h=0,name='dew'); D.breathe(.5)
    sg=[(-1 if i%2 else 1) for i in range(n)]
    LN=[((i%4-1.5)*1.45+(.0 if i<4 else .0),.45 if i<4 else 1.75) for i in range(n)]; LN=[(x+(.36 if i>=4 else -.36),y) for i,(x,y) in enumerate(LN)]
    BQ=[(1.05*np.sin(2*np.pi*(i+.5)/n),1.25-.62*np.cos(2*np.pi*(i+.5)/n)) for i in range(n)]
    def an(d,cx=0,cy=1.2,sq=.58): p=d.v['pos'][-1]; return np.arctan2(p[0]-cx,-(p[1]-cy)/sq)/(2*np.pi)
    def goto(d,b0,b1,x,y,arms='demi',face=0): run(d,t(b0),t(b1),x,y,int(round((b1-b0)*3)),arms,lift=.10); d.face(face,t(b1)-.2,t(b1)+.15)
    def wA(d,b,s,dx=.30,hi='sweep'):
        """four bars: rock, rock, and a full waltz turn in place"""
        balance(d,t(b),t(b+1),s,dx,hi); balance(d,t(b+1),t(b+2),-s,dx,hi); x,y=d.v['pos'][-1]; d.pose(t(b+2)-.05,t(b+2)+.1,che=(0,0,0),hea=(0,0,0)); waltzturn(d,t(b+2),t(b+4),x,y,2,s*1.0); d.pose(t(b+4)-.1,t(b+4)+.1,che=(0,0,0),hea=(0,0,0))
    def wring(d,b0,b1,r,turns,cx=0,cy=1.2,sq=.58,spin=None,arms=True):
        a,b=t(b0),t(b1); orbit(d,a,b,cx,cy,r,an(d,cx,cy,sq),turns,sq,face=spin is None); bars=int(round(b1-b0)); d.gait(np.linspace(a,b,bars*3+1),'waltz',lift=.09,plant=.6,rel=[0,.10,.10],turnout=.5)
        if spin is not None: d.v['hdg'][d.f(a):]=d.v['hdg'][d.f(a)-1]; d.spin(a,b,spin,spot=False,e='l')
        if arms:
            for q in range(bars): d.pose(t(b0+q),t(b0+q+1)-.05,'c',aL=('fifthopen','second')[q%2],aR=('second','fifthopen')[q%2],che=(0,-4,(8,-8)[q%2]),hea=(0,-4,(8,-8)[q%2]))
    # ---- introduction: a bouquet of closed buds
    for i,d in enumerate(F):
        x,y=BQ[i]; d.v['pos'][:]=(x,y); d.v['hdg'][:]=np.radians(np.degrees(np.arctan2(x,-(y-1.25)/.6))*.55); d.pose(0,.05,lL='kneelF',lR='kneelB',arms='cross',pel=(0,24,0),che=(0,34,0),hea=(0,34,0)); o=.32*((i*3)%n); d.breathe(.8)
        d.pose(t(4)+o,t(7)+o,arms='first',pel=(0,6,0),che=(0,4,0),hea=(0,4,0)); d.pose(t(7)+o,t(10)+o,arms='fifth',pel=(0,0,0),che=(0,-14,0),hea=(0,-12,0)); d.pose(t(11)+o*.5,t(14)+o*.5,arms='fifthopen',che=(0,-24,sg[i]*8),hea=(0,-18,sg[i]*6))
        rise(d,t(14)+.05*i,t(16)); d.pose(t(15),t(17),arms='second',che=(0,-6,0),hea=(0,-4,0)); d.face(0,t(16),t(17)); port(d,t(17),t(30),[('second','fifthopen') if (q+i)%2 else ('fifthopen','second') for q in range(5)]); [d.pose(t(17+3*q),t(19+3*q),che=(0,-6,sg[i]*10*(-1)**q),hea=(0,-6,sg[i]*8*(-1)**q)) for q in range(4)]
        x2,y2=(sg[i]*(1.75+.34*(i//2)),.55+.62*(i//2)); bourree(d,t(17),t(20),x2,y2,None,-sg[i]*25); d.pose(t(20),t(21),lL='fifF',lR='tenB'); goto(d,29,31,*LN[i])
    # ---- cadenza: the dewdrop
    D.hide[:D.f(t(16))]=1; D.v['pos'][:]=(0,4.0); bourree(D,t(16),t(20),0,.9,arms=['demi','first','fifth','second'],face=0,rate=11); chaines(D,t(20),t(22),-1.2,.7,4,-1); D.face(75,t(22)-.1,t(22)+.3); arabesque(D,t(22),t(24),1,'open',rise=.25,hold=.85); chaines(D,t(24),t(26),1.0,.7,4,1); D.face(0,t(26)-.1,t(26)+.2); pirouette(D,t(26),t(28)+.3,1,4,'fifth',finish='close'); D.pose(t(28,1),t(29),arms='second',che=(0,-22,0),hea=(0,-16,0)); neutral(D,t(29),t(30)); goto(D,29,31.7,0,3.4)
    # ---- A1: horns and clarinet, two lines
    for i,d in enumerate(F):
        s=sg[i]; r=i//4
        for q in range(4): wA(d,31+4*q,s if q%2==0 else -s,.28,'high' if q==3 else 'sweep')
        balance(d,t(47),t(48),s,.25); balance(d,t(48),t(49),-s,.25); d.pose(t(49),t(50),arms='fifth',lL='pointe',lR='pointeB'); d.spin(t(49),t(51),s,e='c'); d.pose(t(50),t(51),arms='second')
        for q in range(2):                                    # the lines change places
            b=51+8*q; x,y=LN[i]; y2=LN[(i+4)%8][1] if q==0 else y; waltzturn(d,t(b),t(b+4),x,y2,4,s*1.0); d.face(0,t(b+4)-.1,t(b+4)+.15); wA(d,b+4,s,.25,'high')
        # strings: the big wheel
        a0=(i+.5)/n; goto(d,65,67,2.55*np.sin(2*np.pi*a0),1.2-2.55*.58*np.cos(2*np.pi*a0)); wring(d,67,75,2.55,.5); wring(d,75,83,2.55 if i%2 else 1.35,(.5 if i%2 else -.5) if 1 else 0); d.face(0,t(83)-.2,t(83)+.2)
        x,y=(s*(2.4-.0*(i//2)),.2+.62*(i//2)); goto(d,82.5,84,x,y,'demi',-s*0); 
        for q in range(3): b=84+4*q; o=.12*(i//2); jete(d,t(b)+o,t(b,2.8)+o,-s*(1.5 if q%2==0 else -1.5),0,1,.34,run_=False); d.face(0,t(b+1)+o,t(b+1,1.5)+o); balance(d,t(b+1)+o,t(b+2)+o,s*(1 if q%2 else -1),.25,'high'); waltzturn(d,t(b+2)+o,t(b+4)+o*0,-s*(2.4 if q%2==0 else -2.4)*(.9),y,2,s)
        goto(d,96,99,s*(1.75+.36*(i//2)),.55+.60*(i//2),'demi',-s*28)
    D.face(0,t(31),t(32)); port(D,t(33),t(47),['fifth','second','demi','fifthopen','second']); goto(D,49,51.3,0,1.1); [balance(D,t(51+q),t(52+q),(1,-1)[q%2],.35,'high') for q in range(4)]; pirouette(D,t(55),t(57),1,3,'fifth',finish='close'); develope(D,t(57),t(59),1,'devS',arms=('second','fifth'),hold=.8); [balance(D,t(59+q),t(60+q),(1,-1)[q%2],.35,'high') for q in range(4)]; attitude(D,t(63),t(66),1,rise=.3,hold=.85); D.spin(t(64),t(65,2),1,False,'c')
    for q in range(4): b=67+4*q; D.face((90,-90)[q%2],t(b)-.2,t(b)+.1); jete(D,t(b),t(b,2.9),(1.35,-1.35)[q%2],0,1,.42); D.face(0,t(b+1),t(b+1,1)); pirouette(D,t(b+1),t(b+3),(1,-1)[q%2],3,'fifth' if q%2 else 'first',finish='close'); balance(D,t(b+3),t(b+4),(1,-1)[q%2],.3,'high')
    fouettes(D,t(83),t(84)-t(83),8,1); pirouette(D,t(91),t(93),1,4,'fifth',finish='tendu'); goto(D,94,97,0,1.0)
    # ---- A2: she dances between two hedges of flowers
    for i,d in enumerate(F):
        s=sg[i]; o=.14*(i//2)
        for q in range(4): b=99+4*q; d.pose(t(b)+o,t(b+2)+o,aL='fifthopen' if s>0 else 'second',aR='second' if s>0 else 'fifthopen',che=(0,-8,-s*14),hea=(0,-6,-s*10)); d.pose(t(b)+o,t(b+1)+o,**{'lR' if s>0 else 'lL':'tenS'}); d.pose(t(b+2)+o,t(b+4)+o,arms='first',che=(0,8,s*6),hea=(0,10,s*6)); d.pose(t(b+2)+o,t(b+3)+o,legs='fifF')
        d.face(0,t(114),t(115)); goto(d,113,115,(-1)**i*((i+2)//2)*.72,.55+((i+2)//2)*.46)
        for q in range(4): wA(d,115+4*q,s if q%2 else -s,.30,'high')
        d.pose(t(131),t(131,1),che=(0,0,0)); wring(d,131,139,max(1.2,np.hypot(d.v['pos'][-1,0],(d.v['pos'][-1,1]-1.2)/.58)),1.0); d.face(0,t(139)-.1,t(139)+.2); g=0 if i<4 else 1; k=i%4; goto(d,139,143,(-1 if g==0 else 1)*(1.0+.0*k)+(k-1.5)*.62,.5+(k%2)*.75+.15*g,'demi'); d.pose(t(143),t(145),arms='low')
    port(D,t(97),t(99),['first']); develope(D,t(99),t(101),1,'devF',arms=('fifth','second')); D.face(75,t(101)-.2,t(101)+.2); arabesque(D,t(101),t(103)-.05,1,'open',penche=True,rise=.2,hold=.9); D.face(-75,t(103)-.1,t(103)+.4); develope(D,t(103),t(105),-1,'devF',arms=('fifth','second')); arabesque(D,t(105),t(107)-.05,-1,'open',penche=True,rise=.2,hold=.9); D.face(0,t(107)-.1,t(107)+.3); pirouette(D,t(107),t(109),1,3,'first',finish='close'); pirouette(D,t(109),t(111),-1,3,'fifth',finish='close'); chaines(D,t(111),t(114),0,.45,7,1); D.face(0,t(114),t(115))
    for q in range(4): b=115+4*q; saute(D,t(b),t(b+1)-.03,.3,'pointe','fifth'); attitude(D,t(b+1),t(b+2)-.03,(1,-1)[q%2],rise=.4); pirouette(D,t(b+2),t(b+4),(1,-1)[q%2],3,'fifth',finish='close')
    for q in range(4): b=131+2*q; D.face((90,-90)[q%2],t(b)-.15,t(b)+.1); jete(D,t(b),t(b,2.9),(1.5,-1.5)[q%2],0,1,.42); D.face(0,t(b+1),t(b+1,1)); balance(D,t(b+1),t(b+2),(1,-1)[q%2],.2,'high')
    goto(D,139,143,0,3.3)
    # ---- trio: two bouquets answer each other
    for i,d in enumerate(F):
        g=0 if i<4 else 1; s=1 if g==0 else -1; k=i%4
        for q in range(4):
            b=145+4*q; mine=q%2==g; o=.09*k
            if mine: pasdechat(d,t(b)+o,t(b+1)+o,.32*s,s,.20); pasdechat(d,t(b+1)+o,t(b+2)+o,-.32*s,-s,.20); arabesque(d,t(b+2)+o*.5,t(b+4)-.05,s,'offer',low=True,rise=.3,hold=.8)
            else: d.pose(t(b),t(b+1),**{'lL' if s>0 else 'lR':'tenS'}); d.pose(t(b),t(b+1,1),aL='second' if s>0 else 'offer',aR='offer' if s>0 else 'second',che=(0,0,-s*12),hea=(-s*22,0,-s*8)); d.pose(t(b+2,1),t(b+4)-.1,legs='fifF',arms='demi',che=(0,0,0),hea=(0,0,0))
        cx=-1.45*s if 0 else (-1.5 if g==0 else 1.5)
        x,y=(cx+.95*np.sin(2*np.pi*(k+.5)/4),1.2-.62*np.cos(2*np.pi*(k+.5)/4)); goto(d,160,162,x,y); wring(d,162,170,.95,1.0*s,cx,1.2,.62); d.face(0,t(170)-.1,t(170)+.2); balance(d,t(170),t(171),s,.2); balance(d,t(171),t(172),-s,.2); a0=((i*3)%n)/n; X=2.5*np.sin(np.pi*(i/7-.5)*1.05); Y=2.35-1.25*(abs(i/7-.5)*2)**2+.0; goto(d,172,175,X,Y,'demi',-X*14); kneel(d,t(175)+.05*i,t(177)+.05*i,1 if X<0 else -1)
        # con anima: they kneel and sway like a garden at dusk
        for q in range(7): b=177+4*q; o=.10*i; w=(1,-1)[q%2]; d.pose(t(b)+o,t(b+4)+o,'c',aL=('fifthopen','second')[q%2],aR=('second','fifthopen')[q%2],che=(0,-4,w*16),hea=(0,-4,w*12),pel=(0,4,w*4))
        rise(d,t(205)+.05*i,t(207)); d.pose(t(205),t(208),che=(0,0,0),hea=(0,0,0),pel=(0,0,0),arms='demi'); d.face(0,t(206),t(207))
    # dewdrop's adagio over the cellos
    goto(D,172,176,0,.9); 
    D.sm=.06; develope(D,t(176),t(180)-.1,1,'devS',arms=('second','fifth'),hold=.82); D.face(80,t(180)-.2,t(180)+.6); arabesque(D,t(180),t(184)-.05,1,'open',penche=True,rise=.18,hold=.9); D.face(0,t(184)-.2,t(184)+.5); cambre(D,t(184),t(187),44,'fifth'); attitude(D,t(187),t(192),1,rise=.18,hold=.93); D.spin(t(188,1),t(191),1,False,'c'); develope(D,t(192),t(196)-.1,-1,'high',arms=('second','fifth'),hold=.82); D.face(-80,t(196)-.2,t(196)+.6); arabesque(D,t(196),t(200)-.05,-1,'open',penche=True,rise=.18,hold=.9); D.face(0,t(200)-.2,t(200)+.5); pirouette(D,t(200),t(203),1,4,'fifth',finish='close'); chaines(D,t(203),t(206),0,1.0,6,-1); D.face(0,t(206),t(206,2)); D.pose(t(206),t(208),arms='second')
    # ---- trio again, then the run back
    for i,d in enumerate(F):
        s=sg[i]; X=2.5*np.sin(np.pi*(i/7-.5)*1.05)
        for q in range(3): b=208+4*q; o=.07*i; pasdechat(d,t(b)+o,t(b+1)+o,.35,1,.2); pasdechat(d,t(b+1)+o,t(b+2)+o,-.35,-1,.2); x,y=d.v['pos'][-1]; waltzturn(d,t(b+2)+o*.3,t(b+4),x,y,2,s)
        wring(d,220,228,max(1.6,np.hypot(d.v['pos'][-1,0],(d.v['pos'][-1,1]-1.2)/.58)),1.0 if 1 else 0); d.face(0,t(228)-.1,t(228)+.2); goto(d,228,230.0,*LN[(i+4)%8])
    for q in range(3): b=208+4*q; pirouette(D,t(b),t(b+2),(1,-1)[q%2],3,'first',finish='close'); attitude(D,t(b+2),t(b+4)-.05,(1,-1)[q%2],rise=.3)
    chaines(D,t(220),t(224),0,1.9,8,1); D.pose(t(224),t(226),arms='fifth'); cambre(D,t(226),t(230),30,'fifthopen')
    # ---- A3: everything returns
    for i,d in enumerate(F):
        s=sg[i]
        for q in range(5): wA(d,230+4*q,s if q%2==0 else -s,.30,'high')
        a0=(i+.5)/n; goto(d,249,251.0,2.6*np.sin(2*np.pi*a0),1.2-2.6*.58*np.cos(2*np.pi*a0)); wring(d,251,258,2.6,-.75,spin=-3.0*1); d.face(0,t(258)-.1,t(258)+.2); 
        # windmill
        arm=i%4; rr=1.15 if i<4 else 2.35; goto(d,258,261,rr*np.sin(2*np.pi*(arm/4+.125)),1.2-rr*.58*np.cos(2*np.pi*(arm/4+.125))); wring(d,261,277,rr,2.0); d.face(0,t(277)-.1,t(277)+.2)
        goto(d,277,280,s*(2.5-.05*i),.35+.60*(i//2),'demi'); 
        for q in range(4): b=280+4*q; o=.11*(i//2); jete(d,t(b)+o,t(b,2.8)+o,-s*(1.4 if q%2==0 else -1.4),0,1,.34); d.face(0,t(b+1)+o,t(b+1,1.5)+o); balance(d,t(b+1)+o,t(b+2)+o,s,.2,'high'); waltzturn(d,t(b+2)+o,t(b+4),-s*(2.4 if q%2==0 else -2.4)*.92,.35+.60*(i//2),2,s)
    goto(D,230,233,0,3.0); port(D,t(233),t(246),['second','fifth','fifthopen','second']); goto(D,247,250.0,0,1.15); pirouette(D,t(250),t(252),1,4,'fifth',finish='close'); [saute(D,t(252+q),t(253+q)-.02,.32,'pointe',('second','fifthopen') if q%2 else ('fifthopen','second')) for q in range(4)]; pirouette(D,t(256),t(258),-1,4,'fifth',finish='close'); develope(D,t(258),t(260),1,'devS',arms=('second','fifth'))
    attitude(D,t(261),t(265),1,rise=.2,hold=.92); D.spin(t(262),t(264,2),2,False,'c'); fouettes(D,t(265),t(266)-t(265),8,1); pirouette(D,t(273),t(275),1,4,'fifth',finish='tendu'); 
    for q in range(5): b=276+4*q; D.face((90,-90)[q%2],t(b)-.2,t(b)+.1); jete(D,t(b),t(b,2.9),(1.5,-1.5)[q%2],0,1,.46); D.face(0,t(b+1),t(b+1,1)); pirouette(D,t(b+1),t(b+4)-.1,(1,-1)[q%2],4,'fifth',finish='close')
    # ---- coda
    for i,d in enumerate(F):
        s=sg[i]; goto(d,295.5,297.5,(i-3.5)*.78,.95+.10*(i%2)); 
        for q in range(5):                                    # a wave of leaps runs down the line
            b=298+4*q; k=i if q%2==0 else 7-i; o=.105*k; saute(d,t(b)+o,t(b+1)+o,.30,'pointe','fifth'); arabesque(d,t(b+1)+o,t(b+3)+o*.4,1 if q%2==0 else -1,'second',low=True,rise=.35,hold=.8); d.pose(t(b+3),t(b+3,2),arms='demi')
        a0=(i+.5)/n; goto(d,318,321.0,2.7*np.sin(2*np.pi*a0),1.2-2.7*.58*np.cos(2*np.pi*a0),'arabB'); wring(d,321,329,2.7,1.0); wring(d,329,337,2.7,1.0 if i%2 else 1.0,spin=4.0); d.face(0,t(337)-.05,t(337)+.2)
        for q in range(4): b=337+2*q; o=.0; saute(d,t(b),t(b+1)-.02,.28,'pointe',('second','fifthopen') if (q+i)%2 else ('fifthopen','second')); pirouette(d,t(b+1)-.05,t(b+2)-.02,s,1,'first',finish='close',prep=.2)
        goto(d,345,347.0,*LN[i]); [wA(d,347+4*q,s if q%2 else -s,.32,'high') for q in range(3)]; chaines(d,t(359),t(363),1.55*np.sin(2*np.pi*a0),1.25-.9*np.cos(2*np.pi*a0),6,s); [saute(d,t(363+q)+.0,t(364+q)-.02,.30,'pointe','fifth' if q%2 else 'vee') for q in range(4)]; pirouette(d,t(367),t(369)-.05,s,3,'fifth',finish='close'); 
        x,y=1.35*np.sin(np.pi*(i/7-.5)*1.35),.75+.55*(1-abs(i/7-.5)*2)*1.3; d.go(x,y,t(368),t(369,2)); d.face(np.degrees(np.arctan2(x,.8))*.7,t(368,1),t(369,2)); kneel(d,t(369)-.05,t(369,2),1 if x<0 else -1); d.pose(t(369)+.04*i,t(370,1)+.04*i,arms='fifthopen',che=(0,-22,0),hea=(0,-16,0)); d.pose(t(371,1)+.05*i,T,arms='second',che=(0,-8,0),hea=(0,-6,0))
    goto(D,295.5,297.5,0,2.2); port(D,t(298),t(316),['fifth','second','fifthopen','second']); goto(D,316,319.5,0,1.15); fouettes(D,t(321),t(322)-t(321),16,1); pirouette(D,t(337),t(339),1,5,'fifth',finish='close'); 
    for q in range(4): b=339+2*q; D.face((90,-90)[q%2],t(b)-.1,t(b)+.1); jete(D,t(b),t(b,2.9),(1.6,-1.6)[q%2],0,1,.5); D.face(0,t(b+1),t(b+1,1)); D.pose(t(b+1),t(b+1,1.5),arms='fifth'); saute(D,t(b+1),t(b+2)-.05,.3,'pointe','fifth')
    turns_a_la_seconde(D,t(347),t(355),1,8); D.pose(t(355)-.05,t(355)+.15,'o',lR='passe',arms='fifth'); D.spin(t(355),t(359),8,e='l'); D.pose(t(359)-.05,t(359)+.2,lR='fifB',lL='demi',arms='second'); chaines(D,t(360),t(366),0,1.15,14,1); D.face(0,t(366)-.1,t(366)+.1); pirouette(D,t(366),t(369)-.05,1,6,'fifth',finish='close'); D.face(25,t(369)-.1,t(369,1)); D.pose(t(369)-.1,t(369,1.6),'o',lL='pointe',lR='attB',aL='fifth',aR='second',pel=(0,10,0),che=(0,-20,0),hea=(0,-10,0)); D.pose(t(371,1),T,arms='fifth')
    cuts=((1,'garden_a|1.45|0|.10'),(9,'garden_b'),(14,'garden_a|1.2|0|.07'),(22,'garden_b'),(28,'garden_a'),(39,'garden_c'),(47,'garden_a|1.22|0|.08'),(55,'garden_b'),(63,'garden_a'),(75,'garden_a|1.22|0|.08'),(84,'garden_c'),(91,'garden_b'),(97,'garden_a'),(105,'garden_b'),(113,'garden_a|1.22|0|.08'),(123,'garden_d'),(129,'garden_a'),(139,'garden_c'),(145,'garden_a|1.3|0|.09'),(153,'garden_b'),(161,'garden_a|1.18|0|.07'),(174,'garden_b'),(184,'garden_d'),(192,'garden_a|1.35|0|.09'),(200,'garden_b'),(207,'garden_a|1.2|0|.08'),(219,'garden_a'),(230,'garden_a|1.22|0|.08'),(242,'garden_c'),(250,'garden_a'),(260,'garden_a|1.18|0|.07'),(268,'garden_b'),(276,'garden_a|1.15|0|.06'),(288,'garden_c'),(296,'garden_a|1.18|0|.07'),(310,'garden_b'),(319,'garden_a'),(329,'garden_a|1.2|0|.08'),(337,'garden_b'),(345,'garden_a'),(353,'garden_a|1.25|0|.09'),(361,'garden_a'),(368,'garden_a|1.4|0|.10'))
    for b,c in cuts: M.cut(t(b) if b>1 else 0,c)
    R=np.random.default_rng(12); m=44; q=R.random((m,7)); col=np.array([(1.,.45,.62),(1.,.72,.80),(1.,.92,.86),(1.,.78,.40)])[(q[:,5]*4).astype(int)]
    def petals(tm,cam):
        o=np.zeros((m,8)); z=(q[:,2]*5.4-tm*(.42+.25*q[:,3]))%5.4; o[:,0]=(q[:,0]-.5)*9+.35*np.sin(tm*1.1+q[:,4]*6.3)+.12*np.sin(tm*2.7+q[:,6]*6); o[:,1]=-3+q[:,1]*8; o[:,2]=z; o[:,3]=.030*(.7+.6*np.abs(np.sin(tm*3+q[:,6]*6))); o[:,4:7]=col; o[:,7]=.5; return o
    M.fxs.append(petals); caption(M,t(2),t(8),['waltz of the flowers'],130,13); M.grade=light_plot((0,1,1,1),(52,1,1,1),(66,1,.88,.98),(98,1,.88,.98),(112,.86,.72,1),(142,.86,.72,1),(156,.68,.63,1),(174,.66,.62,1),(186,.52,.56,1),(208,.52,.56,1),(222,.66,.62,1),(236,.86,.72,1),(250,.90,.76,1),(264,1,.88,.98),(290,1,.92,.97),(302,1.12,1.02,.92),(369,1.12,1.02,.92))   # golden hour, dusk, moonlight, and morning for the coda
    return M
def bows_():
    M=Movement('11_bows',11); t=M.t; T=M.total; P=[]
    def who(c,sc,x,y,side,b,**k): d=M.add(c,scale=sc,x=side*5.6,y=y,h=0,lod=1); d.pose(0,.05,arms='rest' if c.k.get('male') else 'demi'); d.tgt=(x,y); d.b=b; d.side=side; d.breathe(.8); d.male_=bool(c.k.get('male')); P.append(d); return d
    who(K.romantic(0),.97,-3.15,2.05,-1,1); who(K.romantic(1),.97,3.15,2.05,1,1); who(K.flower(0),.97,-2.40,2.05,-1,1); who(K.flower(2),.97,2.40,2.05,1,1)
    who(K.marzipan(0),.97,-1.62,2.05,-1,5); who(K.marzipan(2),.97,1.62,2.05,1,5); who(K.candy(0),1.02,-.86,2.05,-1,5); who(K.candy(1),1.02,.86,2.05,1,5)
    who(K.tea(0),.95,-2.75,1.40,-1,9); who(K.tea(1),.95,2.75,1.40,1,9); who(K.coffee(0),.98,-1.90,1.40,-1,9); who(K.C['uncle'](),1.05,1.95,1.40,1,9)
    dw=who(K.C['dew'](),1.,-1.12,1.32,-1,13); sp=who(K.C['sugar'](),1.,1.12,1.32,1,13); cl=who(K.C['clara'](),.96,-.38,1.25,-1,17); pr=who(K.C['prince'](),1.06,.40,1.27,1,17)
    for d in P:
        b=d.b; s=d.side; run(d,t(b)-.25,t(b+2),d.tgt[0],d.tgt[1],8,('demi' if not d.male_ else 'rest'),lift=.10); d.face(0,t(b+2)-.2,t(b+2)+.15); (bow if d.male_ else curtsy)(d,t(b+2),t(b+4)-.1,1 if s>0 else -1)
    for d in P:
        x,y=d.tgt; d.pose(t(21,1),t(22,2),aL='sidelow',aR='sidelow'); walk(d,t(22),t(24),x,y-.12,4,False,None); d.pose(t(24,1),t(25),arms='vee',che=(0,-8,0),hea=(0,-8,0)); d.pose(t(25),t(26,1),pel=(0,36,0),che=(0,24,0),hea=(0,12,0),arms='back'); d.pose(t(27),t(28,1),pel=(0,0,0),che=(0,-6,0),hea=(0,-6,0),arms='vee'); d.pose(t(29),t(30,1),pel=(0,36,0),che=(0,24,0),hea=(0,12,0),arms='back'); d.pose(t(31),t(32,1),pel=(0,0,0),che=(0,0,0),hea=(0,0,0),arms='vee')
        for q in range(6): d.pose(t(33)+.32*q,t(33)+.32*(q+1),'c',aR=('vee','up')[q%2])
    M.cut(0,'apron|1.12|0|.0'); M.cut(t(13),'apron|1.35|0|.05'); M.cut(t(21),'apron|1.12|0|.0')
    R=np.random.default_rng(2); m=70; q=R.random((m,7)); col=np.array([(1.,.2,.3),(1.,.8,.85),(1.,.95,.9),(1.,.8,.3)])[(q[:,5]*4).astype(int)]
    def petals(tm,cam):
        d=tm-t(17); 
        if d<0: return None
        o=np.zeros((m,8)); z=5.6+q[:,2]*3.0-d*(.75+.3*q[:,3]); z=np.where(z<.02,np.where(d<16,(z%5.6),.02),z); o[:,0]=(q[:,0]-.5)*8+.3*np.sin(tm*1.3+q[:,4]*6.3); o[:,1]=.8+q[:,1]*1.6; o[:,2]=z; o[:,3]=.030; o[:,4:7]=col; o[:,7]=.5; return o
    M.fxs.append(petals)
    def fin(im,tm,cam): a=np.clip((tm-t(32,1))/.7,0,1); return text(im,'the end',80,38,22,(1,.93,.72),round(a*6)/6) if a>0 else im
    M.posts.append(fin); return M
