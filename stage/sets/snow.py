from lib import *
def build():
    s=Set(samples=140); s.sky([(-1,'#101c3c'),(-.02,'#33508c'),(.05,'#3a5a9c'),(.22,'#1c2f66'),(.6,'#0a1236')])
    ice=s.mat('ice','#8fb0dc',.10,spec=.6,tex='noise',col2='#c4dcf6',scale=.9); s.plane(60,24,(0,4,0),ice)
    sn=s.mat('snow','#dfeaff',.8,tex='noise',col2='#ffffff',scale=2.,bump=.3)
    def bank(y,h,amp,seed,x=26):
        R=np.random.default_rng(seed); p=R.random(6)*6; f=R.random(6)*.5+.12
        def fn(u,v): X=(u-.5)*2*x; top=h+amp*sum(math.sin(X*f[i]+p[i]) for i in range(6))/3; return (X,y+v*3.2,-.05+max(.02,top)*math.sin(min(1,v*1.25)*math.pi/2))
        s.sheet(fn,120,14,sn)
    bank(4.6,.35,.20,1); bank(8.5,.8,.35,2); bank(15,1.5,.6,3,40)
    pm=s.mat('pine','#12382e',.8,tex='snow',col2='#eaf3ff',scale=.55); tr=s.mat('trunk','#2a1a14',.9)
    R=random.Random(4)
    for i,(x,y,h) in enumerate([(-5.2,6.2,6.2),(-3.4,7.6,5.2),(5.0,6.0,6.6),(3.5,8.0,5.0),(-7.4,8.2,7.4),(7.6,8.4,7.6),(-1.6,11.5,5.6),(1.9,12.0,6.2),(-9.8,11,8.4),(10,11.4,8.6),(-4.6,12.6,6.8),(4.9,13,7.2),(0.2,16,6.4),(-6.8,16,8),(7,16.4,8.2),(-2.8,17,7),(3.0,17.2,7.2),(-6.1,3.2,7.6),(6.3,3.0,7.8)]):
        s.pine((x,y,.05 if y<7 else .35),h,h*.26,15,pm,seed=i+1,dense=1.1,trunk=tr)
    for i in range(46):
        x=-30+i*1.3+R.random(); s.pine((x,24+R.random()*5,1.2),7+R.random()*4,1.9,9,pm,seed=60+i%5,key='far%d'%(i%5))
    moon=s.mat('moon','#fff6e0',1,emit=3.4); s.sphere(3.1,(5.8,60,17.0),moon,seg=40)
    st=s.mat('star','#ffffff',1,emit=6)
    for i in range(170): a=R.uniform(-.85,.85); e=R.uniform(.10,.75); d=90; s.sphere(R.uniform(.07,.20),(d*math.sin(a)*math.cos(e),d*math.cos(a)*math.cos(e),d*math.sin(e)),st,seg=6,key='star')
    s.area((5,22,15),(0,3,0),6,5200,'#a8c4ff'); s.area((-7,-6,8),(0,3,1),5,520,'#8fb0f0'); s.area((0,-9,6),(0,4,1),6,360,'#c8d8ff')
    return s
if __name__=='__main__':
    w=sys.argv[1:] or ['a','b','c']; s=build(); g=floor(-20,4.7)
    if 'a' in w: s.shoot('snow_a',(0,-8.6,1.75),(0,2,1.55),40,gloss=g)
    if 'b' in w: s.shoot('snow_b',(-3.2,-5.4,1.15),(.5,2,1.35),38,gloss=g)
    if 'c' in w: s.shoot('snow_c',(2.2,-4.6,1.30),(-.3,1.5,1.20),36,gloss=g)
