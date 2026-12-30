from steps import *
def until(r,t,n=1500,keys=(A,B)):
    for i in range(n):
        if has(r,*t): return i
        r.f(keys[i%len(keys)],1)
    r.shot('/tmp/fail.png'); raise RuntimeError(f'limit {t}\n'+r.text())
def dial(r,sym,val,key,rest=3):
    n=0
    while r.w(sym)!=val:
        r.f(key,1).f(0,1)
        for _ in range(rest): r.f(0,1)
        n+=1
        if n>200: raise RuntimeError('dial')
    return n
def intro(r, wait=0, hour=23, minute=58, hkey=D, mkey=D):
    to_title(r); r.f(0,4); r.f(U|B|SEL,3)
    until(r,('YES',)); r.f(0,6); r.tap(D,2,3); r.tap(A,2,2); r.f(0,60)
    for i in range(900):                       # back to the title
        st=r.save(); m=A if i&1 else 0; r.g.keys(m)
        if r.g.until([S['TitleScreenMain']],140448)==0: r.load(st); r.f(0,1); break
        r.load(st); r.f(m,1)
    r.f(0,2); r.tap(ST,2,2)
    until(r,('NEW GAME',),keys=(0,)); r.f(0,6); r.f(0,wait)
    r.tap(A,2,2)
    until(r,('Boy',)); r.f(0,6); r.tap(D,2,4); r.tap(A,2,4)
    until(r,("o'clock",'What time')); r.f(0,8)
    n1=dial(r,'wInitHourBuffer',hour,hkey); r.f(0,6); r.tap(A,2,4)
    until(r,('What?','YES')); r.f(0,6); r.tap(A,2,4)
    until(r,('minutes','min.')); r.f(0,8); n2=dial(r,'wInitMinuteBuffer',minute,mkey); r.f(0,6); r.tap(A,2,4)
    until(r,('Whoa','YES')); r.f(0,6); r.tap(A,2,4)
    return n1,n2
def name_clara(r):
    until(r,('NEW NAME',),n=2500); r.f(0,8); r.tap(A,2,4)
    until(r,('YOUR NAME',),keys=(0,)) if False else r.f(0,1)
    for i in range(300):
        if 'DEL' in r.text(): break
        r.f(0,1)
    r.f(0,12)
    #   C        L      A              R               A
    for m in (R,R,A, D,A, U,Lf,Lf,A, D,Lf,A, U,R,A, ST,A): r.tap(m,2,3)
def cursor(r):
    for l in r.text().splitlines():
        if '>' in l: return l.split('>')[1].strip(' |')
    return ''
def pick(r,label,key=D,lim=12):
    for i in range(120):
        if label in r.text() and '>' in r.text(): break
        r.f(0,1)
    for i in range(lim):
        if cursor(r).startswith(label): break
        c=cursor(r); press(r,key,lambda:cursor(r)!=c and cursor(r)!='')
    else: raise RuntimeError('pick '+label+'\n'+r.text())
    press(r,A,lambda:'>'+label not in r.text())
def startmenu(r): press(r,ST,lambda:'SAVE' in r.text() and '>' in r.text(),lim=60)
def trace(r,marks,stop,maxf=600):
    g=r.g; t0=g.ticks; out=[]
    while True:
        k=g.until([S[m] for m in marks],140448*maxf)
        if k<0: break
        out.append((marks[k],round((g.ticks-t0)/140448,3)))
        if marks[k]==stop: break
        g.step()
    return out
def idle(r,lim=600):
    """wait until the overworld accepts input again"""
    n=0
    for i in range(lim):
        ok = r.w('wMapStatus')==2 and r.w('wScriptRunning')==0 and r.w('wPlayerStepFlags')&0x3==0 and '|' not in r.text()
        n = n+1 if ok else 0
        if n>=3: return
        r.f(0,1)
    raise RuntimeError('idle\n'+r.text())
def walk(r,seq):
    for d in seq:
        y,x=r.w('wYCoord'),r.w('wXCoord')
        for i in range(60):
            r.f(d,1)
            if (r.w('wYCoord'),r.w('wXCoord'))!=(y,x): break
        else: raise RuntimeError('blocked at %d,%d'%(y,x))
def save_full(r):
    startmenu(r); pick(r,'SAVE'); until(r,('YES',)); r.f(0,4); r.tap(A,2,4)
SA,EN=0x2009,0x2B83
def sram(r): return r.g.mem('sram')[0].copy()
def close_all(r):
    for i in range(400):
        if r.w('wMapStatus')==2 and r.w('wScriptRunning')==0 and '|' not in r.text(): r.f(0,8); return
        r.f((0,B)[i&1],1)
def power_at(r,ticks):
    """run `ticks` more 8 MHz ticks with nothing held, then flip the power switch"""
    r.g.keys(0); t=r.g.ticks; r.g.run(ticks); r.log.append(['P',int(r.g.ticks-t)]); r.g.power()
def glitch_save(r, wait):
    r.f(0,wait); startmenu(r); pick(r,'SAVE'); until(r,('YES',)); r.f(0,4); r.tap(A,2,4)
    for i in range(300):
        if 'already' in r.text() and 'YES' in r.text(): break
        if 'OK to overwrite' in r.text() and 'YES' in r.text(): break
        r.f((A,B)[i&1] if 'YES' not in r.text() else 0,1)
    r.f(0,6); r.tap(A,2,2)
def balance(r):
    """checksum error if power is lost right after the coordinates are written"""
    st=r.save(); old=sram(r); r.g.keys(0)
    XC=0xa000+0x833+(0xdcb8-0xdca5)
    n=0
    while True:
        r.g.until([S['CopyBytes']],140448*400) if False else None
        r.g.wlog(True,XC,XC); k=r.g.until([S['SavePokemonData']],140448*400); w=r.g.wlog_get(16); r.g.wlog(False)
        break
    t=int(w[-1][0]); r.load(st); base=r.g.ticks
    dt=(t-(base&0xffffffff))&0xffffffff
    r.g.run(dt+60); new=sram(r); r.load(st)
    return int(new[SA:EN].astype(int).sum()-old[SA:EN].astype(int).sum()), dt
def pocket(r,n,lim=12):
    """turn to a pack pocket: 0 items, 1 balls, 2 key items, 3 TM/HM"""
    for i in range(lim):
        c=r.w('wCurPocket')
        if c==n: break
        press(r,R if (n-c)%4<=2 else Lf,lambda:r.w('wCurPocket')!=c)
        for _ in range(60):
            r.f(0,1)
            if cursor(r): break
        r.f(0,4)
def slot(r): return r.w('wMenuScrollPosition')+r.w('wMenuCursorY')-1
# ---- the bag as an editor ----
def inpack(r): return r.w('wCurPocket')
def wait_text(r,*t,lim=200):
    for i in range(lim):
        if has(r,*t): return i
        r.f(0,1)
    r.shot('/tmp/fail.png'); raise RuntimeError('wait '+str(t)+'\n'+r.text())
def open_pack(r):
    startmenu(r); pick(r,'PACK')
    for i in range(300):
        r.f(0,1); t=r.text().splitlines()
        if t[0].startswith('....................') and any('>' in l for l in t[1:12]): break
    r.f(0,4)
def press(r,m,ok,hold=1,lim=40,tries=12):
    """hold a button just until the game reacts, then let go"""
    for t in range(tries):
        for i in range(8):
            r.f(m,1)
            if ok(): r.f(0,1); return
        for i in range(6):
            r.f(0,1)
            if ok(): return
    for i in range(lim):
        r.f(0,1)
        if ok(): return
    r.shot('/tmp/fail.png'); raise RuntimeError('press\n'+r.text())
def scroll(r,target):
    """hold a direction until the cursor reaches the slot (item held for swapping, so nothing is described)"""
    d = D if target>slot(r) else U
    n=0
    while slot(r)!=target:
        r.f(d,1); n+=1
        if n>3000: raise RuntimeError('scroll')
    r.f(0,8)
def carry(r,target,place=True):
    """SELECT here, travel, then SELECT to insert or B to let go"""
    if slot(r)==target: return
    press(r,SEL,lambda:r.w('wSwitchItem')!=0); r.f(0,4)
    scroll(r,target)
    press(r,SEL if place else B,lambda:r.w('wSwitchItem')==0); r.f(0,12)
def travel(r,target): carry(r,target,False)
def set_qty(r,n):
    q=lambda:r.w('wItemQuantityChange'); mx=r.w('wItemQuantity')
    while q()!=n:
        c=q(); d=n-c
        # Up +1, Down -1, Right +10, Left -10, with Down from 1 wrapping to the maximum
        if c==1 and (mx-n)<(n-1): k=D
        elif d>=6 : k=R
        elif d>0: k=U
        elif d<=-6: k=Lf
        else: k=D
        press(r,k,lambda:q()!=c,lim=12)
def toss_menu(r,n):
    press(r,A,lambda:has(r,'TOSS')); r.f(0,4)
    for i in range(8):
        if cursor(r).startswith('TOSS'): break
        c=cursor(r); press(r,D,lambda:cursor(r)!=c,lim=10)
    q0=r.w('wItemQuantityChange')
    press(r,A,lambda:has(r,'many') or has(r,'Throw away'),lim=60); 
    for i in range(60):
        if '×' or True: r.f(0,1)
        if r.w('wItemQuantityChange')==1 and i>8: break
    r.f(0,4); set_qty(r,n)
def toss(r,n):
    toss_menu(r,n); press(r,A,lambda:has(r,'YES'),lim=60); r.f(0,4); press(r,A,lambda:not has(r,'YES'),lim=30)
    for i in range(200):                 # "Threw away ..."
        r.f((0,A)[i&1],1)
        if '>' in ''.join(r.text().splitlines()[1:12]) and 'hrew' not in r.text(): break
    r.f(0,8)
def leave_pack(r):
    """B out of the pack and the start menu"""
    for t in range(6):
        r.f(B,6); r.f(0,2)
        if 'CLARA' in r.text(): break
        ok=False
        for i in range(50):
            r.f(0,1)
            if '>PACK' in r.text(): ok=True; break
        if ok: break
    for i in range(80):
        if '>PACK' in r.text(): break
        r.f(0,1)
    r.f(0,2); press(r,B,lambda:'PACK' not in r.text(),tries=6)
    for i in range(80):
        if r.w('wScriptRunning')==0: break
        r.f(0,1)
    r.f(0,2)
# ---- the letter ----
UP=["ABCDEFGHIJ","KLMNOPQRST","UVWXYZ ,?!","1234567890",["PK","MN","PO","KE","é","♂","♀","¥","…","×"]]
LO=["abcdefghij","klmnopqrst","uvwxyz .-/",["'d","'l","'m","'r","'s","'t","'v","&","(",")"],["“","”","[","]","'",":",";"]]
GRID={}
for pg,rows in ((0,UP),(1,LO)):
    for y,row in enumerate(rows):
        for x,c in enumerate(row): GRID.setdefault(c,(pg,y,x))
CODE={'PK':0xe1,'MN':0xe2,'PO':0x70,'KE':0x71,'é':0xea,'♂':0xef,'♀':0xf5,'¥':0xf0,'…':0x75,'×':0xf1,' ':0x7f,',':0xf4,'?':0xe6,'!':0xe7,
 "'d":0xd0,"'l":0xd1,"'m":0xd2,"'r":0xd3,"'s":0xd4,"'t":0xd5,"'v":0xd6,'&':0xe9,'(':0x9a,')':0x9b,'“':0x72,'”':0x73,'[':0x9e,']':0x9f,"'":0xe0,':':0x9c,';':0x9d,'.':0xe8,'-':0xe3,'/':0xf3}
for i in range(26): CODE[chr(65+i)]=0x80+i; CODE[chr(97+i)]=0xa0+i
for i in range(10): CODE[str(i)]=0xf6+i
INV={v:k for k,v in CODE.items()}
def cur(r):
    p=r.w('wNamingScreenCursorObjectPointer',2); a=p[0]|p[1]<<8
    return r.g.w((0,a+12)), r.g.w((0,a+13))         # VAR1 = column, VAR2 = row
def type_mail(r,line1,code):
    """write a title on the first line and machine code on the second"""
    assert len(line1)==16 and len(code)<=16
    n=0
    for c in list(line1)+[INV[b] for b in code]:
        pg,y,x=GRID[c]
        if r.w('wNamingScreenLetterCase')!=pg: press(r,SEL,lambda:r.w('wNamingScreenLetterCase')==pg); n+=1
        while cur(r)!=(x,y):
            cx,cy=cur(r); dx=(x-cx)%10; dy=(y-cy)%6
            k = (R if dx<=5 else Lf) if dx else (D if dy<=3 else U)
            press(r,k,lambda:cur(r)!=(cx,cy)); n+=1
        l=r.w('wNamingScreenCurNameLength'); press(r,A,lambda:r.w('wNamingScreenCurNameLength')!=l); n+=1
    press(r,ST,lambda:cur(r)==(9,5)); n+=2
    return n
BOOT=bytes.fromhex('97 f6f0 f5 d6f6 d6f1 f5 f6d0 e0a5 d2a4ff')
def fire(r,addr,tries=8):
    """press A on USE, let go the moment the menu reacts, stop when execution reaches addr"""
    g=r.g
    def fr(m):
        t0=g.ticks; g.keys(m); k=g.until([(0,addr)],140448); r.log.append(['T',m,int(g.ticks-t0)]); return k==0
    for t in range(tries):
        hit=False
        for i in range(8):
            if fr(A|D): return True          # A+Down = $81 = add a,c: whatever is held here is executed first
            if '>USE' not in r.text(): hit=True; break
        for i in range(200 if hit else 6):
            if fr(0): return True
            if not hit and '>USE' not in r.text(): hit=True
    return False
GOOD_ID = {(0xd5,0xc0),(0xd5,0xc9),(0xd5,0xd0),(0xd5,0xd9),(0x62,0xe9)}     # push de; ret  /  ld h,d; jp hl
def wipe_and_title(r):
    to_title(r); r.f(0,4); r.f(U|B|SEL,3)
    until(r,('YES',)); r.f(0,6); press(r,D,lambda:'>YES' in r.text()); r.f(0,2); press(r,A,lambda:'YES' not in r.text()); r.f(0,60)
    for i in range(900):
        st=r.save(); m=A if i&1 else 0; r.g.keys(m)
        if r.g.until([S['TitleScreenMain']],140448)==0: r.load(st); r.f(0,1); return
        r.load(st); r.f(m,1)
def to_menu(r):
    for i in range(12):
        r.f(ST,1)
        if r.g.w(S['wJumptableIndex'])!=2 and i>1: break
    r.f(0,1)
    for i in range(300):
        if '>NEW GAME' in r.text(): return
        r.f(0,1)
    raise RuntimeError('menu')
def peek_id(r):
    """press A on NEW GAME, read the ID the game rolls, and rewind"""
    st=r.g.save()
    for i in range(10):
        r.g.frame(A)
        if '>NEW GAME' not in r.text(): break
    r.g.keys(0); k=r.g.until([S['PlayerProfileSetup']],140448*40); t=r.w('wPlayerID',2) if k==0 else None
    r.g.load(st); return (tuple(t) if t else None), i+1
