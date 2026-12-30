"""the save that never finished: power off mid-save, CONTINUE, step out of the world, open the PACK"""
from route import *
def b_continue(r,dt):
    power_at(r,dt); to_title(r); r.f(0,2); r.tap(ST,2,2)
    until(r,('CONTINUE',),keys=(0,)); r.f(0,6)
    if not cursor(r).startswith('CONTINUE'): raise RuntimeError(r.text())
    press(r,A,lambda:'NEW GAME' not in r.text()); 
    for i in range(1500):
        if r.w('wMapStatus')==2 and r.w('wScriptRunning')==0 and '|' not in r.text(): break
        r.f((0,A)[i&1],1)
    r.f(0,20); return r
def b_out(r):
    for i in range(80):
        r.f(D,1)
        if r.w('wMapGroup')==0xff: break
    for i in range(400):
        r.f(0,1)
        if r.w('wMapStatus')==2 and r.w('wScriptRunning')==0: break
    r.f(0,30); return r
if __name__=='__main__':
    r=get('F_bal_10_4'); dt=18389472;                    # ticks from the start of the second save to the power cut
    b_continue(r,dt+60); print('continue',r.g.frames,'pos',r.w('wXCoord'),r.w('wYCoord'),'map',r.w('wMapGroup'),r.w('wMapNumber'),'time',[r.g.hr(S[k][1]) for k in ('hHours','hMinutes','hSeconds')]); r.shot('/tmp/c1.png'); put(r,'F_cont')
    b_out(r); print('out',r.g.frames,'map',hex(r.w('wMapGroup')),r.w('wMapNumber'),'pos',r.w('wXCoord'),r.w('wYCoord'),'time',[r.g.hr(S[k][1]) for k in ('hHours','hMinutes','hSeconds')]); r.shot('/tmp/c2.png'); put(r,'F_oob')
    open_pack(r); print(r.text()); print('items',r.g.w((1,0xd892),80).hex(' ')); print('balls',r.g.w((1,0xd8d7),40).hex(' ')); put(r,'F_pack'); r.shot('/tmp/c3.png')
