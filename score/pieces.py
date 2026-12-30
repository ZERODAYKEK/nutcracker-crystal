from orch import *
import sys
L=HERE+'/ly/'
def ly(f): return load(L+f+'.midi')
def tune():
    P=Piece('00_tuning',4,60,.3,1.2); n=lambda t,d,p:N(t,d,p,'x')
    P.add('ob',[n(0,9.4,69)],62,swell=True)
    P.add('vn1',[n(2.2,7,69),n(3.1,1.6,76),n(4.9,1.3,62),n(5.0,1.3,69),n(6.4,2.4,76),n(6.5,2.2,69)],46,'slow',swell=True); P.add('vn2',[n(2.6,2.2,69),n(4.6,2,62),n(6.3,3,55),n(6.4,3,62)],42,'slow')
    P.add('va',[n(2.9,2,69),n(4.4,1.7,62),n(5.6,1.8,55),n(6.9,2.6,48),n(7,2.6,55)],44,'slow'); P.add('vc',[n(3.2,2.2,57),n(5,1.8,50),n(6.2,1.6,43),n(7.2,2.4,36),n(7.3,2.4,43)],46,'slow'); P.add('cb',[n(3.8,2,45),n(5.8,1.8,38),n(7.4,2.2,28)],44,'slow')
    P.add('cl',[n(1.4,5,69),n(6.8,.25,74),n(7.05,.25,76),n(7.3,.25,77),n(7.55,.9,79)],44); P.add('fl',[n(1.8,4.2,81),n(7.6,.2,86),n(7.8,.2,88),n(8.0,.7,90)],44); P.add('bn',[n(2.4,4,57)],42); P.add('hn',[n(3.4,3.6,57),n(7.4,1.4,53)],44)
    P.hit('timp',45,[4.4,4.6,4.8,5.0,5.2],26,.3); return P
def overture():
    P=Piece('01_overture',2,138); s=ly('overture'); R,Lh=hand(s,'RH'),hand(s,'LH')
    def b(ns,a,c): return bars(ns,a,c,2,a)
    for o,k in ((0,0),(89,1)):
        f=lambda ns,a,c: b(ns,a+o,c+o)
        P.mark(1+o,'A'+str(k)); P.mark(45+o,'B'+str(k))
        # strings alone, pianissimo, no cellos or basses: the original's toy-orchestra colour
        P.add('vn1',top(f(R,1,8)),58,st=.6); P.add('vn2',rest(f(R,1,8)),48,st=.6); P.add('va',f(Lh,1,8),50,st=.6)
        P.add('vn1',f(R,9,16),62,st=.72); P.add('va',f(Lh,9,16),54,st=.7); P.add('fl',top(f(R,13,16)),50,st=.6); P.add('cl',bot(f(R,13,16)),46,st=.6)
        P.add('vn1',f(R,17,24),56,st=.7); P.add('va',f(Lh,17,24),56,'pizz')
        P.add('cl',f(R,25,28),58,st=.8); P.add('ob',[n for n in f(R,25,28) if n.p<89],54,st=.8); P.add('vn1',[n for n in f(R,24,28) if n.p==77],50,st=.6); P.add('hn',rng(f(Lh,25,28),50),48,swell=True); P.add('bn',f(Lh,25,28),50)
        P.add('vn1',f(R,29,32),(58,84),st=.75); P.add('fl',top(f(R,29,32)),(54,80),st=.7); P.add('cl',f(Lh,29,32),(52,78)); P.add('va',f(Lh,29,32),(50,76)); P.add('bn',bot(f(Lh,29,32)),(50,78),oct=-1)
        x=f(R,33,40); P.add('vn1',x,82,st=.72); P.add('fl',x,76,st=.7); P.add('picc',top(between(x,(36+o)*2,(40+o)*2)),60,st=.6); P.add('vn2',x,70,oct=-1,st=.72)
        y=f(Lh,33,40); P.add('va',y,76,st=.8); P.add('cl',y,68,st=.8); P.add('ob',top(y),62,st=.8); P.add('bn',y,66,oct=-1,st=.8); P.add('hn',longs(y,.9),62)
        P.hit('perc',81,[(q+o)*2+z for q in range(32,40) for z in (0,1)],46)
        x=f(R,41,44); P.add('ob',longs(x,1.5),70,swell=True); P.add('hn',longs(x,1.5),64,oct=-1,swell=True); P.add('cl',shorts(x,1.5),66,st=.8); P.add('vn2',shorts(x,1.5),62,st=.8); P.add('va',f(Lh,41,44),64,st=.8); P.add('bn',f(Lh,41,44),60,st=.8)
        # second subject: singing violins over plucked strings
        P.add('vn1',f(R,45,48),66,'slow',swell=True); P.add('va',f(Lh,45,52),52,'pizz'); P.add('harp',f(Lh,45,52),40); P.add('fl',f(R,49,54),60,st=.95,swell=True); P.add('cl',f(R,49,54),46,oct=-1 if not k else 0,st=.95,swell=True); P.add('va',f(Lh,53,54),54,'pizz')
        P.add('ob',top(f(R,55,56)),66,swell=True); P.add('cl',rest(f(R,55,56)),60); P.add('cl2',f(Lh,55,56),60,st=.95); P.add('bn',f(Lh,55,56),50)
        x=f(R,57,60); P.add('vn1',top(x),74,'slow',swell=True); P.add('vn2',top(x),66,'slow',oct=-1,swell=True); P.add('fl',rest(x),50,st=.7); P.add('ob',rest(x),44,st=.7); P.add('va',f(Lh,57,72),58,'pizz'); P.add('harp',f(Lh,57,72),42)
        x=f(R,61,68); P.add('fl',top(x),68,st=.95,swell=True); P.add('ob',bot(x),58,st=.95,swell=True); P.add('vn1',x,(56,72),st=.95)
        x=f(R,69,72); P.add('vn1',x,76,st=.8); P.add('fl',x,70,st=.8); P.add('cl',x,60,oct=-1,st=.8)
        x=f(R,73,76); P.add('fl',top(x),(50,84),st=.9); P.add('vn1',top(x),(46,84),st=.9); P.add('ob',rest(x),(46,76),st=.7); P.add('cl',f(Lh,73,76),(48,78),st=.7); P.add('va',f(Lh,73,76),(48,80),'trem'); P.add('bn',bot(f(Lh,73,76)),(46,76),oct=-1)
        x=f(R,77,89); y=f(Lh,77,89)
        P.add('vn1',x,88,st=.75); P.add('vn2',x,78,oct=-1,st=.75); P.add('fl',x,82,st=.75); P.add('picc',top(x),66,st=.7); P.add('ob',rng(x,60,91),72,st=.75); P.add('va',y,84,st=.75); P.add('cl',y,76,st=.75); P.add('hn',y,72,st=.75); P.add('bn',y,76,oct=-1,st=.75)
        P.hit('perc',81,[(q+o)*2+z for q in range(76,89) for z in (0,.5,1)],56)
    P.ramp(174,179,138,126); return P
MARCH=None
def march():
    P=Piece('02_march',4,148); m=load(ASSET%'March_of_the_Toy_Soldiers',['R','L']); t=ly('marchtrio'); [setattr(n,'h',n.h[0]) for n in t]
    s=bars(m,1,40,4,1)+bars(t,1,8,4,41)+bars(m,1,40,4,49); R,Lh=hand(s,'R'),hand(s,'L'); b=lambda ns,a,c:bars(ns,a,c,4,a)
    for o,k in ((0,0),(48,1)):
        for a in (1,9,25,33):
            x,y=b(R,a+o,a+3+o),b(Lh,a+o,a+3+o); P.mark(a+o,'fanfare')
            x=[n for n in x if n.p>=71]
            P.add('tp',top(x),72+6*k,st=.62); P.add('tp2',rest(x),66+6*k,st=.62); P.add('hn',y,72+6*k,st=.7); P.add('cl',x,66+4*k,st=.62); P.add('tb',y,60+6*k,oct=-1,st=.6); P.add('bn',y,60,oct=-1,st=.6); P.add('cl2',y,60,st=.62)
            if k:                                  # second time the strings chatter underneath
                for bar in range(a+o,a+o+4):
                    for q in range(16):
                        beat=(bar-1)*4+q/4; c=[n for n in y if n.t<=beat+1e-6 and n.t>beat-2.1]; ps=sorted({n.p for n in c})
                        if ps: P.add('vn2',[N(beat,.2,ps[q%len(ps)]+(12 if q%4==2 else 0),'x')],50,st=1); P.add('va',[N(beat,.2,ps[(q+1)%len(ps)]-(12 if q%2 else 0),'x')],48)
        for a in (5,13,29,37):
            x,y=b(R,a+o,a+3+o),b(Lh,a+o,a+3+o); P.mark(a+o,'strings'); v=(66+8*k,86+6*k)
            pick=[n for n in b(R,a-1+o,a-1+o) if n.p<70 and n.t%4>3]
            P.add('vn1',top(x)+pick,v,st=.8); P.add('vn2',top(x)+pick,(v[0]-8,v[1]-8),oct=-1 if k else 0,st=.8); P.add('vc',y,(66,84),'pizz'); P.add('cb',y,(66,84),'pizz',oct=-1 if min(n.p for n in y)>40 else 0); P.add('bn',y,(48,66),st=.5)
            if k: P.add('fl',top(x),(60,80),oct=1,st=.7); P.add('ob',top(x),(54,74),st=.7)
            last=[n for n in x if n.t>=(a+2+o)*4+2-1e-6]; P.add('tp',[n for n in last if n.p>=69],84,st=.5); P.add('hn',[n for n in last],76,st=.5,oct=-1); P.add('tb',[n for n in y if n.t>=(a+2+o)*4+2-1e-6],78,st=.5)
            if a in (5,13,29): P.hit('perc',57,[(a+2+o)*4+3],58,1.2); 
            z=(a+2+o)*4+3; P.add('fl',[N(z-.36+.09*i,.1,86+i*(2 if i<2 else 1),'x') for i in range(4)] if a!=37 else [],72)
        x,y=b(R,17+o,24+o),b(Lh,17+o,24+o); P.mark(17+o,'middle')
        P.add('cl',rng(x,0,76),68,st=.6); P.add('ob',rng(x,66,84),62,st=.6); P.add('fl',rng(x,71),66,st=.6); P.add('hn',rng(x,55,69),56,st=.6); P.add('bn',rng(y,40),66,st=.55); P.add('va',rng(y,48),58,'pizz'); P.add('vc',y,64,'pizz'); P.add('cb',bot(y),62,'pizz',oct=-1); P.add('vn1',top(b(R,22+o,24+o)),(66,80),st=.6)
    x,y=b(R,41,48),b(Lh,41,48); P.mark(41,'trio')
    P.add('fl',top(x),74,st=.6); P.add('fl2',top(x),66,st=.6); P.add('vn1',x,64,st=.55); P.add('picc',top(b(R,45,48)),50,st=.5); P.add('cl',longs(y,.9),64,swell=True); P.add('bn',shorts(y,.9),56,st=.6); P.add('va',shorts(y,.9),60,'pizz'); P.add('vc',bot(y),56,'pizz')
    P.hit('timp',43,[(88-1)*4+3],88,.8); P.hit('timp',50,[(88-1)*4+2],80,.5); P.hit('perc',57,[(88-1)*4+3],74,1.4); P.ramp(87,89,148,126); return P
def midnight():
    """original bridge: the clock strikes twelve while the tree grows -- harp and tremolo climbing"""
    P=Piece('03_midnight',4,72,.6,1.0); n=lambda t,d,p:N(t,d,p,'x')
    for i in range(12): P.add('bells',[n(i*2,3.2,58)],64+(i%3==0)*8)
    seq=[(40,(52,55,59)),(41,(53,56,60)),(42,(54,57,61)),(43,(55,58,62)),(44,(56,59,63)),(45,(57,60,64)),(46,(58,61,65)),(47,(59,63,66))]
    for i,(b0,c) in enumerate(seq):
        t=i*3; v=36+i*6; P.add('cb',[n(t,3.05,b0-12)],v+6,'trem'); P.add('vc',[n(t,3.05,b0)],v,'trem'); P.add('va',[n(t,3.05,c[0]+12),n(t,3.05,c[1])],v,'trem'); P.add('vn2',[n(t,3.05,c[2]+12)],v,'trem'); P.add('vn1',[n(t,3.05,c[0]+24)],v,'trem'); P.add('cl',[n(t+1,2,c[1]+12)],v-6,swell=True)
        P.add('harp',[n(t+j*.125,1.5,p) for j,p in enumerate([x+12*o for o in range(0,3) for x in c]+[c[0]+36]) ],v+22)
    P.add('cel',[n(i*.5+.25,.8,p) for i,p in enumerate([88,95,91,100,89,96,92,101]*6)],40); P.hit('timp',35,[21+i*.125 for i in range(24)],52,.2); return P
def pdd():
    P=Piece('04_snow',4,58,.3,2.6); s=load(HERE+'/pdd/all.midi'); names={n.h for n in s}; M=dict(flute1='fl',flute2='fl2',piccolo='picc',oboes='ob',ehorn='eh',clar1='cl',clar2='cl2',bclar='bcl',bassoon='bn',horn1='hn',horn2='hn2',trumpet='tp',ttbn='tb',tuba='tu',timp='timp')
    V=dict(fl=74,fl2=68,picc=62,ob=68,eh=68,cl=68,cl2=64,bcl=64,bn=66,hn=68,hn2=64,tp=70,tb=70,tu=72,timp=78)
    for h,i in M.items():
        for n in hand(s,h): P.ev.append([n.t,n.d*.97,n.p-(2 if h in('clar1','clar2') and False else 0),V[i]*(.55+.55*n.v/90),i,None,i in WINDX and n.d>.4]); P.endbeat=max(P.endbeat,n.t+n.d)
    for h in ('up','down','harp2u','harp2d'):
        for n in hand(s,h): P.ev.append([n.t,max(n.d,.9),n.p,58*(.6+.5*n.v/90),'harp',None,False])
    for h,i,v in (('vln1','vn1',84),('vln2','vn2',76),('viola','va',76),('cello','vc',92),('bass','cb',78)):
        for n in hand(s,h): P.ev.append([n.t,n.d,n.p-(12 if i=='cb' else 0),v*(.55+.55*n.v/90),i,'slow' if n.d>.3 else 'fast',True])
    for b in (1,3,18,34,41,51,59,67): P.mark(b,'phrase')
    P.ramp(1,3,54,58); P.tempo(3,58); P.ramp(32,34,60,56); P.tempo(34,62); P.ramp(41,50,62,68); P.ramp(50,51,66,56); P.tempo(51,56); P.ramp(70,75,58,46); return P
def sweets():
    """original interlude: the curtain rises on the second act"""
    P=Piece('04b_sweets',4,69,.4,2.4); n=lambda t,d,p:N(t,d,p,'x')
    ch=[((36,55,60,64,67),(72,76,79,84)),((44,56,60,63,68),(72,75,80,84)),((41,53,60,65,69),(72,77,81,84)),((43,55,59,65,71),(74,77,79,83)),((45,57,60,64,69),(72,76,81,84)),((43,53,59,62,67),(71,74,77,79)),((36,55,60,64,72),(76,79,84,88))]; L=[4,4,4,2,2,4,4]; t=0
    for i,(lo,hi) in enumerate(ch):
        d=L[i]; v=48+i*4; P.add('cb',[n(t,d*.98,lo[0]-(12 if lo[0]>40 else 0))],v,'slow'); P.add('vc',[n(t,d*.98,lo[0]),n(t,d*.98,lo[1])],v,'slow',swell=True); P.add('va',[n(t,d*.98,p) for p in lo[2:4]],v-4,'slow',swell=True); P.add('vn2',[n(t,d*.98,lo[4]),n(t,d*.98,hi[0])],v-2,'trem'); P.add('hn',[n(t,d*.95,p) for p in lo[2:4]],v-8,swell=True); P.add('fl',[n(t+d*.5,d*.45,hi[2])],v-6,swell=True)
        arp=[p+12*o for o in (-1,0,1) for p in hi]; k=int(d*4); P.add('harp',[n(t+j*.25,1.2,arp[j%len(arp)] if (j//len(arp))%2==0 else arp[::-1][j%len(arp)]) for j in range(k)],v+16); P.add('cel',[n(t+j*.5+.25,.8,(hi[(j*3+1)%4]+12)) for j in range(d*2)],v+6); t+=d
    mel=[(0,1.5,79),(1.5,.5,81),(2,2,79),(4,1.5,84),(5.5,.5,82),(6,2,80),(8,1,81),(9,1,84),(10,1.5,89),(11.5,.5,88),(12,2,86),(14,2,84),(16,1,83),(17,1,86),(18,2,91),(20,4,88)]
    P.add('vn1',[n(*m) for m in mel],(62,92),'slow',swell=True); P.add('ob',[n(a,b,c-12) for a,b,c in mel[:8]],50,swell=True); P.add('cl',[n(a,b,c-12) for a,b,c in mel[8:]],56,swell=True); P.hit('timp',43,[16+i*.125 for i in range(31)],58,.15); P.hit('timp',36,[20],88,1.); P.hit('perc',57,[20],56,1.5); P.add('glock',[n(20,.5,91),n(20.5,.5,96)],54); P.mark(1,'arrive'); P.mark(5,'greet'); P.ramp(5,6,69,60); P.tempo(6,60); return P
def coffee():
    P=Piece('05_coffee',1.5,60*.62,.4,2.4); s=ly('arab'); R,Lh,So=hand(s,'RH'),hand(s,'LH'),hand(s,'SOLO'); b=lambda ns,a,c:bars(ns,a,c,1.5,a)
    P.bpm=54; P.tm=[(0,54)]
    P.add('va',upper(Lh)+[n for g in groups(Lh) if len(g)==1 for n in g],40,'slow',st=.8); P.add('vc',Lh,44,'slow',st=.85); P.add('cb',bot(b(Lh,1,102)),36,'slow',oct=0,st=.8)
    P.hit('perc',54,[i*1.5 for i in range(4,100)],24); P.hit('perc',54,[i*1.5+.75 for i in range(4,100,2)],16)
    for a,c in ((5,13),(33,41),(61,68)): x=b(R,a,c); P.mark(a,'winds'); P.add('cl',top(x),56,swell=True); P.add('eh',nth(x,-2),54,swell=True); P.add('bcl',[g[0] for g in groups(x) if len(g)>2],52,swell=True)
    for a,c in ((14,21),(22,32),(42,49),(50,60),(70,77),(78,85)):
        x=b(R,a,c); P.mark(a,'violins'); P.add('vn1',top(x),62,'slow',swell=True); P.add('vn2',rest(x),54,'slow',swell=True)
        if a in (42,50): P.add('cl',top(x),44,swell=True)
    P.mark(69,'oboe'); P.add('ob',b(So,69,74),66,swell=True); P.add('bn',b(So,78,82),66,swell=True); P.add('cl',b(So,69,74),40,oct=-1,swell=True)
    x=b(R,86,102); P.mark(86,'farewell'); P.add('bn',[n for g in groups(x) if len(g)==1 for n in g],54,swell=True); P.add('cl',[n for g in groups(x) if len(g)>1 for n in g[2:]],(50,34),swell=True); P.add('va',[n for g in groups(x) if len(g)>1 for n in g[:2]],(46,30),'slow',swell=True)
    P.ramp(95,103,54,42); return P
def tea():
    P=Piece('06_tea',4,116,.3,1.6); s=ly('china'); R,Lh=hand(s,'RH'),hand(s,'LH'); b=lambda ns,a,c:bars(ns,a,c,4,a)
    P.add('bn',upper(b(Lh,1,18))+[n for g in groups(b(Lh,1,18)) if len(g)==1 for n in g],64,st=.5); P.add('bn2',bot(b(Lh,1,18)),58,st=.5); P.add('cb',bot(b(Lh,1,18)),66,'pizz'); P.add('vc',upper(b(Lh,1,18)),60,'pizz')
    P.add('cl',b(Lh,19,32),(52,78),oct=1,st=.9); P.add('cl2',b(Lh,19,32),(52,78),st=.9); P.add('cb',[n for n in b(Lh,19,32) if n.t%1<1e-3],70,'pizz',oct=-1); P.add('vc',[n for n in b(Lh,19,32) if n.t%1<1e-3],66,'pizz')
    fl=[n for a,c in ((2,4),(7,8),(11,12),(15,16),(19,20),(23,24)) for n in b(R,a,c)]+[n for a in (6,10,14,18,22) for n in b(R,a,a) if n.t%4>=2.9]
    pz=[n for a in (5,6,9,10,13,14,17,18,21,22,25,26) for n in b(R,a,a) if n.t%4<2.6 or a in (5,9,13,17,21,25,26)]
    tr=[n for n in fl if n.d>=1.9 and n.p==89]; fl=[n for n in fl if n not in tr]
    for n in tr: fl+= [N(n.t+i*.125,.13,89+2*(i%2),'R') for i in range(14)]+[N(n.t+1.75,.12,88,'R'),N(n.t+1.875,.12,89,'R')]
    P.add('fl',fl,86,st=.95); P.add('picc',fl,66,st=.9); P.add('vn1',pz,82,'pizz'); P.add('vn2',[n for n in pz if n.p<80],72,'pizz'); P.add('va',[n for n in pz if n.p<72],70,'pizz')
    x=b(R,27,32); P.add('fl',x,(80,96),st=.7); P.add('picc',x,(62,80),st=.7); P.add('ob',[n for n in x if n.t%1<1e-3],(56,78),st=.6); P.add('vn1',[n for n in x if n.t%1<1e-3],(74,96),'pizz'); P.add('hn',[n for n in b(Lh,29,32) if n.t%2<1e-3],(56,80),oct=1,st=1.5)
    P.hit('perc',81,[(q-1)*4+z for q in range(19,33) for z in (0,1,2,3)][:-1],44); P.add('glock',[n for n in x if n.t%1<1e-3],(46,64)); P.hit('timp',46,[31*4+3],90,.6)
    for a in (3,7,11,15,19,23,27): P.mark(a,'flutes')
    P.ramp(30,33,116,126); return P
def trepak():
    P=Piece('07_trepak',2,164,.25,1.8); s=ly('trepak'); R,Lh=hand(s,'RH'),hand(s,'LH'); b=lambda ns,a,c:bars(ns,a,c,2,a)
    def tutti(a,c,v,full):
        x,y=b(R,a,c),b(Lh,a,c); sf=[n for n in x if n.t%4<1e-3 and len([m for m in x if abs(m.t-n.t)<1e-3])>=2]
        P.add('vn1',top(x),v,st=.62); P.add('vn2',rest(x) or x,v-8,st=.62); P.add('va',rng(y,48),v-6,st=.62); P.add('vc',y,v-2,st=.62); P.add('cb',bot(y),v-2,st=.62,oct=0); P.add('bn',rng(y,36),v-12,st=.6)
        P.add('fl',top(x),v-(4 if full else 16),st=.6,oct=0); P.add('ob',rng(x,60,90),v-12,st=.6); P.add('cl',rng(x,54,86),v-12,st=.6,oct=0)
        if full: P.add('picc',top(x),v-18,st=.6); P.add('hn',[n for n in y if n.p>=50 or n.t%1<1e-3],v-10,st=.7); P.add('tp',[n for n in x if n.t%1<1e-3 and n.p<=86],v-14,st=.55)
    tutti(1,8,82,False); tutti(9,16,84,False); tutti(17,24,90,True); tutti(25,32,96,True)
    for a in range(1,33,8):
        P.mark(a,'theme'); P.hit('perc',54,[(a-1)*2,(a+1)*2],96); P.hit('timp',43,[(a-1)*2,(a+1)*2],84,.4)
        P.hit('perc',54,[(q-1)*2+z for q in range(a,a+8) for z in (0,.5,1,1.5)],48 if a<17 else 62)
    x,y=b(R,33,48),b(Lh,33,48); P.mark(33,'basses'); P.mark(41,'basses')
    P.add('vc',y,(80,96),st=.85); P.add('cb',y,(82,96),st=.85); P.add('bn',y,(74,90),st=.8); P.add('tb',b(Lh,37,40)+b(Lh,41,48),(66,86),st=.8); P.add('tu',b(Lh,41,48),(66,84),st=.8)
    hi=[n for n in x if n.t%1>.4]; lo=[n for n in x if n.t%1<.4]; P.add('vn1',top(hi),(64,84),st=.5); P.add('vn2',rest(hi),(60,80),st=.5); P.add('fl',top(hi),(56,80),st=.5); P.add('cl',rest(hi),(54,76),st=.5); P.add('hn',lo,(58,78),st=.8); P.add('va',lo,(56,76),st=.8)
    P.hit('perc',54,[(q-1)*2+z for q in range(33,49) for z in (.5,1.5)],40)
    x,y=b(R,49,56),b(Lh,49,56); P.mark(49,'crash'); P.add('vn1',x,92,st=.6); P.add('vn2',x,84,st=.6); P.add('fl',top(x),84,st=.6); P.add('ob',x,76,st=.6); P.add('cl',x,76,st=.6); P.add('tp',[n for n in x if n.p>=69 and n.d>.3],86,st=.5); P.add('hn',[n for n in x if n.d>.3],82,oct=-1,st=.5); P.add('tb',y,86,st=.6); P.add('tu',bot(y),84,st=.6); P.add('vc',y,90,st=.7); P.add('cb',bot(y),90,st=.7); P.add('bn',y,78,st=.6)
    P.hit('timp',50,[(q-1)*2+z for q in range(49,57) for z in (1.5,)],96,.3); P.hit('perc',57,[48*2,50*2,52*2,53*2,54*2,55*2],70,1)
    P.mark(57,'theme'); tutti(57,60,100,True); P.mark(61,'coda'); tutti(61,80,102,True)
    x=b(Lh,61,80); P.add('tb',[n for n in x if n.t%1<1e-3],(80,100),st=.8); P.add('hn2',[n for n in x if n.t%1<1e-3],(80,98),st=.9); P.add('tp2',[n for n in b(R,69,80) if n.t%1<1e-3 and n.p<=86],(74,92),st=.5)
    P.hit('perc',54,[(q-1)*2+z for q in range(57,81) for z in (0,.5,1,1.5)][:-1],76); P.hit('perc',57,[(q-1)*2 for q in (57,69,71,73,75,77,79,80)],72,1); P.hit('timp',43,[(q-1)*2+z for q in range(69,80) for z in (0,1)]+[79*2,79*2+.5,79*2+1],94,.35)
    P.ramp(61,73,166,192); P.tempo(73,196); P.ramp(80,81,196,176); return P
def marzipan():
    P=Piece('08_marzipan',4,140,.4,2.0); m=load(ASSET%'Dance_of_the_Reed_Flutes',['R','L']); tri=[]
    F={'f':66,'g':68,'a':69,'b':71,'c':73,'d':74,'e':65}; F1=[[66],[66],[66],[65,68],[66,69],[66,69],[66,69],[68,71]]; F2=[[69,73]]*3+[[71,74]]+[[69,73]]*3+[[68,71]]; F3=[[66,69]]*3+[[68,71]]+[[66,69]]*3+[[65,68]]; F4=[[66]]*3+[[65,68]]+[[66]]*3+[[65,68]]
    turn=[[66],[66],[66],[65,68],[66],[66,69],[69,73],[68,77]]; up=[[69,78]]*3+[[77,80]]+[[78,81]]*3+[[80,83]]; o=lambda B:[[p+12 for p in c] for c in B]
    for i,B in enumerate([F1,F2,F3,F4,F1,F2,F3,turn,up,o(F2),o(F3),o(F4),o(F1),o(F2),o(F3),o(F4)]):
        for k,c in enumerate(B): tri+=[N(i*4+k*.5,.5,p,'R') for p in c]
        for z in (0,2): tri+=[N(i*4+z,1.5,p,'L') for p in (54,57,61)]+[N(i*4+z+1.5,.5,49,'L')]
    s=bars(m,1,42,4,1)+bars(tri,1,16,4,43)+bars(m,25,42,4,59); R,Lh=hand(s,'R'),hand(s,'L'); b=lambda ns,a,c:bars(ns,a,c,4,a)
    for a,c in ((1,18),(27,42),(61,76)):
        x,y=b(R,a,c),b(Lh,a,c); P.mark(a,'flutes'); P.add('fl',top(x),80,st=.6); P.add('fl2',rest(x),74,st=.6); P.add('fl2',[n for g in groups(x) if len(g)>2 for n in g[:-2]],60,st=.6)
        P.add('vc',upper(y)+[n for n in y if n.p>=45],62,'pizz'); P.add('cb',bot(y),64,'pizz',oct=0 if min(n.p for n in y)<36 else -1); P.add('va',[n for n in y if n.p>=50],50,'pizz')
    for a,c in ((19,26),(59,60)):
        x,y=b(R,a,c),b(Lh,a,c); P.mark(a,'english horn'); P.add('fl',top(x),62,st=.6); P.add('fl2',rest(x),54,st=.8); P.add('eh',longs(y,.8),74,swell=True); P.add('cl',shorts(y,.8),66,st=.95); P.add('vn1',[n for n in b(R,max(a,25),c)],56,st=.8); P.add('va',[n for n in y if n.d<.8],52,'pizz')
    x,y=b(R,43,58),b(Lh,43,58); P.mark(43,'trumpets'); P.add('tp',top(b(R,43,50)),66,st=.55); P.add('tp2',rest(b(R,43,50)),60,st=.55); P.add('cl',b(R,43,50),50,st=.55); P.add('fl',top(b(R,51,58)),70,st=.55); P.add('vn1',b(R,51,58),68,st=.55); P.add('ob',b(R,51,58),54,st=.55)
    P.add('tb',[n for n in y if n.p>50],54,st=.8); P.add('hn',[n for n in y if n.p>50],56,st=.8); P.add('tu',[n for n in y if n.p<50],60,oct=-1); P.add('vc',y,58,st=.8); P.add('cb',[n for n in y if n.p<50],62,oct=-1); P.hit('timp',42,[q*4+z for q in range(42,58) for z in (0,2)],50,.4); P.hit('timp',37,[q*4+z+1.5 for q in range(42,58) for z in (0,2)],44,.3); P.hit('perc',57,[42*4,50*4],34,1)
    P.tempo(43,146); P.tempo(59,136); P.tempo(61,140); P.ramp(74,77,140,112); return P
def waltz():
    P=Piece('09_flowers',3,186,.4,2.8); m=load(ASSET%'Waltz_of_the_Flowers',['R','L']); w=ly('waltzbits'); [setattr(n,'h',n.h[0]) for n in w]
    # harp cadenza on the dominant, after the introduction
    cad=[]; A7=[45,49,52,55]; asc=[p+12*o for o in range(0,5) for p in A7]
    path=[6,7,9,8,10,11,9,11,13,12,14,12,15,13,16,14,17,15,16,14,13,11,12,10,9,7,8,6,5,4]
    for i,k in enumerate(path):
        for j in range(4): cad.append(N(i+j*.25,1.2,asc[min(k+3-j,19)],'R')); cad.append(N(i+j*.25,1.2,asc[max(0,k-5+j)],'L'))
    for j in range(24): cad.append(N(30+j*.125,1.6,asc[min(j,19)] if j<20 else asc[19]+[0,4,7,10][j-20],'R'))
    for i,c in enumerate(((57,61,64,67),(57,61,64,67),(55,59,61,64),(52,57,61,64))): cad+= [N(34+i*2+k*.04,2.2,p,'R') for k,p in enumerate(c)]
    segs=[('intro',bars(m,1,16,3)),('cadenza',cad),('A1',bars(m,18,85,3)),('A2',bars(m,86,147,3)),('T',bars(w,1,101-10,3)),('RT',None),('A3',bars(m,18,85,3)),('CODA',None)]
    s=[]; at={}; cur=1
    def put(name,ns,n,first=1):
        nonlocal cur; at[name]=cur; s.extend([x.copy(t=x.t+(cur-1)*3) for x in ns]); cur+=n
    z=lambda ns,a,c:[n.copy(t=n.t-(a-1)*3) for n in bars(ns,a,c,3)]
    put('intro',z(m,1,16),16); put('cadenza',cad,14); put('A1',z(m,18,85),68); put('A2',z(m,102,147),46)
    # waltzbits: 1 pickup, 2-9 TA,10-15 TB,16-17,18-25 TA,26-31 TB, con anima 32-63, 64-75 trio again, 76-85 retransition, 86-161 coda
    put('T1',z(w,1,31),31); put('ANIMA',z(w,32,63),32); put('T2',z(w,64,75),12); put('RT',z(w,76,85),10); put('A3',z(m,18,84),67); put('CODA',z(w,86,161),76)
    P.forms=at; R,Lh=hand(s,'R'),hand(s,'L'); b=lambda ns,a,c:bars(ns,a,c,3,a)
    a=at['intro']; x,y=b(R,a,a+15),b(Lh,a,a+15); harp=[n for g in groups(x) if len(g)==1 for n in g]; ch=[n for g in groups(x) if len(g)>1 for n in g]
    P.mark(a,'intro'); P.add('ob',top(ch),60,swell=True); P.add('cl',nth(ch,-2),56,swell=True); P.add('hn',nth(ch,-3),54,swell=True); P.add('bn',y,54,swell=True); P.add('fl',top(ch),46,swell=True); P.add('harp',harp,72,d=1.4)
    P.mark(at['cadenza'],'cadenza'); q=b(R,at['cadenza'],at['cadenza']+13)+b(Lh,at['cadenza'],at['cadenza']+13); P.add('harp',q,(58,84))
    def oom(a,c,v,harp=False):
        y=b(Lh,a,c); bass=[n for n in y if n.t%3<1e-3]; ch=[n for n in y if n.t%3>.4]; P.add('cb',bot(bass),v+4,'pizz',oct=-1 if min([n.p for n in bass] or [40])>=38 else 0); P.add('vc',bot(bass),v,'pizz'); P.add('va',ch,v-10,st=.5); P.add('vn2',top(ch),v-12,st=.5); P.add('bn',bot(bass),v-14,st=.7)
        if harp: P.add('harp',ch,v-12)
    def A(o,n,v,tag):                              # horns, answered by the clarinet
        x=b(R,o,o+n-1); P.mark(o,'horns'); hs=[g for g in groups(x) if len(g)>=2]; P.add('hn',[n for g in hs for n in g[-1:]],v,swell=True); P.add('hn2',[n for g in hs for n in g[:-1]],v-6,swell=True)
        an=[n for g in groups(x) if len(g)==1 for n in g]; P.add('cl',an,v-8,swell=True,st=1.0); oom(o,o+n-1,v-6)
        return an
    def Bt(o,n,v,big=False):                       # the great string tune
        x=b(R,o,o+n-1); P.mark(o,'strings'); tr=[g for g in groups(x) if len(g)>=2]
        fig={k for k in range(o,o+n) if any(abs(nn.t-((k-1)*3+1/3))<.05 for nn in x)}
        tune=[n for n in x if int(n.t//3)+1 not in fig]; orn=[n for n in x if int(n.t//3)+1 in fig]
        P.add('vn1',top(tune),v,'slow',swell=True); P.add('vn2',top(tune),v-6,'slow',oct=-1,swell=True); P.add('va',rest(tune),v-16,'slow',swell=True); P.add('fl',top(orn),v-4,st=.8); P.add('ob',rest(orn),v-14,st=.8); P.add('cl',top(orn),v-14,oct=-1,st=.8); P.add('vn1',top(orn),v-12,st=.7); oom(o,o+n-1,v-6,True)
        if big: P.add('fl',top(tune),v-10,swell=True); P.add('hn',rest(tune),v-14,swell=True); P.add('tb',[n for n in b(Lh,o,o+n-1) if n.t%3<1e-3],v-22,st=2)
    o=at['A1']; A(o,20,66,''); A(o+20,16,68,''); Bt(o+36,32,80)
    o=at['A2']; an=A(o,16,70,''); P.add('fl',an,58,oct=1); Bt(o+16,30,84,True)
    def trio(o,n,v,cl=False):
        x=b(R,o,o+n-1); P.mark(o,'trio'); P.add('fl',top(x),v,swell=True); P.add('ob',bot(x),v-6,swell=True); P.add('vn1',top(x) if cl else [],v-10,'slow',swell=True); P.add('cl',[n for g in groups(x) if len(g)>2 for n in g[1:-1]],v-14,swell=True); oom(o,o+n-1,v-8,True)
    trio(at['T1'],16,68); trio(at['T1']+16,15,70,True); trio(at['T2'],12,72,True)
    o=at['ANIMA']; x=b(R,o,o+31); P.mark(o,'cellos'); P.add('vc',top(x),84,'slow',swell=True); P.add('va',top(x),76,'slow',swell=True); P.add('cl',rest(x),50,st=.8); P.add('eh',top(b(R,o+16,o+31)),52,swell=True); y=b(Lh,o,o+31); P.add('cb',bot(y),58,'pizz',oct=-1); P.add('bn',y,46,st=.5); P.add('hn',upper(y),46,st=.5); P.add('vn2',top(y),46,'pizz',oct=1)
    o=at['RT']; x,y=b(R,o,o+9),b(Lh,o,o+9); P.mark(o,'return'); P.add('vn1',top(x),(70,88),'fast',st=.9); P.add('fl',top(x),(62,82),st=.9); P.add('vn2',bot(x),(62,80),st=.9); P.add('hn',y,(58,76),swell=True); P.add('vc',y,(60,76),'slow',swell=True); P.add('cb',bot(y),66,'slow',oct=-1); P.add('bn',b(Lh,o+6,o+9),52,swell=True)
    o=at['A3']; an=A(o,20,72,''); A(o+20,16,74,''); P.add('ob',an,54,oct=1); Bt(o+36,31,90,True)
    o=at['CODA']; x,y=b(R,o,o+75),b(Lh,o,o+75); P.mark(o,'coda'); P.mark(o+24,'fortissimo'); P.mark(o+32,'whirl'); P.mark(o+48,'whirl'); P.mark(o+64,'finale'); P.mark(o+72,'end')
    P.add('vn1',x,(84,100),st=.85); P.add('vn2',x,(76,92),oct=-1,st=.85); P.add('fl',top(x),(76,94),st=.85); P.add('picc',top(b(R,o+24,o+75)),(58,78),st=.8); P.add('ob',rng(x,60,91),(66,84),st=.85); P.add('cl',rng(x,54,88),(62,80),st=.85)
    P.add('hn',rng(y,50),(68,88),st=.9); P.add('hn2',rng(y,45,64),(62,84),st=.9); P.add('va',rng(y,48),(66,84),st=.7); P.add('vc',y,(74,92),st=.8); P.add('cb',bot(y),(76,94),st=.8); P.add('bn',y,(62,80),st=.8)
    z=b(Lh,o+24,o+75); P.add('tb',rng(z,40,64),(62,90),st=.8); P.add('tu',bot(z),(62,86),st=.8); P.add('tp',[n for n in rng(b(R,o+24,o+75),64,86) if n.d>.6 or n.t%3<1e-3],(62,90),st=.7); P.add('harp',b(Lh,o+32,o+64),56)
    P.hit('timp',38,[(o+q-1)*3 for q in range(64,76)]+[(o+75-1)*3+z for z in (0,)],92,.5); P.hit('timp',45,[(o+q-1)*3 for q in (24,26,28,31)],78,.4); P.hit('perc',57,[(o+q-1)*3 for q in (24,32,40,48,56,64,66,68,69,70,71,72,75)],66,1.2); P.hit('perc',81,[(o+q-1)*3+z for q in range(32,76) for z in (0,1,2)],42)
    t=at['cadenza']; P.tm=[(0,150)]; P.ramp(15,17,150,120); P.ramp(t,t+8,120,190); P.ramp(t+8,t+14,180,104); P.tempo(at['A1'],180); P.tempo(at['A1']+36,190); P.tempo(at['T1'],182); P.tempo(at['ANIMA'],176); P.tempo(at['T2'],182); P.ramp(at['RT']+6,at['A3'],176,150); P.tempo(at['A3'],184); P.tempo(at['A3']+36,194); P.tempo(at['CODA'],196); P.ramp(at['CODA']+64,at['CODA']+72,200,216); P.ramp(at['CODA']+72,at['CODA']+76,200,150); return P
def sugarplum():
    P=Piece('10_sugarplum',4,112,.5,2.4); m=load(ASSET%'Dance_of_the_Sugar_Plum_Fairies',['R','L']); R,Lh=hand(m,'R'),hand(m,'L'); b=lambda ns,a,c:bars(ns,a,c,4,a)
    x=b(R,1,4)+b(Lh,1,4); P.mark(1,'pizzicato'); P.add('vn2',rng(x,60),54,'pizz'); P.add('va',rng(x,50,64),54,'pizz'); P.add('vc',rng(x,40,59),52,'pizz'); P.add('cb',rng(x,0,41),54,'pizz')
    x=b(R,5,53); hi=[n for n in x if n.p>=58]; lo=[n for n in x if n.p<58]; P.add('cel',hi,92,d=.7); P.add('glock',[n for n in top(hi) if n.p>=84],26); P.add('va',lo,46,'pizz')
    y=b(Lh,5,53); run=[]; 
    for k in range(5,54):
        bb=[n for n in y if int(n.t//4)+1==k]; q=[n for n in bb if n.t%4>=2.99]
        if len({round(n.t*8) for n in q})>=4: run+=q
    ids={id(n) for n in run}; y2=[n for n in y if id(n) not in ids]
    P.add('bcl',run,74,swell=True); P.add('bn',run,40,st=.9); P.add('vn2',rng(y2,62),46,'pizz'); P.add('va',rng(y2,50,66),50,'pizz'); P.add('vc',rng(y2,40,60),52,'pizz'); P.add('cb',rng(y2,0,43),54,'pizz'); P.add('cel',rng(b(Lh,21,24),62),60,d=.6); P.add('fl',[n for n in top(b(R,40,53)) if n.t%2<1e-3],26,oct=-1)
    for k in (5,13,21,33,41): P.mark(k,'celesta')
    P.ramp(22,24,112,84); P.tempo(25,112); P.ramp(50,54,112,86); return P
def bows():
    """curtain call: the last pages of the Trepak and the waltz coda once more"""
    P=Piece('11_bows',3,196,.3,3.2); w=ly('waltzbits'); [setattr(n,'h',n.h[0]) for n in w]; s=bars(w,110,133,3,1)+bars(w,150,161,3,25); R,Lh=hand(s,'R'),hand(s,'L'); x,y=R,Lh
    P.add('vn1',x,(86,104),st=.85); P.add('vn2',x,(78,94),oct=-1,st=.85); P.add('fl',top(x),(78,96),st=.85); P.add('picc',top(x),(58,80),st=.8); P.add('ob',rng(x,60,91),(66,86),st=.85); P.add('cl',rng(x,54,88),(62,82),st=.85); P.add('hn',rng(y,50),(72,92),st=.9); P.add('hn2',rng(y,45,64),(66,86),st=.9); P.add('va',rng(y,48),(68,86),st=.7); P.add('vc',y,(76,94),st=.8); P.add('cb',bot(y),(78,96),st=.8); P.add('bn',y,(62,82),st=.8); P.add('tb',rng(y,40,64),(66,94),st=.8); P.add('tu',bot(y),(66,90),st=.8); P.add('tp',[n for n in rng(R,64,86) if n.d>.6 or n.t%3<1e-3],(66,92),st=.7)
    P.hit('timp',38,[(q-1)*3 for q in range(25,37)],96,.5); P.hit('perc',57,[(q-1)*3 for q in (1,9,17,25,29,33,36)],70,1.2); P.hit('perc',81,[(q-1)*3+z for q in range(9,36) for z in (0,1,2)],42)
    P.mark(1,'bow'); P.mark(9,'bow'); P.mark(17,'bow'); P.mark(25,'finale'); P.mark(33,'curtain'); P.ramp(25,33,196,214); P.ramp(33,37,200,140); return P
ALL=[tune,overture,march,midnight,pdd,sweets,coffee,tea,trepak,marzipan,waltz,sugarplum,bows]
if __name__=='__main__':
    pick=sys.argv[1:]; tot=0
    for f in ALL:
        if pick and f.__name__ not in pick: continue
        P=f(); wav,t=P.render(); tot+=t; y=finish(wav,t); np.save(f'{OUT}/{P.name}.npy',y.astype(np.float32)); r=np.sqrt((y**2).mean()); print('%-14s %6.1f s  notes %5d  channels %2d  rms %.1f dB peak %.1f dB'%(P.name,t,len(P.ev),len(P.chan),20*np.log10(r),20*np.log10(np.abs(y).max())),flush=True)
    print('total',round(tot,1),'s =',round(tot/60,2),'min')
