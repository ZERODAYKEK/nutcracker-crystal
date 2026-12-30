"""a Pokemon to carry the mail, the letter itself, and the item that delivers it"""
from route import *
def clock(r): return [r.g.hr(S[k][1]) for k in ('hHours','hMinutes','hSeconds')]
def d_mon(r):
    leave_pack(r); 
    for i in range(200):
        if r.w('wScriptRunning')==0: break
        r.f(0,1)
    r.f(SEL,4)
    for i in range(400):
        r.f(0,1)
        if r.w('wPartyCount')==1 and r.w('wScriptRunning')==0 and i>60: break
    while clock(r)[1]!=30: r.f(0,1)
    r.f(0,20); print('party',r.w('wPartyCount'),'clock',clock(r),'bytes d465..',r.g.w((1,0xd465),4).hex(' '),'id',r.w('wPlayerID',2).hex(),'frame',r.g.frames); return r
def d_letter(r):
    open_pack(r); pocket(r,1); print(r.text().splitlines()[1:12]); put(r,'F_balls')
    press(r,A,lambda:'GIVE' in r.text()); r.f(0,4)
    for i in range(6):
        if cursor(r).startswith('GIVE'): break
        c=cursor(r); press(r,D,lambda:cursor(r)!=c)
    press(r,A,lambda:'GIVE' not in r.text())
    for i in range(400):
        r.f(0,1)
        if 'CANCEL' in r.text() and '>' in r.text(): break
    r.f(0,10); press(r,A,lambda:'CANCEL' not in r.text(),tries=6)
    for i in range(600):
        if 'DEL' in r.text() and 'END' in r.text(): break
        r.f((B,A)[i&1],1)
    r.f(0,20); put(r,'F_compose'); f0=r.g.frames; n=type_mail(r,'THE NUTCRACKER  ',BOOT); print('letter presses',n,'frames',r.g.frames-f0); r.shot('/tmp/letter.png')
    press(r,A,lambda:'DEL' not in r.text()); 
    for i in range(400):
        r.f(0,1)
        if '>' in r.text() and 'DEL' not in r.text() and i>20: break
    r.f(0,8); print('after letter',r.text().splitlines()[1:12],'mail',r.g.w((1,0xd002),34).hex(' ')); put(r,'F_mailed'); return r
def d_arm(r):
    travel(r,3); r.f(0,6); print('at slot',slot(r),cursor(r)); press(r,A,lambda:'USE' in r.text()); r.f(0,4)
    for i in range(6):
        if cursor(r).startswith('USE'): break
        c=cursor(r); press(r,D,lambda:cursor(r)!=c)
    print(r.text()); print('bytes d465..',r.g.w((1,0xd465),4).hex(' ')); put(r,'F_armed'); return r
if __name__=='__main__':
    r=get('F_bagdone'); d_mon(r); r.shot('/tmp/d1.png'); put(r,'F_mon'); d_letter(r); d_arm(r); r.shot('/tmp/d2.png'); print('frame',r.g.frames)
