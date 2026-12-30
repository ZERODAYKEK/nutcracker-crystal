"""A run is a list of inputs: [mask, frames] pairs plus ['P', ticks] = power switch after `ticks` more 8 MHz ticks."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'host'))
from gbh import *
S = Syms(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ext', 'pokecrystal', 'pokecrystal.sym'))
class Run:
    def __init__(s, seed=1): s.g = boot(seed); s.log = []
    def f(s, m=0, n=1):
        for _ in range(n): s.g.frame(m)
        if s.log and s.log[-1][0] == m: s.log[-1][1] += n
        else: s.log.append([m, n])
        return s
    def tap(s, m, hold=2, rest=2): return s.f(m, hold).f(0, rest)
    def mash(s, n, a=A, b=B):
        for i in range(n): s.f(a if i & 1 else b, 1)
        return s
    def save(s): return (s.g.save(), json.dumps(s.log))
    def load(s, st): s.g.load(st[0]); s.log = json.loads(st[1])
    def w(s, n, c=1): return s.g.w(S[n], c)
    def shot(s, p='/tmp/a.png', k=3): s.g.png(p, k)
    def text(s):  # tilemap as text, for my own reading
        t = s.g.w(S['wTilemap'], 360); out = []
        for y in range(18):
            r = ''
            for c in t[y*20:y*20+20]:
                r += CH.get(c, '.' if c != 0x7f else ' ')
            out.append(r.rstrip())
        return '\n'.join(out)
CH = {0x7f:' '}
for i in range(26): CH[0x80+i] = chr(65+i); CH[0xa0+i] = chr(97+i)
for i in range(10): CH[0xf6+i] = chr(48+i)
CH[0xf1]='x'; CH.update({0xe6:'?',0xe7:'!',0xe8:'.',0xed:'>',0xee:'v',0xf4:',',0xe3:'-',0x9c:':',0xd4:"'s",0xd5:"'t",0xd6:"'v",0xd2:"'l",0xd3:"'m",0xd0:"'d",0xd1:"'r",0xe0:"'",0xea:'é',0x79:'+',0x7a:'-',0x7b:'+',0x7c:'|',0x7d:'+',0x7e:'+'})
def sheet(ims, path, cols=8, k=1):
    from PIL import Image
    rows = (len(ims)+cols-1)//cols; W = Image.new('RGB', (160*cols*k, 144*rows*k))
    for i, a in enumerate(ims): W.paste(Image.fromarray(a).resize((160*k,144*k),0), ((i%cols)*160*k, (i//cols)*144*k))
    W.save(path)
