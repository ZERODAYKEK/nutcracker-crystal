"""edit the corrupted bag: a Pokemon from HM03, a letter, and TM33 as the trigger"""
from route import *
def items(r): return r.g.w((1,0xd892),0x110)
def pair(r,i): return r.g.w((1,0xd893+2*i),2).hex()
def c_bag(r):
    travel(r,4); carry(r,0); print('hp up first',[pair(r,i) for i in range(6)],'count',items(r)[0],'slot',slot(r))
    toss(r,0); print('tossed 0',[pair(r,i) for i in range(6)],'count',items(r)[0],'slot',slot(r))
    for i in range(6): toss(r,255); print('  toss 255 ->',items(r)[0],'slot',slot(r),'frame',r.g.frames)
    put(r,'F_under')
    travel(r,17); print('at',slot(r),pair(r,17)); toss(r,9); print('17 =',pair(r,17)); carry(r,36); print('36 =',pair(r,36),'slot',slot(r)); put(r,'F_tm33')
    travel(r,46); print('46 =',pair(r,46)); toss(r,3); print('46 =',pair(r,46)); carry(r,100); print('100 =',pair(r,100)); put(r,'F_reg')
    travel(r,85); print('85 =',pair(r,85)); carry(r,31); print('31 =',pair(r,31)); travel(r,34); print('34 =',pair(r,34)); toss(r,12); print('34 =',pair(r,34)); put(r,'F_bagdone')
    print('balls',r.g.w((1,0xd8d7),12).hex(' '),'reg',r.g.w((1,0xd95b),2).hex(),'frame',r.g.frames); return r
if __name__=='__main__':
    r=get('F_pack'); c_bag(r); r.shot('/tmp/c4.png')
