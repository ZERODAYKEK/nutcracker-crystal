from lib import *
def theatre():
    s=Set(world='#050308',samples=130); gold=s.mat('gold','#d9a441',.32,metal=1); gold2=s.mat('gold2','#b8842c',.45,metal=1); cream=s.mat('cream','#e8d8b8',.55); wine=s.mat('wine','#5a1018',.8); red=s.mat('red','#8e0a16',.75,sheen=1); wood=s.mat('wood','#6a3a1c',.28,tex='wave',col2='#8a5228',scale=1.2,mapping=(3,.3,1),coat=.3)
    s.box((30,7,.5),(0,4.5,-.25),wood); s.box((30,.12,.9),(0,.98,-.35),gold2); s.box((30,8,.2),(0,-3,-2.0),s.mat('pit','#0a0608',.9))
    W,HT=4.7,5.5
    s.drape(-W-.4,W+.4,.02,HT+.8,2.6,red,folds=30,depth=.13,n=520); 
    fr=s.mat('fringe','#e0b050',.4,metal=.8); s.drape(-W-.4,W+.4,.02,.22,2.45,fr,folds=30,depth=.13,n=520)
    for x0,x1 in ((-W,-1.55),(-1.75,1.75),(1.55,W)): s.swag(x0,x1,HT+.55,.62,2.15,red,.16,6); s.swag(x0,x1,HT-.02,.62,2.05,fr,.05,2)
    for sg in (-1,1):
        x=sg*(W+.55); s.lathe([(.46,0),(.46,.35),(.38,.45),(.34,.6),(.31,HT-.35),(.38,HT-.2),(.46,HT),(.46,HT+.15)],cream,(x,1.75,0),seg=48,flute=.10,nf=16); s.lathe([(.48,.33),(.44,.46)],gold,(x,1.75,0)); s.lathe([(.40,HT-.24),(.50,HT-.05),(.50,HT+.02)],gold,(x,1.75,0)); s.box((3.6,.6,9),(sg*(W+2.9),2.2,3.6),wine)
        for k,z in enumerate((1.25,3.75)):                                    # boxes
            s.box((2.5,1.2,.75),(sg*(W+2.55),1.2,z),cream,bevel=.05); s.box((2.55,1.25,.10),(sg*(W+2.55),1.2,z+.40),gold); s.box((2.55,1.25,.07),(sg*(W+2.55),1.2,z-.34),gold); s.sphere(.17,(sg*(W+2.55),.55,z),gold,(1,.4,1)); s.box((2.0,.3,1.35),(sg*(W+2.55),1.75,z+1.15),s.mat('boxdark','#2a0a10',.9)); s.sphere(.10,(sg*(W+1.55),.7,z+1.35),s.mat('lamp','#ffd890',1,emit=14)); s.point((sg*(W+1.55),.45,z+1.35),22,'#ffc070',.1)
            for q in range(3): s.sphere(.15,(sg*(W+1.9+q*.6),1.5,z+.62),s.mat('aud','#1a0c10',.9)); s.sphere(.24,(sg*(W+1.9+q*.6),1.55,z+.32),s.mat('aud','#1a0c10',.9))
    s.box((2*W+2.6,.55,.62),(0,1.75,HT+.45),cream); s.box((2*W+2.7,.6,.10),(0,1.72,HT+.80),gold); s.box((2*W+2.7,.6,.08),(0,1.72,HT+.16),gold); s.box((2*W+8,.6,3),(0,2.1,HT+2.3),wine)
    for i in range(-12,13): s.sphere(.10,(i*.42,1.42,HT+.47),gold,(1,.5,1),seg=10)
    s.lathe([(0,-.05),(.75,-.03),(.92,.05),(.75,.12),(.6,.05),(0,.08)],gold,(0,1.42,HT+.72),(math.pi/2,0,0),(1.25,.86,1)); 
    for k in range(9): a=math.pi*(k+.5)/9; s.sphere(.13,(.95*math.cos(a)*1.25,1.36,HT+.72+.95*math.sin(a)*.86),gold,(1,.5,1),seg=10)
    for i in range(-9,10): s.sphere(.075,(i*.50,1.06,.06),s.mat('foot','#ffdf9a',1,emit=16),seg=8); s.sphere(.11,(i*.50,.98,.06),gold2,(1,.5,1),seg=8)
    dark=s.mat('head','#0c070a',.9)
    for r in range(3):
        for i in range(-9,10):
            x=i*.62+(r%2)*.3; y=-.2-r*1.0; z=-1.05+.02*math.sin(i*3.1+r)-.02*r
            if abs(x)<.55 and r<3: continue
            s.sphere(.135,(x,y,z+.36),dark,(.9,1,1.15),seg=10); s.sphere(.25,(x,y,z),dark,(1.05,.7,1),seg=10)
            if r<2 and i%2: s.box((.012,.012,.62),(x+.26,y-.05,z+.35),dark,(0,.55*(-1 if i<0 else 1),0))
    s.area((0,-6,.6),(0,3,2.6),9,300,'#ffb060'); s.area((0,-2.2,-.5),(0,2.6,2.3),8,190,'#ff9a48'); s.spot((-6,-12,7.5),(-1.6,2.6,2.4),26,2600,'#ffe2b0',.7); s.spot((6,-12,7.5),(1.6,2.6,2.4),26,2600,'#ffe2b0',.7); s.area((0,-8,11),(0,1.5,6),6,420,'#ffd8a0'); return s
def street():
    s=Set(samples=130); s.sky([(-1,'#0c1230'),(0,'#3c4a86'),(.12,'#28356e'),(.5,'#0c1338')]); sn=s.mat('snow','#cfdcff',.85,tex='noise',col2='#f4f8ff',scale=1.4,bump=.3); s.plane(60,40,(0,8,0),sn); s.box((40,1.7,.03),(0,.4,.0),s.mat('path','#8e9ac8',.6,tex='noise',col2='#b4c0e4',scale=3.))
    def win(x,y,z,w,h,lit=1):
        fr=s.mat('frame','#f0e8dc',.6); g=s.mat('warm','#ffb04a',1,emit=3.6) if lit else s.mat('cold','#16204a',.1); s.box((w,.04,h),(x,y,z),g); 
        for dx in (-w/2,0,w/2): s.box((.055,.10,h+.06),(x+dx,y-.03,z),fr)
        for dz in (-h/2,0,h/2): s.box((w+.06,.10,.055),(x,y-.03,z+dz),fr)
        s.box((w+.24,.24,.07),(x,y-.08,z-h/2-.08),fr); s.box((w+.24,.24,.06),(x,y-.08,z-h/2-.02),sn,bevel=.02)
        if lit: s.point((x,y-.35,z-.1),16,'#ffa040',.2)
    def house(x,y,w,h,col,roof,gab=1.9,lit=(1,1,1,1,1,1),door=False,timber=None):
        wall=s.mat('w'+col,col,.85,tex='noise',col2=col,scale=3.); s.box((w,3,h),(x,y+1.5,h/2),wall); rf=s.mat('r'+roof,roof,.8); v=[(-w/2-.25,-.25,0),(w/2+.25,-.25,0),(0,-.25,gab),(-w/2-.25,3.2,0),(w/2+.25,3.2,0),(0,3.2,gab)]; s.obj([(a*.94,b+.12,c*.94) for a,b,c in v],[(0,1,2),(3,5,4),(0,3,4,1)],wall,(x,y,h),smooth=False); s.obj([(a*1.03,b-.08,c+.02) for a,b,c in v]+[(a*1.05,b-.08,c+.20) for a,b,c in v],[(0,2,8,6),(2,1,7,8),(6,8,11,9),(8,7,10,11),(0,6,9,3),(1,4,10,7)],sn,(x,y,h),smooth=False)
        if timber:
            tm=s.mat('timber','#4a2c1e',.8)
            for z in (.05,h*.48,h-.05): s.box((w+.04,.08,.12),(x,y-.02,z),tm)
            for q in (-w/2+.06,-w*.17,w*.17,w/2-.06): s.box((.12,.08,h),(x+q,y-.02,h/2),tm)
            s.box((w*.98,.08,.12),(x,y+.08,h+.05),tm)
        k=0
        for z in (h*.26,h*.74):
            for q in (-w*.32,0,w*.32):
                if door and q==0 and z<h*.5: k+=1; continue
                win(x+q,y-.02,z,w*.17,h*.24,lit[k]); k+=1
        if gab>1.4: win(x,y+.06,h+gab*.36,w*.13,.62,1)
        if door:
            d=s.mat('door','#7a1c20',.5); s.box((.92,.10,1.95),(x,y-.02,1.02),d); s.box((1.16,.14,2.12),(x,y+.02,1.08),s.mat('frame','#f0e8dc',.6)); s.box((1.5,.75,.16),(x,y-.36,.08),s.mat('stone','#a8acc0',.8)); s.box((1.6,.85,.10),(x,y-.36,2.34),sn,bevel=.03); s.sphere(.045,(x+.32,y-.12,1.0),s.mat('gold','#d9a441',.3,metal=1)); 
            for i in range(14): a=2*math.pi*i/14; s.sphere(.075,(x+.22*math.cos(a),y-.12,1.52+.22*math.sin(a)),s.mat('wreath','#1c5a34',.8),seg=7)
            s.sphere(.07,(x,y-.17,1.30),s.mat('bow','#d02030',.6),(1.6,.6,1)); 
            for q in (-1,1): s.sphere(.10,(x+q*.78,y-.20,1.72),s.mat('lamp','#ffd080',1,emit=14),(.8,.8,1.2)); s.point((x+q*.78,y-.45,1.72),26,'#ffb050',.08)
    house(0,4.4,5.4,4.0,'#c89a7a','#3a3f66',2.3,door=True,timber=1); house(-6.0,5.0,4.6,3.7,'#7a86b4','#3a3f66',1.7,(1,0,1,0,1,0)); house(6.0,5.0,4.6,4.3,'#a4788c','#3a3f66',1.9,(1,0,1,1,1,0)); house(-11.4,6,5,4.4,'#6a6f9c','#3a3f66',2,(0,1,0,1,0,1)); house(11.4,6,5,3.6,'#66749c','#3a3f66',2.2,(0,1,0,0,1,1))
    ir=s.mat('iron','#14161e',.4,metal=.6)
    for x in (-3.5,3.6): s.lathe([(.16,0),(.13,.15),(.05,.3),(.045,2.55),(.09,2.62)],ir,(x,1.75,0)); s.sphere(.17,(x,1.75,2.83),s.mat('lamp2','#ffdc98',1,emit=11),(1,1,1.2)); s.lathe([(.22,0),(.02,.20)],ir,(x,1.75,3.0)); s.lathe([(.235,.03),(.02,.24)],sn,(x,1.75,3.02)); s.point((x,1.5,2.8),170,'#ffc070',.18)
    pm=s.mat('pine','#12382e',.8,tex='snow',col2='#eaf3ff',scale=.5)
    for i,(x,y,h) in enumerate([(-3.0,3.7,2.3),(3.0,3.7,2.3),(-8.8,3.6,3.6),(8.9,3.6,3.8)]): s.pine((x,y,0),h,h*.3,10,pm,seed=i+2)
    st=s.mat('star','#ffffff',1,emit=5); R=random.Random(3)
    for i in range(120): a=R.uniform(-.8,.8); e=R.uniform(.15,.7); s.sphere(R.uniform(.06,.16),(90*math.sin(a)*math.cos(e),90*math.cos(a)*math.cos(e),90*math.sin(e)),st,seg=6,key='star')
    s.area((-8,-8,12),(0,3,1),8,1500,'#8ea6ff'); return s
def toyshelf(s,x0,x1,y,z,R):
    c=['#c8323a','#2f7a4a','#e0a838','#3a5ab0','#d87aa0','#e8e0d0']; x=x0
    while x<x1:
        k=R.randrange(5); m=s.mat('toy%d'%R.randrange(6),c[R.randrange(6)],.45,coat=.3); m2=s.mat('toy%d'%R.randrange(6),c[R.randrange(6)],.45,coat=.3)
        if k==0: s.box((.16,.14,.16),(x,y,z+.08),m,(0,0,R.random()))
        if k==1: s.sphere(.09,(x,y,z+.09),m)
        if k==2: s.lathe([(.07,0),(.055,.16),(.03,.18)],m,(x,y,z)); s.sphere(.045,(x,y,z+.22),s.mat('face','#e8b890',.6)); s.lathe([(.045,0),(.045,.09),(0,.09)],m2,(x,y,z+.25))
        if k==3: s.lathe([(.10,0),(.10,.13),(0,.13)],m,(x,y,z)); s.lathe([(.105,.0),(.105,.02)],m2,(x,y,z)); s.lathe([(.105,.11),(.105,.13)],m2,(x,y,z))
        if k==4: s.lathe([(0,.0),(.09,.07),(.02,.15),(.012,.2)],m,(x,y,z))
        x+=.20+.10*R.random()
def workshop():
    s=Set(world='#06050c',samples=150); w=s.mat('plank','#4a2e1c',.7,tex='wave',col2='#6a4428',scale=.8,mapping=(6,1,.4),bump=.2); fl=s.mat('floor','#3a2416',.5,tex='wave',col2='#543622',scale=1.,mapping=(4,.4,1)); s.box((12,.2,6),(0,3.2,3),w); s.plane(12,12,(0,-1,0),fl); s.box((12,8,.2),(0,0,3.4),s.mat('beamd','#241610',.8)); 
    for x in (-3,-1,1,3): s.box((.22,8,.24),(x,0,3.2),s.mat('beam','#3a2418',.8))
    R=random.Random(8)
    for z,x0,x1 in ((1.45,-2.9,-1.0),(2.05,-2.9,-1.0),(2.62,-2.9,2.9),(1.45,1.45,2.9),(2.05,1.45,2.9)): s.box((x1-x0+.2,.34,.045),((x0+x1)/2,2.95,z),s.mat('shelf','#7a4e2c',.6)); toyshelf(s,x0+.1,x1,2.90,z+.02,R)
    # window
    s.box((1.5,.1,1.15),(.2,3.08,1.85),s.mat('night','#24387a',.3,emit=1.1)); fr=s.mat('fr','#8a5c34',.6)
    for x in (-.55,.2,.95): s.box((.07,.16,1.22),(x,3.02,1.85),fr)
    for z in (1.27,1.85,2.43): s.box((1.57,.16,.07),(.2,3.02,z),fr)
    s.box((1.5,.18,.10),(.2,3.0,1.33),s.mat('snow','#e8f0ff',.8),bevel=.04)
    # clocks
    face=s.mat('dial','#f4ead0',.5,emit=.25); br=s.mat('brass','#c89838',.3,metal=1); dk=s.mat('dk','#1a120c',.6)
    for x,z,r,a in ((-1.98,3.0,.0,0),(-3.3,2.2,.33,1.2),(3.35,2.35,.36,2.2),(3.2,1.45,.22,.4),(-3.25,1.35,.24,3.)):
        if r==0: continue
        s.lathe([(0,0),(r,0),(r*1.14,.03),(r*1.14,.08),(0,.08)],br,(x,3.02,z),(math.pi/2,0,0)); s.lathe([(0,0),(r*.93,0)],face,(x,2.925,z),(math.pi/2,0,0)); s.box((.022,.02,r*.75),(x+math.sin(a)*r*.33,2.91,z+math.cos(a)*r*.33),dk,(0,a,0)); s.box((.03,.02,r*.5),(x+math.sin(a*3)*r*.22,2.91,z+math.cos(a*3)*r*.22),dk,(0,a*3,0))
    s.box((3.4,.9,.09),(0,.2,.86),s.mat('bench','#8a5a32',.45,tex='wave',col2='#a87242',scale=1.3,mapping=(1,5,1))); 
    for x in (-1.5,1.5): s.box((.14,.7,.84),(x,.2,.42),s.mat('leg','#5a3820',.7))
    s.lathe([(.12,0),(.12,.03),(.03,.05),(.03,.32),(.05,.34)],br,(1.12,.25,.905)); s.lathe([(.06,0),(.20,-.16)],s.mat('shade','#2a7a5a',.35,emit=.25),(1.12,.25,1.40)); s.sphere(.055,(1.12,.25,1.29),s.mat('bulb','#ffe0a0',1,emit=30)); s.point((1.12,.15,1.24),62,'#ffb860',.06)
    toyshelf(s,-1.5,-.62,.42,.905,random.Random(4)); s.lathe([(.05,0),(.05,.14)],s.mat('toy0','#c8323a',.4),(.62,.35,.905)); 
    for i in range(4): s.box((.012,.012,.2),(.60+i*.02,.35,1.10),s.mat('brush','#d8b880',.6),(.1*i-.15,.1*i-.1,0))
    s.area((.2,2.6,2.0),(0,-1,.8),1.1,42,'#6a8cff'); s.area((-2.2,-3.5,2.9),(0,1,1.1),1.6,95,'#ffb878'); s.point((-2.6,1.6,2.4),22,'#ff9a50',.3); return s
def parlor(night=False,tree=True,only_tree=False,scale=1.0,treepos=(2.25,3.55)):
    s=Set(world='#04040a',samples=150); w=s.mat('wallp','#1f5140' if not night else '#1d4a4a',.75,tex='voro',col2='#2f6b50',scale=2.6); cr=s.mat('cream','#efe2c8',.5); fl=s.mat('floor','#7a4322',.16,tex='wave',col2='#a4632f',scale=.9,mapping=(5,.5,1),coat=.4); gold=s.mat('gold','#dca545',.3,metal=1); red=s.mat('red','#a01420',.8,sheen=.8)
    if not only_tree:
        s.box((16,.2,6.4),(0,5.3,3.2),w); s.plane(18,16,(0,0,0),fl); s.box((16,.26,1.05),(0,5.2,.52),cr); s.box((16,.32,.09),(0,5.17,1.07),cr); s.box((16,.32,.12),(0,5.17,.06),cr); s.box((16,.5,.30),(0,5.1,4.75),cr,bevel=.05); s.box((16,.55,.06),(0,5.06,4.58),gold); s.box((16,14,.2),(0,0,4.98),s.mat('ceil','#e4d6bc',.8))
        for i in range(-9,10): s.box((.62,.05,.66),(i*.82,5.05,.55),s.mat('panel','#e4d4b4',.6),bevel=.03)
        for sg in (-1,1): s.box((.2,16,6),(sg*7.2,0,3),w)
        # windows
        for x in (-.55,5.4,-5.6):
            s.box((1.25,.12,2.7),(x,5.16,2.45),s.mat('night','#23409a',.4,emit=1.5 if not night else 2.6)); 
            for dx in (-.62,0,.62): s.box((.07,.18,2.74),(x+dx,5.10,2.45),cr)
            for dz in (1.1,2.0,2.9,3.8): s.box((1.3,.18,.07),(x,5.10,dz),cr)
            for sg in (-1,1): s.drape(x+sg*.58,x+sg*1.08,.10,4.1,4.92,red,folds=4,depth=.07,n=60)
            s.swag(x-1.05,x+1.05,4.25,.42,4.90,red,.10,4); s.box((2.3,.14,.10),(x,4.90,4.26),gold)
        # fireplace
        x=-3.25; mb=s.mat('marble','#e8e0d8',.25,tex='noise',col2='#c8bcb4',scale=2.5); s.box((2.0,.6,1.35),(x,5.0,.68),mb); s.box((2.3,.75,.11),(x,4.95,1.40),mb,bevel=.02); s.box((1.12,.30,.86),(x,4.66,.45),s.mat('soot','#120a08',.95)); fire=s.mat('fire','#ff8a28',1,emit=9)
        for i in range(7): s.lathe([(.07,0),(.09,.10),(.03,.30+.12*math.sin(i*2.3)),(0,.42+.12*math.sin(i*2.3))],fire,(x-.33+i*.11,4.52,.08),seg=8)
        for i in range(3): s.tube([(x-.36+i*.1,4.50,.07),(x+.30+i*.05,4.54,.10)],.055,s.mat('log','#3a2014',.9))
        s.point((x,4.15,.45),150 if not night else 60,'#ff8030',.2); g=s.mat('garl','#1d5a34',.85); pts=[(x-1.12+2.24*i/22,4.55,1.34-.20*abs(math.sin(math.pi*i/11))) for i in range(23)]
        for i,p in enumerate(pts): s.sphere(.075,p,g,seg=7); 
        for i in range(0,23,3): s.sphere(.045,(pts[i][0],4.47,pts[i][2]),s.mat('orn%d'%(i%2),['#d02030','#e8b840'][i%2],.2,metal=.5),seg=8)
        for q in (-.6,.0,.6): s.lathe([(.07,.0),(.065,-.24),(.0,-.30)],s.mat('sock','#c82430',.8),(x+q,4.50,1.30),seg=8); s.lathe([(.08,.03),(.08,-.05)],s.mat('white','#f4f0ea',.8),(x+q,4.50,1.30),seg=8)
        s.box((.30,.18,.40),(x,4.9,1.66),s.mat('clockw','#5a3018',.4),bevel=.04); s.lathe([(0,0),(.12,0)],s.mat('dial','#f8f0d8',.5,emit=.6),(x,4.79,1.70),(math.pi/2,0,0)); s.lathe([(.0,.32),(.09,.26),(.17,.20)],gold,(x,4.9,1.60),seg=4)
        for q in (-.75,.75): s.lathe([(.06,0),(.02,.04),(.02,.24)],gold,(x+q,4.85,1.45),seg=10); s.sphere(.028,(x+q,4.85,1.76),s.mat('flame','#ffd070',1,emit=22),(1,1,1.8),seg=8)
        s.box((1.15,.06,1.3),(x,5.12,2.75),s.mat('pic','#24406a',.5,tex='noise',col2='#c88a4a',scale=1.6)); 
        for dx in (-.62,.62): s.box((.11,.12,1.5),(x+dx,5.08,2.75),gold)
        for dz in (-.70,.70): s.box((1.35,.12,.11),(x,5.08,2.75+dz),gold)
        # rug and chairs
        s.lathe([(0,.006),(2.05,.006),(2.05,0)],s.mat('rug','#8a1a24',.95,tex='voro',col2='#b03038',scale=1.8),(0,1.1,0),(0,0,0),(1.25,.85,1),seg=64); s.lathe([(1.86,.008),(2.0,.008)],s.mat('rugt','#d8a850',.9),(0,1.1,0),(0,0,0),(1.25,.85,1),seg=64)
        for x,y,a in ((-5.2,3.4,.6),(5.6,3.0,-.7)): s.box((.95,.85,.42),(x,y,.40),red,(0,0,a),bevel=.08); s.box((.95,.20,1.05),(x-.36*math.sin(a)*-1,y+.36*math.cos(a),.95),red,(0,0,a),bevel=.08)
        # chandelier
        s.lathe([(.05,.5),(.10,.35),(.06,.2),(.16,.05),(.05,-.12),(0,-.2)],gold,(0,1.6,3.75)); s.tube([(0,1.6,4.2),(0,1.6,4.9)],.02,gold)
        for i in range(8): a=2*math.pi*i/8; p=[(math.cos(a)*r,1.6+math.sin(a)*r,3.80+z) for r,z in ((.1,0),(.35,-.14),(.6,-.06),(.68,.10))]; s.tube(p,.022,gold,6); s.lathe([(.022,0),(.022,.16)],s.mat('white','#f4f0ea',.8),(p[-1][0],p[-1][1],3.92),seg=6); s.sphere(.035,(p[-1][0],p[-1][1],4.12),s.mat('flame2','#ffd890',1,emit=26 if not night else .4),(1,1,1.7),seg=8)
        if not night: s.point((0,1.6,3.5),190,'#ffcf90',.5)
    if tree:
        tx,ty=treepos; H=3.75*scale; pm=s.mat('fir','#12492c',.75,tex='noise',col2='#1f6a3c',scale=3.); s.pine((tx,ty,.32*scale),H,1.28*scale,17,pm,seed=3,dense=1.5,trunk=s.mat('trunk','#3a2216',.9)); s.lathe([(.30*scale,0),(.36*scale,.34*scale),(.30*scale,.34*scale)],red,(tx,ty,0)); R=random.Random(9); cols=['#e02838','#f0c040','#3a78e0','#e060a0','#f4f4f4','#40b878']
        for i in range(64):
            u=R.random()**.8*.92; a=2*math.pi*(i*.618); r=1.28*scale*(1-u)**.85*.98; z=.32*scale+H*(.09+.88*u)-.12*scale*(1-u); s.sphere(R.uniform(.055,.085)*scale,(tx+r*math.cos(a),ty+r*math.sin(a),z),s.mat('ball%d'%(i%5),cols[i%5],.12,metal=.35,coat=1),seg=12)
        for i in range(90):
            u=R.random()**.8*.95; a=2*math.pi*(i*.618+.3); r=1.28*scale*(1-u)**.85*1.02; z=.32*scale+H*(.10+.88*u)-.10*scale*(1-u); c=['#ffd070','#ff7a5a','#7ac8ff','#ffe8a8'][i%4]; s.sphere(.026*scale,(tx+r*math.cos(a),ty+r*math.sin(a),z),s.mat('light%d'%(i%4),c,1,emit=26 if not night else 34),seg=6)
        g=[]; 
        for i in range(150): u=i/149*.94; a=u*38; r=1.28*scale*(1-u)**.85*1.0+.02; g.append((tx+r*math.cos(a),ty+r*math.sin(a),.32*scale+H*(.09+.88*u)-.10*scale*(1-u)))
        s.tube(g,.020*scale,gold,5)
        star=s.mat('star','#ffe48a',1,emit=16); zz=.32*scale+H*1.03
        for k in range(5): a=math.pi/2+2*math.pi*k/5; v=[(0,-.05,0),(.09*math.cos(a+.63),0,.09*math.sin(a+.63)),(.24*math.cos(a),0,.24*math.sin(a)),(.09*math.cos(a-.63),0,.09*math.sin(a-.63))]; s.obj([(x*scale,y*scale,z*scale) for x,y,z in v],[(0,1,2),(0,2,3)],star,(tx,ty-.02,zz),smooth=False)
        s.point((tx-.3,ty-1.5*scale,.32+H*.45),60*scale if not night else 95*scale,'#ffb870',.5)
        if not only_tree:
            for i,(x,y,a,b,c) in enumerate([(-.9,-1.0,.5,.38,.36),(-.25,-1.25,.42,.34,.5),(.45,-1.1,.55,.4,.3),(1.05,-.7,.4,.4,.42),(-1.35,-.45,.36,.36,.26),(.1,-1.6,.3,.3,.22)]):
                m=s.mat('gift%d'%i,['#b8202c','#e8d8b0','#2a5a9a','#2f7a48','#d880a0','#e0a030'][i],.4); r=s.mat('rib%d'%i,['#f0d070','#c82030','#f4f4f4','#f0d070','#ffffff','#a01830'][i],.35); s.box((a,b,c),(tx+x,ty+y,c/2),m,(0,0,i*.4),bevel=.01); s.box((a*.18,b*1.03,c*1.02),(tx+x,ty+y,c/2),r,(0,0,i*.4)); s.box((a*1.03,b*.2,c*1.02),(tx+x,ty+y,c/2),r,(0,0,i*.4)); s.sphere(.07,(tx+x,ty+y,c+.03),r,(1.6,.7,.7),seg=8)
    if night: s.area((-1.5,4.7,3.2),(-.6,-1,0),2.2,360,'#7a9cff'); s.area((0,-7,5),(0,2,1),6,95,'#6a86e8'); s.area((5,4.7,3.2),(1.5,-1,0),2,140,'#7a9cff')
    else: s.area((-3,-7,4.6),(0,2,1.2),4,430,'#ffdcb0'); s.area((4,-6,4.6),(1,3,1.2),4,240,'#ffc890')
    return s
G=floor(-20,5.0)
if __name__=='__main__':
    w=sys.argv[1]
    if w=='theatre': s=theatre(); s.shoot('theatre',(0,-13.2,2.4),(0,2,2.75),46,gloss=None); s.shoot('apron',(0,-9.2,1.75),(0,2,1.95),40,gloss=floor(1.0,2.5))
    if w=='street': s=street(); s.shoot('street_a',(0,-10.4,1.75),(0,3,2.5),44); s.shoot('street_b',(-2.6,-5.2,1.6),(-.2,3,2.0),42)
    if w=='workshop': s=workshop(); s.shoot('workshop_a',(.2,-4.9,1.62),(0,1,1.42),40); s.shoot('workshop_b',(-.9,-2.6,1.42),(.02,1,1.20),38)
    if w=='parlor': s=parlor(); s.shoot('parlor_a',(0,-9.0,1.75),(0,2,1.72),40,gloss=G); s.shoot('parlor_b',(-1.5,-6.4,1.45),(-.1,1.5,1.35),38,gloss=G); s.shoot('parlor_c',(1.9,-5.0,1.35),(.9,1.5,1.40),40,gloss=G)
    if w=='night': s=parlor(True); s.shoot('night_a',(0,-9.0,1.75),(0,2,1.72),40,gloss=G); s.shoot('night_b',(-1.3,-5.2,1.35),(.3,1.5,1.25),40,gloss=G)
    if w=='grow': s=parlor(True,tree=False); s.shoot('night_bare',(0,-9.0,1.75),(0,2,1.72),40,gloss=G); s=parlor(True,only_tree=True); s.shoot('tree_only',(0,-9.0,1.75),(0,2,1.72),40); s=parlor(True,scale=3.0,treepos=(1.9,5.6)); 
