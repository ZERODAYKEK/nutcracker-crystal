"""the way back: Monitor blocks for the epilogue, and the button presses that read the dialogue"""
import numpy as np
from pack import by, ROOT
def blocks():
    c=open(ROOT+'/build/epi_code.bin','rb').read(); t=open(ROOT+'/build/epi_text.bin','rb').read(); b=lambda bank,a,d:bytes([bank,a&255,a>>8,len(d)&255,len(d)>>8])+d
    return by(b(3,0xd000,t)+b(1,0xd26b,c)+bytes([0xff,0x6b,0xd2]))
def read(g,S,onframe=None,limit=5200,tail=150,quiet=44):
    """press A whenever a finished text box has stood still long enough to read. returns the log [[mask,frames],...]"""
    A=16; log=[]; last=None; still=0; done=0; seen=False; k=0
    def f(m):
        g.frame(m); 
        if log and log[-1][0]==m: log[-1][1]+=1
        else: log.append([m,1])
        if onframe: onframe(g,m)
    while k<limit:
        f(0); k+=1; t=g.w(S['wTilemap'],360); box=t[12*20]==0x79; body=bytes(x for i,x in enumerate(t[12*20:]) if i!=5*20+18); run=g.w(S['wScriptRunning'])
        if box: seen=True
        still=still+1 if body==last else 0; last=body; words=sum(1 for x in body if 0x80<=x<0xff)
        if box and still>=quiet+min(40,words//2) and words>0:
            for _ in range(5): f(A); k+=1
            still=-8
        if seen and not run and not box: done+=1
        else: done=0
        if done>=tail: break
    return log
def encore(g,S,onframe=None):
    """after the scene the game is free again: she asks two of the researchers, then turns once more on the spot. returns the log"""
    R,L,U,D,A=1,2,4,8,16; log=[]; x=lambda:g.w(S['wXCoord'])
    def f(m,n=1):
        for _ in range(n):
            g.frame(m)
            if onframe: onframe(g,m)
        log.append([m,n])
    f(0,40); f(A,5); log.extend(read(g,S,onframe,limit=1500,tail=30)); f(0,16)
    for want in (3,2):                                    # two steps to the left
        k=0
        while x()!=want: f(L); k+=1; assert k<60,'she did not walk'
    f(0,26); f(U,2); f(0,16); f(A,5); log.extend(read(g,S,onframe,limit=1500,tail=30)); f(0,30)
    for m in (L,D,R,U)*2: f(m,1); f(0,9)
    f(D,1); f(0,110); o=[]
    for m,n in log:
        if o and o[-1][0]==m: o[-1][1]+=n
        else: o.append([m,n])
    return o
