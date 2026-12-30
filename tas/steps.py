from run import *
import pickle
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def to_title(r):
    r.f(0,150)
    for i in range(400):
        st=r.save(); m=A if i&1 else 0
        r.g.keys(m)
        if r.g.until([S['TitleScreenMain']],140448)==0: r.load(st); r.f(0,1); return
        r.load(st); r.f(m,1)
def advance(r, stop, n=600, keys=(A,B)):
    """alternate buttons one frame at a time until stop() holds"""
    for i in range(n):
        if stop(): return i
        r.f(keys[i%len(keys)],1)
    raise RuntimeError('advance limit\n'+r.text())
def has(r,*t): 
    x=r.text(); return all(k in x for k in t)
def put(r,name): pickle.dump(r.save(), open(f'{ROOT}/build/{name}.st','wb'))
def get(name, seed=1):
    r=Run(seed); r.load(pickle.load(open(f'{ROOT}/build/{name}.st','rb'))); return r
