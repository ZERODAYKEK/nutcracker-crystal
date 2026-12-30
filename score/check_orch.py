from pieces import *
from collections import defaultdict,Counter
RG=dict(vn1=(55,103),vn2=(55,100),va=(48,93),vc=(36,81),cb=(28,67),picc=(74,108),fl=(59,98),fl2=(59,98),ob=(58,91),eh=(52,82),cl=(50,94),cl2=(50,94),bcl=(34,79),bn=(34,75),bn2=(34,75),hn=(34,77),hn2=(34,77),tp=(54,86),tp2=(54,86),tb=(34,74),tu=(24,60),timp=(35,60),harp=(23,103),cel=(60,108),glock=(79,108),bells=(48,72))
NM='C C# D Eb E F F# G Ab A Bb B'.split(); nm=lambda p:NM[p%12]+str(p//12-1)
for f in ALL:
    P=f(); c=P.clock(); d=defaultdict(list)
    for t,dd,p,v,i,a,s in P.ev: d[i].append((p,t,v))
    bad=[]
    for i,l in d.items():
        if i=='perc': continue
        lo,hi=RG[i]; o=[x for x in l if not lo<=x[0]<=hi]
        if o: bad.append('%s %d/%d out (%s..%s; first bar %.1f)'%(i,len(o),len(l),nm(min(x[0] for x in o)),nm(max(x[0] for x in o)),o[0][1]/P.B+1))
    print(P.name,'|',' ; '.join(bad) or 'all in range')
