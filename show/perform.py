"""The whole performance on a fresh emulator, from the power switch: recorded presses, the stream, the presses of the epilogue.
Nothing is loaded and no memory is written from outside. Captures every picture and the sound."""
import sys, os, json, time, numpy as np
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[R_+'/host',R_+'/tas',R_+'/show']
import gbh, pack
from gbh import *
import program as PR, epi
S=Syms(R_+'/ext/pokecrystal/pokecrystal.sym'); CAP=R_+'/build/cap/'; os.makedirs(CAP,exist_ok=True); RATE=147169; TPF=140448
class Rec:
    """pictures as RGB555, one row of facts per picture"""
    def __init__(s,g,tag,quiet=False): s.g=g; s.n=0; s.f=open(CAP+tag+'.fb','wb') if not quiet else None; s.a=open(CAP+tag+'.pcm','wb') if not quiet else None; s.meta=[]; s.crc=0
    def __call__(s,mask,phase,pos=0):
        import zlib
        a=s.g.fb(); b=((a[:,:,0]>>3).astype('u2')|(a[:,:,1]>>3).astype('u2')<<5|(a[:,:,2]>>3).astype('u2')<<10).tobytes(); s.crc=zlib.crc32(b,s.crc)
        if s.f: s.f.write(b); s.a.write(s.g.take().tobytes())
        else: s.g.take()
        s.meta.append((phase,mask,pos,s.g.ticks)); s.n+=1
def whole(run,g,t,rec,mask,phase):
    """run(t) cut into pictures without moving the end point"""
    e=g.ticks+t
    while e-g.ticks>TPF: g.run(TPF); rec(mask,phase)
    g.run(e-g.ticks)
def perform(seed=1,tag='final',quiet=False,frames=None,limit=None,log2=None):
    route=json.load(open(R_+'/evidence/route.json')); g=boot(seed,RATE); g.audio(True); rec=Rec(g,tag,quiet); t0=time.time()
    for e in route:
        if e[0]=='P': g.keys(0); whole(None,g,e[1],rec,0,0); g.power()
        elif e[0]=='T': g.keys(e[1]); whole(None,g,e[2],rec,e[1],1)
        else:
            for _ in range(e[1]): g.frame(e[0]); rec(e[0],0)
    print('route done: frame',rec.n,'time %.2f s'%(g.ticks/8388608),'pc',hex(g.regs()['pc']),'%.0f s of work'%(time.time()-t0),flush=True); assert g.regs()['pc']==0xf4f4
    fr=frames if frames is not None else PR.assemble(); head=intro_real(fr['tile'][0,0,:pack.R],g); body=pack.nibbles(fr); tail=epi.blocks(); data=np.concatenate([head,pack.closing(body),tail]); n=len(data); np.save(CAP+tag+'_head.npy',np.array([len(head),n])); packed=pack.packbits(data); packed.tofile(CAP+tag+'.nib') if not quiet else None; g.hook(True); g.stream(packed.tobytes()); k=0
    while g.spos<n:
        g.frame(0); rec(0,2,g.spos); k+=1
        if k%10000==0: print('  show frame',k,'stream',g.spos,'%.0f s'%(time.time()-t0),flush=True)
        if limit and k>=limit: break
    print('show done after',k,'frames, stream',g.spos,'of',n,'pc',hex(g.regs()['pc']),flush=True); g.hook(False); g.stream(None); g.keys(0)
    if log2 is None:
        log2=epi.read(g,S,lambda g,m:rec(m,3))+epi.encore(g,S,lambda g,m:rec(m,3)); json.dump(log2,open(R_+'/evidence/epilogue.json','w'))
    else:
        for m,c in log2:
            for _ in range(c): g.frame(m); rec(m,3)
    print('total pictures',rec.n,'time %.2f s'%(g.ticks/8388608),'picture crc %08x'%rec.crc,'map',g.w(S['wMapGroup'],4).hex(' '),'%.0f s of work'%(time.time()-t0),flush=True); np.save(CAP+tag+'_meta.npy',np.array(rec.meta,dtype='i8')) if not quiet else None; return rec,g
def intro_real(first,g,steps=26):
    """the game's own colours fade to black while the first program settles in"""
    from pack import by, ROOT
    bg=np.array(g.mem('bgp')[0][:64],'u1').copy(); ob=np.array(g.mem('obp')[0][:64],'u1').copy(); c=np.concatenate([bg,ob]); w=c[0::2].astype(int)|c[1::2].astype(int)<<8; ch=np.stack([w&31,w>>5&31,w>>10&31],1); o=[]
    for k in range(1,steps+1): q=np.round(ch*max(0,1-k/(steps-1))**1.2).astype(int); v=q[:,0]|q[:,1]<<5|q[:,2]<<10; e=np.empty(128,'u1'); e[0::2]=v&255; e[1::2]=v>>8; o.append(e)
    mon=open(ROOT+'/build/monitor.bin','rb').read(); pl=open(ROOT+'/build/player.bin','rb').read()
    return np.concatenate([by(mon+bytes(1024-len(mon))),by(bytes([steps])+np.concatenate(o).tobytes()),by(bytes([2,0,0xd0,len(pl)&255,len(pl)>>8])+pl+bytes([0xff,0,0xd0])),by(bytes(first))])
if __name__=='__main__':
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; tag=sys.argv[2] if len(sys.argv)>2 else 'final'; perform(seed,tag)
