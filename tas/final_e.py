"""pull the trigger, then type the loader: one opcode per joypad poll"""
from opfeed import *
def e_fire(r,wait=60):
    g=r.g; r.f(0,wait)
    t0=g.ticks; g.keys(A|D); k=g.until([(0,0xf418)],140448); r.log.append(['T',A|D,int(g.ticks-t0)]); assert k==0,'trigger'
    t0=g.ticks; k=g.until([(0,0x0940)],140448*4); r.log.append(['T',A|D,int(g.ticks-t0)]); assert k==0,('letter',hex(g.regs()['pc'])); return r
def e_loader(r):
    g=r.g; hl=g.regs()['hl']; h,l=hl>>8,hl&255; a=hl-0x2000 if hl>=0xe000 else hl
    mem=list(g.w((1,a) if a>=0xd000 else (0,a),64)); ops=plan(STAGE2,h,l,mem); print('HL',hex(hl),'opcodes',len(ops))
    assert feed(r,ops[:-1]); got=g.w((1,a),23); print('loader written',got==STAGE2)
    t0=g.ticks; g.keys(mask(ops[-1])); k=g.until([(0,hl)],140448); r.log.append(['T',mask(ops[-1]),int(g.ticks-t0)]); print('loader running',k==0); g.keys(0); return r
if __name__=='__main__':
    r=get('F_armed'); e_fire(r); print({k:hex(v) for k,v in r.g.regs().items()}); e_loader(r); put(r,'F_stage2'); print('frame',r.g.frames,'seconds',r.g.ticks/8388608)
