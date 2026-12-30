from show import *
def movement():
    M=Movement('10_sugarplum',7); d=M.add(K.C['sugar'](),name='plum',y=.6); t=M.t; hide=lambda a:None
    d.breathe(.7)
    # bars 1-4: pizzicato, she waits in the light and lets the arms wake
    d.pose(0,.1,arms='low',lL='fifF',lR='fifB'); d.face(-18,0,.1); port(d,t(2),t(5),['first','fifth','second']); d.pose(t(3),t(4),lR='tenB',hea=(16,-4,-6))
    def phrase(b,mir=1,big=False):
        """the eight-bar celesta theme"""
        s=mir; f=lambda *a:t(*a)
        # 1-2: tiny steps on the toes to the side, picking at the notes
        d.face(-20*s,f(b)-.25,f(b)+.1); bourree(d,f(b),f(b+1),d.v['pos'][-1,0]+.75*s,.6); d.pose(f(b),f(b,2),aL='offer' if s>0 else 'demi',aR='demi' if s>0 else 'offer')
        for k in range(4): w=('lR','lL')[k%2]; a=f(b+1,k); d.pose(a-.10,a+.16,'o',**{w:'passe'}); d.pose(a+.24,a+.46,**{w:'pointe'}); d.pose(a-.1,a+.2,hea=((10,-10)[k%2]*s,-3,0)); d.pose(a-.1,a+.25,**{('aL','aR')[k%2]:'wrist',('aR','aL')[k%2]:'second'})
        # 3-4: pique arabesque, held on the low clarinet run
        d.face(78*s,f(b+1,3.2),f(b+2,.8)); arabesque(d,f(b+2),f(b+4)-.05,s,'open',hold=.84)
        # 5-6
        d.face(-15*s,f(b+3,3.2),f(b+4,.6)); bourree(d,f(b+4),f(b+5),d.v['pos'][-1,0]-.95*s,.5); d.pose(f(b+4),f(b+4,2),arms='first')
        for k in range(4): a=f(b+5,k); w=('lL','lR')[k%2]; d.pose(a-.10,a+.16,'o',**{w:'coupe'}); d.pose(a+.24,a+.46,**{w:'pointe'}); d.pose(a-.1,a+.25,**{('aR','aL')[k%2]:'chin',('aL','aR')[k%2]:'second'})
        if big: pirouette(d,f(b+6)-.3,f(b+8)-.1,s,3,'fifth',finish='tendu')
        else: develope(d,f(b+6)-.1,f(b+8)-.05,s,'devS',arms=('second','fifth'),hold=.86)
        d.go(d.v['pos'][-1,0]*.4,.55,f(b+7,2),f(b+8))
    phrase(5,1); phrase(13,-1,True)
    # 21-24: middle; travelling turns, then the cadenza of the celesta
    b=21; d.face(0,t(b)-.2,t(b)+.2); attitude(d,t(b),t(b+1)-.02,1); attitude(d,t(b+1),t(b+2)-.02,-1); bourree(d,t(b+2),t(b+4),0,1.4,arms=['second','fifthopen','fifth'],face=0,rate=10)
    cambre(d,t(24),t(25)-.1,38,'fifth')
    # 25-32: bigger turns
    d.pose(t(25)-.1,t(25)+.2,arms='second'); chaines(d,t(25),t(27),-1.25,.5,4,-1); d.face(-75,t(27)-.1,t(27)+.35); arabesque(d,t(27),t(28),-1,'fifth',hold=.8); chaines(d,t(28)+.05,t(30),1.25,.5,4,1); d.face(75,t(30)-.1,t(30)+.35); arabesque(d,t(30),t(31),1,'fifth',hold=.8); d.face(0,t(31)-.05,t(31)+.3); bourree(d,t(31),t(33),0,.7,arms=['first','second'],face=0)
    phrase(33,-1)
    # 41-49: fouettes in the coda, 50-53 the last run
    d.face(0,t(41)-.3,t(41)); bt=(t(42)-t(41))/2; fouettes(d,t(41),bt,14,1); pirouette(d,t(48)-.2,t(50)-.15,1,3,'fifth',finish='tendu'); d.go(0,.7,t(48),t(49))
    d.face(-10,t(50)-.2,t(50)+.2); bourree(d,t(50),t(52),-.55,.7,arms=['first','fifthopen'],rate=11); d.face(80,t(52)-.2,t(52)+.3); arabesque(d,t(52),M.total-.2,1,'open',rise=.22,hold=2.,close_=False)
    for a,c in ((0,'plum_a'),(t(5),'plum_b'),(t(9),'plum_a'),(t(13),'plum_c'),(t(17),'plum_b'),(t(21),'plum_a'),(t(25),'plum_a'),(t(33),'plum_b'),(t(41),'plum_a'),(t(45),'plum_b'),(t(50),'plum_a')): M.cut(a,c)
    M.fxs.append(snowfall(34,((-3.4,3.4),(-.5,5.5),(0,4.6)),3,.016,.12,None,(2.2,1.7,2.4)))
    return M
