from lib import *
G=floor(-20,4.6)
def cloud(s,loc,r,mat,seed=0,n=9):
    R=random.Random(seed)
    for i in range(n): s.sphere(r*R.uniform(.35,.7),(loc[0]+R.uniform(-1,1)*r*1.3,loc[1]+R.uniform(-.3,.3)*r,loc[2]+R.uniform(-.25,.35)*r),mat,seg=16,key='cl'+mat.name+str(i%4))
def castle(s,x,y,z,k,wall,roof,win):
    for dx,h,r in ((0,5.2,.8),(-1.3,3.9,.6),(1.3,4.1,.6),(-2.4,2.8,.5),(2.4,3.0,.5),(-.65,4.6,.35),(.7,6.0,.36)):
        s.lathe([(r*k,0),(r*k,h*k),(r*1.15*k,h*k),(r*1.15*k,(h+.18)*k)],wall,(x+dx*k,y,z),seg=20); s.lathe([(r*1.25*k,0),(r*.7*k,r*1.4*k),(0,r*3.1*k)],roof,(x+dx*k,y,z+(h+.16)*k),seg=20); s.sphere(.09*k,(x+dx*k,y,z+(h+.2+r*3.1)*k),win,seg=8)
        for q in range(int(h*1.1)): s.box((.16*k,.1,.34*k),(x+dx*k,y-r*k*1.0,z+(.8+q*.95)*k),win)
    s.box((5.4*k,.5*k,2.2*k),(x,y+.1,z+1.1*k),wall)
def palace():
    s=Set(samples=130); s.sky([(-1,'#f0a8c4'),(0,'#ffd8c8'),(.10,'#ffc0d4'),(.32,'#c8a8f0'),(.7,'#8088e0')])
    fl=s.mat('floor','#ffe6ee',.10,tex='check',col2='#f4a8c4',scale=1.0,mapping=(.9,.9,.9),coat=.6); s.plane(60,24,(0,4,0),fl); st=s.stripes('mint','#ffffff','#58c8a8',4.2); st2=s.stripes('rasp','#ffffff','#e84880',4.2); cream=s.mat('cream','#fff6ea',.35,coat=.3); pk=s.mat('pink','#f48ab4',.3,coat=.5); lv=s.mat('lav','#b490ec',.3,coat=.5); yl=s.mat('yel','#ffd45c',.3,coat=.5); mn=s.mat('mn','#7adcc0',.3,coat=.5)
    for i,(x,y) in enumerate(((-4.4,3.4),(4.4,3.4),(-3.0,6.0),(3.0,6.0),(-6.2,1.6),(6.2,1.6))):
        s.lathe([(.36,0),(.36,.10),(.26,.18),(.24,4.1),(.34,4.25),(.38,4.4)],st if i%2==(i//2)%2 else st2,(x,y,0),seg=36); s.lathe([(.44,0),(.46,.12),(.36,.22)],cream,(x,y,0)); s.lathe([(.30,4.1),(.46,4.3),(.46,4.5)],cream,(x,y,0)); 
        for k in range(3): s.lathe([(.40-.12*k,0),(.44-.12*k,.08),(.30-.10*k,.2)],cream,(x,y,4.5+.18*k)); 
        s.sphere(.13,(x,y,5.12),s.mat('cherry','#d81838',.1,coat=1))
    for y,x1,z in ((3.4,4.4,4.75),(6.0,3.0,4.75)):
        n=26
        for i in range(n+1): a=math.pi*i/n; s.sphere(.22,(-x1*math.cos(a),y,z+1.35*math.sin(a)),[cream,pk,cream,lv][i%4],seg=14,key='arch%d'%(i%4))
    for k,(w,h) in enumerate(((5.0,.16),(4.4,.32),(3.8,.48))): s.box((w,1.0,.16),(0,6.6+k*.5,h-.08),cream,bevel=.03); s.box((w+.02,.05,.05),(0,6.1+k*.5,h-.02),pk)
    castle(s,0,17,1.2,1.05,s.mat('cw','#fff0f4',.6),s.mat('cr','#e880b8',.4),s.mat('win','#ffcf70',1,emit=2.2)); hill=s.mat('hill','#ffd4e4',.8); s.sphere(1,(0,19,-6.2),hill,(16,7,8.2),seg=48); s.sphere(1,(-15,22,-6),s.mat('hill2','#e4c0f4',.8),(13,7,9),seg=40); s.sphere(1,(15,22,-6),s.mat('hill2','#e4c0f4',.8),(13,7,9),seg=40)
    cw=s.mat('cloud','#fff4fa',.9)
    for i,(x,y,z,r) in enumerate(((-9,26,9,2.4),(8,28,11,2.8),(-3.5,32,13.5,2.0),(14,30,7.5,2.2),(-16,30,12,2.6))): cloud(s,(x,y,z),r,cw,i)
    R=random.Random(2)
    for i in range(16): x=R.choice((-1,1))*R.uniform(3.4,6.6); y=R.uniform(4.2,6.8); r=R.uniform(.16,.34); s.lathe([(r,0),(r*.98,r*.5),(r*.7,r*1.1),(0,r*1.35)],[pk,lv,yl,mn][i%4],(x,y,0),seg=20)
    s.sun((.85,.25,.5),2.6,'#fff0dc',6); s.area((0,-9,6),(0,3,1),8,520,'#ffe8f0'); return s
def coffee():
    s=Set(samples=170); s.sky([(-1,'#0a0c1c'),(0,'#4a2848'),(.10,'#2c2450'),(.45,'#0a1030')]); fl=s.mat('floor','#0e3a40',.08,tex='check',col2='#155058',scale=1.,mapping=(1.1,1.1,1),coat=.6); s.plane(40,24,(0,4,0),fl); cop=s.mat('copper','#c8682c',.22,metal=1); br=s.mat('brass','#e0a840',.25,metal=1); teal=s.mat('teal','#126a68',.6,tex='voro',col2='#1a8a80',scale=2.)
    # tall scalloped arcade
    wall=s.mat('wall','#2a1a3c',.8,tex='noise',col2='#3a2450',scale=1.2); y=5.6
    for x in (-4.6,-1.65,1.65,4.6): s.box((.55,.5,3.0),(x,y,1.5),wall); s.lathe([(.36,0),(.36,.12),(.30,.2)],br,(x,y-.1,2.86),seg=20); s.lathe([(.38,0),(.38,.16),(.30,.24)],br,(x,y-.1,0),seg=20)
    def arch(cx,w):
        n=36; o=[]; q=[]
        for i in range(n+1): a=math.pi*i/n; r=w*(1+.07*abs(math.sin(a*4.5))); o.append((cx-r*math.cos(a),3.0+1.18*r*math.sin(a)*(1+.12*math.sin(a)**6)))
        v=[(x,y-.25,z) for x,z in o]+[(x,y-.25,5.6) for x,z in o]+[(x,y+.25,z) for x,z in o]; f=[(i,i+1,n+1+i+1,n+1+i) for i in range(n)]+[(i,2*(n+1)+i,2*(n+1)+i+1,i+1) for i in range(n)]; s.obj(v,f,wall,smooth=False); s.tube([(x,y-.30,z) for x,z in o],.055,br,8)
    arch(0,1.42); arch(-3.12,1.22); arch(3.12,1.22); s.box((16,.5,1.4),(0,y,6.1),wall); s.box((16,.56,.08),(0,y-.02,5.45),br)
    for sg in (-1,1): s.box((4,.5,8),(sg*6.8,y,4),wall)
    # giant coffee pot and cups glowing with candle light
    s.lathe([(.72,0),(.98,.18),(1.02,.75),(.80,1.35),(.42,1.95),(.36,2.35),(.50,2.65),(.46,2.72)],cop,(-3.6,3.6,0),seg=48,flute=.05,nf=18); s.lathe([(.50,0),(.40,.18),(.15,.42),(.05,.5),(.10,.62),(0,.74)],br,(-3.6,3.6,2.7)); s.tube([(-2.7,3.5,.75),(-2.2,3.45,1.15),(-2.02,3.4,1.75),(-1.72,3.35,2.15)],[.20,.14,.09,.07],cop,14); s.tube([(-4.5,3.6,2.1),(-5.05,3.6,1.9),(-5.1,3.6,1.2),(-4.55,3.6,.7)],.08,br,10); s.lathe([(1.04,.72),(1.06,.76),(1.04,.80)],br,(-3.6,3.6,0),seg=48)
    cup=s.mat('cup','#1f7f8c',.15,coat=1); 
    for x,yy,k in ((3.7,3.9,1.0),(2.55,3.2,.55)): s.lathe([(0,.02),(.95*k,.02),(1.05*k,.10*k),(1.0*k,.12*k)],br,(x,yy,0),seg=40); s.lathe([(.36*k,.10*k),(.42*k,.16*k),(.70*k,.55*k),(.80*k,1.05*k),(.76*k,1.05*k),(.70*k,.9*k),(0,.9*k)],cup,(x,yy,0),seg=40); s.lathe([(.81*k,1.0*k),(.83*k,1.06*k),(.75*k,1.06*k)],br,(x,yy,0),seg=40); s.lathe([(0,.93*k),(.73*k,.93*k)],s.mat('brew','#2a1208',.1),(x,yy,0),seg=30)
    # lanterns
    R=random.Random(4); lc=['#ffb040','#ff6a48','#4ad0c0','#d868b8']
    for i,(x,yy,z) in enumerate(((-2.4,2.6,3.55),(2.4,2.6,3.45),(-.9,4.2,3.75),(1.0,4.2,3.85),(-4.6,2.2,3.7),(4.7,2.2,3.75),(0,3.0,4.15),(-3.4,1.2,4.1),(3.4,1.2,4.15))):
        c=lc[i%4]; s.tube([(x,yy,z+.3),(x,yy,5.8)],.012,br,5); s.lathe([(.02,-.30),(.13,-.20),(.17,0),(.13,.18),(.05,.28)],s.mat('lan%d'%(i%4),c,.4,emit=3.6),(x,yy,z),seg=12); s.lathe([(.06,.26),(.10,.20),(.02,.36)],br,(x,yy,z),seg=12); s.lathe([(.05,-.28),(.09,-.22),(.02,-.40)],br,(x,yy,z),seg=12); s.point((x,yy-.35,z-.1),17,c,.15)
    for x0,x1,c in ((-6.8,-4.9,'#b02a58'),(4.9,6.8,'#b02a58')): s.drape(x0,x1,0,5.4,3.2,s.mat('silk'+c,c,.4,sheen=1),folds=6,depth=.12,n=90)
    s.swag(-5.2,0,5.35,.75,2.9,s.mat('silk2','#d08a28',.4,sheen=1),.16,5); s.swag(0,5.2,5.35,.75,2.9,s.mat('silk2','#d08a28',.4,sheen=1),.16,5)
    st=s.mat('star','#ffffff',1,emit=5)
    for i in range(150): a=R.uniform(-.8,.8); e=R.uniform(.03,.7); s.sphere(R.uniform(.06,.17),(90*math.sin(a)*math.cos(e),90*math.cos(a)*math.cos(e),90*math.sin(e)),st,seg=6,key='star')
    # crescent
    v=[];n=24
    for i in range(n+1): a=-math.pi/2*.92+math.pi*.92*i/n; v+=[(3.2*math.cos(a),0,3.2*math.sin(a)),(3.2*math.cos(a)*.52+.0,0,3.2*math.sin(a)*.98)]
    s.obj(v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],s.mat('cres','#ffe6b0',1,emit=3.2),(1.5,60,21),(0,.5,0),smooth=False)
    s.area((0,-7,5.5),(0,2,.8),3,260,'#ffb878'); s.spot((0,-3,6.6),(0,1,0),42,900,'#ffcf98',.8); s.area((0,9,3),(0,3,1.5),4,240,'#a070ff'); return s
def tea():
    s=Set(samples=130); s.sky([(-1,'#bfe6d4'),(0,'#f6efd8'),(.18,'#d8efe0'),(.6,'#9ed4cc')]); fl=s.mat('floor','#dff2e6',.10,tex='noise',col2='#b8e0d0',scale=.7,coat=.6); s.plane(60,24,(0,4,0),fl); por=s.mat('por','#fbfaf4',.08,coat=1); blu=s.mat('blu','#2a5ac0',.15,coat=1); gold=s.mat('gold','#dca545',.25,metal=1); cel=s.mat('cel','#8fcbb4',.12,coat=1); red=s.mat('red','#d8402c',.3,coat=.5)
    # great plate as a moon
    s.lathe([(0,0),(2.35,0),(2.5,-.02),(3.35,-.32),(3.42,-.30)],por,(0,6.8,2.9),(-math.pi/2,0,0),seg=72)
    for r0,r1,y in ((2.42,2.52,-.03),(3.22,3.38,-.31),(1.70,1.76,-.012)): s.lathe([(r0,y),(r1,y-.01)],blu if r0<3 else gold,(0,6.74,2.9),(-math.pi/2,0,0),seg=72)
    for k in range(16): a=2*math.pi*k/16; s.blossom((2.93*math.cos(a),6.50,2.9+2.93*math.sin(a)),.24,blu,gold,(math.pi/2,0,0))
    def pot(x,y,k,m):
        s.lathe([(0,0),(.55*k,0),(.62*k,.10*k),(1.0*k,.55*k),(1.05*k,1.0*k),(.80*k,1.45*k),(.42*k,1.62*k),(.40*k,1.70*k)],m,(x,y,0),seg=48); s.lathe([(.46*k,1.66*k),(.40*k,1.80*k),(.16*k,1.95*k),(.10*k,2.0*k),(.13*k,2.1*k),(0,2.2*k)],m,(x,y,0),seg=36); s.lathe([(1.055*k,.92*k),(1.07*k,1.0*k),(1.045*k,1.06*k)],gold,(x,y,0),seg=48); s.lathe([(.47*k,1.63*k),(.49*k,1.68*k),(.45*k,1.71*k)],gold,(x,y,0),seg=36); d=-1 if x>0 else 1
        s.tube([(x+d*.9*k,y,.65*k),(x+d*1.35*k,y,.85*k),(x+d*1.5*k,y,1.35*k),(x+d*1.78*k,y,1.55*k)],[.22*k,.15*k,.10*k,.08*k],m,14); s.tube([(x-d*.85*k,y,1.35*k),(x-d*1.35*k,y,1.5*k),(x-d*1.6*k,y,1.1*k),(x-d*1.35*k,y,.6*k),(x-d*.95*k,y,.55*k)],.085*k,gold,10)
        for q in range(9): a=2*math.pi*q/9; s.blossom((x+1.03*k*math.cos(a),y+1.03*k*math.sin(a),.62*k),.17*k,blu if m is por else red,gold,(0,math.pi/2,a))
    pot(-4.0,4.4,1.35,por); pot(4.1,4.6,1.25,cel)
    for i,(x,y) in enumerate(((-2.35,3.7),(2.3,3.8))):
        for q in range(3): k=.55-.05*q; z=q*.40; s.lathe([(.25*k,z),(.32*k,z+.05),(.75*k,z+.42*k),(.90*k,z+.80*k),(.86*k,z+.80*k),(.3*k,z+.2)],[por,cel,por][q],(x+.05*(q%2),y,0),seg=36); s.lathe([(.905*k,z+.76*k),(.92*k,z+.81*k),(.86*k,z+.81*k)],[blu,gold,red][q],(x+.05*(q%2),y,0),seg=36)
    # blossom branches
    bk=s.mat('bark','#5a3428',.8); pk=s.mat('petal','#ff9ab8',.6,trans=0); wh=s.mat('wh','#fff0f4',.6); R=random.Random(5)
    for sg in (-1,1):
        p=[(sg*6.4,3.2,2.6),(sg*5.2,3.1,3.6),(sg*4.0,3.0,4.2),(sg*2.7,2.9,4.35),(sg*1.6,2.9,4.6)]; s.tube(p,[.14,.11,.08,.05,.02],bk,8); s.tube([p[1],(sg*4.4,2.9,3.2),(sg*3.6,2.8,3.1)],[.08,.05,.015],bk,8); s.tube([p[2],(sg*3.4,2.9,4.9),(sg*2.9,2.9,5.3)],[.06,.04,.015],bk,8)
        for i in range(34): a=R.randrange(4); t=R.random(); q=[p[a][j]+(p[a+1][j]-p[a][j])*t+R.uniform(-.22,.22) for j in range(3)]; s.blossom(q,R.uniform(.10,.17),pk if i%3 else wh,gold,(R.uniform(.6,1.9),R.uniform(-.6,.6),R.random()*3))
        for i in range(8): q=(sg*(3.6+R.random()*.9),2.8+R.uniform(-.1,.1),3.05+R.uniform(-.1,.2)); s.blossom(q,.12,pk,gold,(1.3,R.uniform(-.6,.6),0))
    cw=s.mat('cloud','#ffffff',.9); 
    for i,(x,y,z,r) in enumerate(((-9,24,6,2.2),(9,24,7,2.2),(-4,30,11,1.8),(6,30,12,2.0))): cloud(s,(x,y,z),r,cw,i+3)
    s.sun((.75,-.3,-.4),2.3,'#fff4dc',5); s.area((0,-9,6),(0,3,1),8,480,'#fffaf0'); return s
def candy():
    s=Set(samples=130); s.sky([(-1,'#9ad8f0'),(0,'#e8f8ff'),(.15,'#a8e0f8'),(.6,'#3a98d8')]); fl=s.mat('floor','#ffffff',.12,tex='stripe',col2='#e83844',scale=.30,mapping=(1,0,0),coat=.6); s.plane(60,24,(0,4,0),fl); rw=s.stripes('rw','#ffffff','#e01c2c',4.5); gw=s.stripes('gw','#ffffff','#18a058',4.5); sug=s.mat('sugar','#f4faff',.7,tex='noise',col2='#ffffff',scale=3.,bump=.3)
    for sg in (-1,1): s.candycane((sg*4.6,4.4,0),5.6,.26,rw,(0,0,0),hook=-sg*1.0); s.candycane((sg*3.15,6.2,0),4.6,.20,gw,(0,0,0),hook=-sg); s.candycane((sg*6.4,2.6,0),4.4,.22,gw,(0,0,0),hook=-sg)
    s.sphere(1,(-6,11,-1.6),sug,(6.5,4,4.2),seg=48); s.sphere(1,(5.5,12,-1.8),sug,(7,4,4.6),seg=48); s.sphere(1,(0,15,-2),sug,(9,4,5.4),seg=48)
    def lolly(x,y,z,h,r,a,b):
        s.tube([(x,y,z),(x,y,z+h)],.05,s.mat('stick','#fff8ee',.4),8); n=60; m1=s.mat('l'+a,a,.12,coat=1); m2=s.mat('l'+b,b,.12,coat=1)
        for j,m in enumerate((m1,m2)): pts=[(x+r*(.06+.94*i/n)*math.cos(i/n*13+j*math.pi),y-.02,z+h+r*.9+r*(.06+.94*i/n)*math.sin(i/n*13+j*math.pi)) for i in range(n+1)]; s.tube(pts,r*.135,m,8)
    lolly(-5.2,8.2,1.6,1.6,.95,'#f04888','#ffd84c'); lolly(5.0,8.6,1.8,1.9,1.05,'#6a58e0','#7ae8d0'); lolly(-1.6,11.2,2.6,1.5,.8,'#ff8a2c','#ffffff'); lolly(1.9,11.6,2.8,1.8,.85,'#28b878','#ffffff'); lolly(-8.4,9,1.8,2.0,1.0,'#28b8e8','#ffffff'); lolly(8.4,9,1.8,1.6,1.0,'#f04848','#ffffff')
    R=random.Random(6); cs=['#f04888','#ffd84c','#6a58e0','#28b878','#ff8a2c','#28b8e8']
    for i in range(34): x=R.choice((-1,1))*R.uniform(2.4,7.4); y=R.uniform(4.9,7.6); r=R.uniform(.16,.36); s.lathe([(r,0),(r*.98,r*.5),(r*.7,r*1.1),(0,r*1.35)],s.mat('g%d'%(i%6),cs[i%6],.25,coat=.8),(x,y,0),seg=20)
    pm=s.mat('pine','#1f9a68',.6,tex='snow',col2='#ffffff',scale=.5); 
    for i,(x,y,z,h) in enumerate(((-3.2,9.4,1.6,2.8),(3.4,10,1.9,3.0),(-7.2,10.6,2.3,3.4),(7.0,11,2.4,3.6),(.2,13,3.2,2.6))): s.pine((x,y,z),h,h*.33,9,pm,seed=i)
    cw=s.mat('cloud','#ffffff',.9)
    for i,(x,y,z,r) in enumerate(((-9,28,10,2.4),(9,28,11,2.6),(0,34,14,2.2))): cloud(s,(x,y,z),r,cw,i+9)
    s.sun((.7,.3,.5),3.0,'#fff6e4',4); s.area((0,-9,6),(0,3,1),8,520,'#ffffff'); return s
def marzipan():
    s=Set(samples=130); s.sky([(-1,'#ffe0d0'),(0,'#fff0e4'),(.5,'#ffd0dc')]); fl=s.mat('floor','#fff4ea',.10,tex='check',col2='#9adcc4',scale=1.,mapping=(1.1,1.1,1),coat=.6); s.plane(40,24,(0,4,0),fl); w=s.mat('wall','#ffc4d2',.6,tex='stripe',col2='#ffd8e0',scale=.42,mapping=(1,0,0)); s.box((20,.2,8),(0,6.2,4),w); cr=s.mat('cream','#fff8ee',.35,coat=.3); gold=s.mat('gold','#e0b050',.3,metal=1); ch=s.mat('choc','#4a2414',.2,coat=1); mint=s.mat('mint','#8fdcc0',.35,coat=.4); pk=s.mat('pink','#f78fb0',.35,coat=.4); lem=s.mat('lem','#ffe08a',.35,coat=.4); lil=s.mat('lil','#c0a4f0',.35,coat=.4); cher=s.mat('cherry','#d81838',.1,coat=1)
    s.box((20,.34,.95),(0,6.05,.47),cr,bevel=.03); s.box((20,.40,.08),(0,6.0,.96),gold)
    def cake(x,y,k,cols,n=3):
        z=.75*k; s.lathe([(.5*k,0),(.12*k,.08*k),(.10*k,.62*k),(1.35*k,.70*k),(1.38*k,.75*k),(1.35*k,.76*k)],gold,(x,y,0),seg=48)
        for t in range(n):
            r=(1.12-.32*t)*k; h=.62*k; s.lathe([(0,z),(r,z),(r,z+h-.05*k),(r-.05*k,z+h),(0,z+h)],cols[t],(x,y,0),seg=48); m=int(20-4*t)
            for q in range(m): a=2*math.pi*q/m; s.sphere(.085*k,(x+r*1.0*math.cos(a),y+r*1.0*math.sin(a),z+.05*k),cr,seg=10,key='pipe'); s.sphere(.10*k,(x+(r-.08*k)*math.cos(a),y+(r-.08*k)*math.sin(a),z+h+.02*k),cr,(1,1,1.2),seg=10,key='pipe2')
            for q in range(m//2): a=4*math.pi*q/m; s.tube([(x+r*1.01*math.cos(a+b*4*math.pi/m),y+r*1.01*math.sin(a+b*4*math.pi/m),z+h*.80-.16*k*math.sin(math.pi*b)) for b in np.linspace(0,1,7)],.028*k,[pk,cr,mint][t%3],6)
            z+=h
        for q in range(5): a=2*math.pi*q/5; s.sphere(.10*k,(x+.24*k*math.cos(a),y+.24*k*math.sin(a),z+.14*k),cher,seg=12)
        s.sphere(.13*k,(x,y,z+.24*k),cher,seg=12)
    cake(-3.55,4.3,1.12,(cr,pk,mint)); cake(3.6,4.4,1.05,(mint,cr,lil),3)
    def mac(x,y,z,r,m): s.lathe([(0,0),(r*.92,0),(r,r*.12),(r*.96,r*.24)],m,(x,y,z),seg=24); s.lathe([(r*.90,r*.24),(r*.92,r*.36)],cr,(x,y,z),seg=24); s.lathe([(r*.96,r*.36),(r,r*.46),(r*.85,r*.64),(0,r*.72)],m,(x,y,z),seg=24)
    for i,(x,y) in enumerate(((-1.75,5.0),(1.8,5.0),(-5.6,3.3),(5.7,3.3))):
        for q in range(5 if i<2 else 7): mac(x+.03*math.sin(q*2.1),y,q*.28,.40,[pk,mint,lem,lil][(q+i)%4])
    for x in (-5.4,-1.8,1.8,5.4):                                             # iced arch panels
        o=[(x-1.25*math.cos(a),5.98,2.9+1.25*math.sin(a)) for a in np.linspace(0,math.pi,20)]; o=[(x-1.25,5.98,1.05)]+o+[(x+1.25,5.98,1.05)]; s.tube(o,.075,cr,8)
        for p in o[::2]: s.sphere(.10,p,cr,seg=8,key='pn')
    for i in range(-7,8): s.swag(i*1.35-.68,i*1.35+.68,5.35,.42,5.95,cr,.10,3); s.sphere(.16,(i*1.35-.68,5.75,5.25),cher if i%2 else pk,seg=12)
    s.area((-3,-8,5.6),(0,3,1.4),5,760,'#fff0e0'); s.area((5,-6,5),(0,3,1.4),5,420,'#ffe4f0'); return s
def garden():
    s=Set(samples=150); s.sky([(-1,'#b08a5a'),(0,'#ffe2a8'),(.12,'#ffc898'),(.35,'#e8a8b8'),(.75,'#8a94d8')]); fl=s.mat('floor','#f4e2cc',.13,tex='noise',col2='#e4c8b0',scale=.6,coat=.5); s.plane(24,18,(0,1.5,0),fl); gr=s.mat('grass','#4a7a34',.9,tex='noise',col2='#6a9a44',scale=4.); s.plane(80,60,(0,34,-.02),gr); wh=s.mat('white','#fff4e4',.5); leaf=s.mat('leaf','#2f6a34',.7,tex='noise',col2='#5a9a44',scale=6.); R=random.Random(7); rc=[s.mat('r%d'%i,c,.55,sheen=.4) for i,c in enumerate(('#f0527e','#ff9ab4','#fff0e4','#f8b04c','#c878e0'))]
    def vine(pts,rad,n,rs):
        for i in range(n):
            t=R.random()*(len(pts)-1.001); a=int(t); f=t-a; p=[pts[a][j]+(pts[a+1][j]-pts[a][j])*f+R.gauss(0,rad*.55) for j in range(3)]; s.sphere(1,p,leaf,(rad*R.uniform(.5,.9),)*3,seg=8,key='lf')
        for i in range(int(n*.62)):
            t=R.random()*(len(pts)-1.001); a=int(t); f=t-a; p=[pts[a][j]+(pts[a+1][j]-pts[a][j])*f+R.gauss(0,rad*.55) for j in range(3)]; p[1]-=rad*.7; s.rose(p,rs*R.uniform(.8,1.3),rc[R.randrange(5)],(R.uniform(.9,1.7),R.uniform(-.5,.5),R.random()*6))
    for k,(y,w,h) in enumerate(((3.6,3.5,3.2),(6.4,3.0,3.1),(9.4,2.6,3.0),(12.6,2.3,2.9))):
        p=[(-w,y,z) for z in np.linspace(0,h,8)]+[(-w*math.cos(a),y,h+w*.52*math.sin(a)) for a in np.linspace(.1,math.pi-.1,16)]+[(w,y,z) for z in np.linspace(h,0,8)]; s.tube(p,.09,wh,10); vine(p,.26 if k<2 else .22,150 if k<2 else 90,.17)
    for sg in (-1,1):
        for y in (4.4,7.4,10.6): s.box((3.0,1.1,1.25),(sg*(5.2),y,.62),leaf,bevel=.12); vine([(sg*3.8,y-.6,1.0),(sg*6.6,y-.6,1.05)],.22,30,.17)
        s.lathe([(.42,0),(.42,.1),(.2,.2),(.16,.55),(.42,.8),(.52,1.0),(.46,1.0)],wh,(sg*2.65,4.2,0),seg=28); vine([(sg*2.65-.2,4.2,1.15),(sg*2.65+.2,4.2,1.35)],.26,40,.18); s.lathe([(.05,0),(.05,1.5)],s.mat('trunk','#6a4a30',.9),(sg*6.8,3.4,0)); s.sphere(.85,(sg*6.8,3.4,2.1),leaf,seg=24); vine([(sg*6.8-.5,2.8,1.9),(sg*6.8+.5,2.8,2.4)],.4,20,.17)
    # fountain
    s.lathe([(1.35,0),(1.45,.35),(1.30,.38),(1.25,.2),(.25,.2),(.16,.9),(.7,1.05),(.75,1.12),(.12,1.10),(.10,1.6),(.36,1.70),(.38,1.75),(0,1.72)],wh,(0,15.5,0),seg=40); wat=s.mat('water','#bfe8ff',.05,emit=.5); s.lathe([(0,.3),(1.28,.3)],wat,(0,15.5,0)); 
    for q in range(12): a=2*math.pi*q/12; s.tube([(.35*math.cos(a),15.5+.35*math.sin(a),1.75),(.6*math.cos(a),15.5+.6*math.sin(a),1.9),(.85*math.cos(a),15.5+.85*math.sin(a),1.3),(.95*math.cos(a),15.5+.95*math.sin(a),.4)],.02,wat,5)
    far=s.mat('far','#7a9a6a',.9); 
    for i in range(26): x=-26+i*2.1; s.sphere(1,(x,30+R.random()*6,1.4),far if i%2 else leaf,(1.7+R.random(),1.4,2.2+R.random()*1.6),seg=14,key='bush%d'%(i%2))
    s.sphere(3.4,(-7,70,11.5),s.mat('sunb','#fff0c0',1,emit=5),seg=32); cw=s.mat('cloud','#ffe4d4',.9)
    for i,(x,y,z,r) in enumerate(((9,40,12,2.6),(-14,42,15,2.8),(3,46,17,2.2))): cloud(s,(x,y,z),r,cw,i+20)
    s.sun((1.12,0,-.42),3.4,'#ffd8a0',3); s.area((0,-9,6),(0,3,1),8,560,'#ffe8d8'); s.area((-6,12,8),(0,2,1),5,700,'#ffd090'); return s
def plum():
    s=Set(samples=170); s.sky([(-1,'#120a2c'),(0,'#5a3a90'),(.14,'#3a2874'),(.5,'#120c3c')]); fl=s.mat('floor','#4a3a80',.07,tex='noise',col2='#6250a0',scale=.7,coat=.7); s.plane(40,24,(0,4,0),fl); lace=s.mat('lace','#ffe4f8',.5,emit=1.25); glow=s.mat('glow','#ffc8f0',1,emit=3.2); gold=s.mat('gold','#e8b860',.25,metal=1); wh=s.mat('wh','#e8dcff',.35,coat=.4)
    # luminous lace rose-window behind the dancer
    cx,cy,cz=0,6.6,2.75
    def ring(r,t,m,n=96): s.tube([(cx+r*math.cos(a),cy,cz+r*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)],t,m,8)
    for r,t in ((.45,.035),(1.05,.028),(1.95,.040),(2.75,.045)): ring(r,t,lace)
    for k in range(16):
        a=2*math.pi*k/16; ca,sa=math.cos(a),math.sin(a); s.tube([(cx+r*ca,cy,cz+r*sa) for r in (.45,2.75)],.020,lace,6)
        for r0,r1,w in ((1.05,1.95,.30),(1.95,2.75,.24)): b=a+math.pi/16; q=[(r0+(r1-r0)*(.5-.5*math.cos(u)),w*math.sin(u)) for u in np.linspace(0,2*math.pi,22)]; s.tube([(cx+r*math.cos(b)-d*math.sin(b),cy,cz+r*math.sin(b)+d*math.cos(b)) for r,d in q],.020,lace,6)
        s.tube([(cx+2.75*math.cos(a+u*math.pi/8)*(1+.13*math.sin(u*math.pi)),cy,cz+2.75*math.sin(a+u*math.pi/8)*(1+.13*math.sin(u*math.pi))) for u in np.linspace(0,1,9)],.032,lace,6); s.sphere(.075,(cx+2.75*ca,cy-.05,cz+2.75*sa),glow,seg=10); s.sphere(.055,(cx+1.95*math.cos(a+.196),cy-.05,cz+1.95*math.sin(a+.196)),glow,seg=8)
    s.lathe([(0,0),(2.9,0)],s.mat('halo','#b888f0',1,emit=.42),(cx,cy+.25,cz),(math.pi/2,0,0),seg=64)
    pc=[s.mat('plum%d'%i,c,.10,coat=1,emit=e) for i,(c,e) in enumerate((('#8a2a9a',.35),('#d84a9a',.45),('#5a4ad8',.40)))]
    R=random.Random(3)
    for i in range(22): sg=-1 if i%2 else 1; x=sg*R.uniform(3.0,6.6); y=R.uniform(3.4,6.6); r=R.uniform(.20,.52); s.sphere(r,(x,y,r*.96),pc[i%3],seg=24); s.tube([(x,y,r*1.9),(x+.05,y,r*2.25)],.02,gold,6)
    for sg in (-1,1):
        for x,y in ((3.7,5.0),(5.3,3.0)):
            s.lathe([(.34,0),(.34,.12),(.22,.2),(.19,3.9),(.30,4.1),(.34,4.3)],wh,(sg*x,y,0),seg=36,flute=.10,nf=12); s.lathe([(.36,.10),(.30,.22)],gold,(sg*x,y,0)); s.lathe([(.28,4.0),(.38,4.2),(.38,4.32)],gold,(sg*x,y,0)); s.sphere(.24,(sg*x,y,4.62),s.mat('orb','#ffd8f0',1,emit=5)); s.point((sg*x,y-.5,4.5),40,'#ffb8e8',.2)
    for k in range(7):
        x0,x1=-6.2+k*1.8,-6.2+(k+1)*1.8
        for i in range(10): u=i/10; s.sphere(.045,(x0+(x1-x0)*u,3.4,5.15-.55*4*u*(1-u)),s.mat('fairy','#ffe8b0',1,emit=15),seg=6)
    st=s.mat('star','#ffffff',1,emit=5)
    for i in range(170): a=R.uniform(-.8,.8); e=R.uniform(.03,.7); s.sphere(R.uniform(.06,.17),(90*math.sin(a)*math.cos(e),90*math.cos(a)*math.cos(e),90*math.sin(e)),st,seg=6,key='star')
    s.spot((0,-5,7.5),(0,1,0),36,1500,'#ffe0f0',.7); s.area((0,-8,5),(0,3,1),5,160,'#b098ff'); s.area((0,8.5,3),(0,3,1),3,200,'#d8a0ff'); return s
if __name__=='__main__':
    w=sys.argv[1]; f=globals()[w](); 
    if w=='palace': f.shoot('palace_a',(0,-9.0,1.7),(0,2,1.85),42,gloss=G); f.shoot('palace_b',(0,-6.2,1.35),(0,2,1.45),38,gloss=G)
    if w=='coffee': f.shoot('coffee_a',(0,-7.6,1.5),(0,2,1.75),40,gloss=G); f.shoot('coffee_b',(1.7,-5.2,1.25),(-.3,1.5,1.30),38,gloss=G); f.shoot('coffee_c',(-1.2,-3.9,1.30),(.2,1.5,1.25),36,gloss=G)
    if w=='tea': f.shoot('tea_a',(0,-8.6,1.6),(0,2,1.75),40,gloss=G); f.shoot('tea_b',(-1.6,-5.6,1.3),(.2,1.5,1.35),38,gloss=G)
    if w=='candy': f.shoot('candy_a',(0,-8.6,1.45),(0,2,1.75),40,gloss=G); f.shoot('candy_b',(1.4,-5.6,1.05),(-.1,1.5,1.35),40,gloss=G)
    if w=='marzipan': f.shoot('marzipan_a',(0,-8.4,1.6),(0,2,1.7),40,gloss=G); f.shoot('marzipan_b',(-1.4,-5.4,1.3),(.1,1.5,1.35),38,gloss=G)
    if w=='garden': f.shoot('garden_a',(0,-9.6,1.9),(0,2,1.75),42,gloss=G); f.shoot('garden_b',(0,-6.4,1.4),(0,2,1.45),38,gloss=G); f.shoot('garden_c',(-3.4,-6.0,1.5),(.5,2.5,1.35),38,gloss=G); f.shoot('garden_d',(2.0,-4.4,1.1),(-.2,1.5,1.35),38,gloss=G)
    if w=='plum': f.shoot('plum_a',(0,-6.6,1.45),(0,2,1.80),38,gloss=G); f.shoot('plum_b',(0,-4.4,1.22),(0,2,1.32),36,gloss=G); f.shoot('plum_c',(-2.0,-3.6,1.30),(.15,1.5,1.22),36,gloss=G)
