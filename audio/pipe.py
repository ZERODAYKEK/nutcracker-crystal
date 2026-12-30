"""PCM -> the sound bytes of every frame, using the player's real write times."""
import sys, os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'show')]
from shape import *
import pack
S=pack.S; P0=30                                    # sample periods start at P0 + 57k in block time (measured on the emulator)
def delays():
    d=[e-P0-57*k for k,e in enumerate(S['nr50'])]*18+[e-P0-57*k for k,e in enumerate(S['nr50v'])]; d=np.array(d); assert d.min()>=0 and d.max()<57,(d.min(),d.max()); return d
def frames(x,**k):
    """x: stereo at 36792 Hz, +-60 = full scale. returns nr50 [F,616], wave [F,308], rendered y"""
    F=-(-len(x)//616); x=np.concatenate([x,np.zeros((F*616-len(x),2))]).astype(np.float32); x[:32]=0
    n=len(x); D,V,y,nf=encode(x,np.arange(n),np.tile(delays(),F),**k); D[:32]=8
    d=np.concatenate([D[32:],np.full(32,8,'u1')]); w=(d[0::2]<<4|d[1::2]).astype('u1')
    return V.reshape(F,616),w.reshape(F,308),y
