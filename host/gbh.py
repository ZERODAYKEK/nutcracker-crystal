"""Python face of the deterministic host. A run is only: key masks, waits, and the power switch."""
import ctypes as C, os, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
L = C.CDLL(os.path.join(ROOT, 'build', 'libgbh.so'))
u8p = C.POINTER(C.c_uint8); vp = C.c_void_p
def _f(n, r, *a): f = getattr(L, n); f.restype = r; f.argtypes = list(a); return f
_new=_f('gbh_new',vp,C.c_char_p,C.c_size_t,C.c_char_p,C.c_size_t,C.c_int,C.c_uint64,C.c_int); _free=_f('gbh_free',None,vp)
_power=_f('gbh_power',None,vp); _keys=_f('gbh_keys',None,vp,C.c_int); _ticks=_f('gbh_ticks',C.c_uint64,vp); _frames=_f('gbh_frames',C.c_uint64,vp); _polls=_f('gbh_polls',C.c_uint64,vp)
_step=_f('gbh_step',C.c_uint,vp); _run=_f('gbh_run_ticks',None,vp,C.c_uint64); _frame=_f('gbh_frame',C.c_int,vp)
_until=_f('gbh_until',C.c_int,vp,C.POINTER(C.c_uint16),C.POINTER(C.c_uint16),C.c_int,C.c_uint64)
_ssz=_f('gbh_state_size',C.c_size_t,vp); _save=_f('gbh_save',None,vp,C.c_char_p); _load=_f('gbh_load',C.c_int,vp,C.c_char_p,C.c_size_t)
_rd=_f('gbh_rd',C.c_int,vp,C.c_int); _wr=_f('gbh_wr',None,vp,C.c_int,C.c_int); _mem=_f('gbh_mem',vp,vp,C.c_int,C.POINTER(C.c_size_t),C.POINTER(C.c_uint16))
_regs=_f('gbh_regs',None,vp,C.POINTER(C.c_uint16)); _fb=_f('gbh_fb',C.POINTER(C.c_uint32),vp)
_aon=_f('gbh_audio',None,vp,C.c_int); _atk=_f('gbh_audio_take',C.c_size_t,vp,vp,C.c_size_t); _aln=_f('gbh_audio_len',C.c_size_t,vp)
_hook=_f('gbh_hookreads',None,vp,C.c_int); _stream=_f('gbh_stream',None,vp,vp,C.c_size_t); _spos=_f('gbh_stream_pos',C.c_size_t,vp)
_wl=_f('gbh_wlog',None,vp,C.c_int,C.c_int,C.c_int); _wlg=_f('gbh_wlog_get',C.c_size_t,vp,vp,C.c_size_t); _rend=_f('gbh_render',None,vp,C.c_int)
R,Lf,U,D,A,B,SEL,ST = 1,2,4,8,16,32,64,128
NAMES = {'R':R,'L':Lf,'U':U,'D':D,'A':A,'B':B,'s':SEL,'S':ST}
MEM = dict(rom=0,ram=1,sram=2,vram=3,hram=4,io=5,boot=6,oam=7,bgp=8,obp=9,ie=10)
class Syms(dict):
    def __init__(s, path):
        for l in open(path):
            m = re.match(r'^([0-9a-f]{2,3}):([0-9a-f]{4}) (\S+)', l)
            if m: s[m[3]] = (int(m[1],16), int(m[2],16))
class GB:
    def __init__(s, rom, boot, model=0x205, seed=1, rate=48000):
        s.h=_new(rom,len(rom),boot,len(boot),model,seed,rate); s.log=[]; s.mask=0; s.ssz=_ssz(s.h); s.rate=rate
    def close(s): _free(s.h); s.h=None
    def keys(s, m): s.mask=m; _keys(s.h,m)
    def frame(s, m=None):
        if m is not None: s.keys(m)
        return _frame(s.h)
    def power(s): _power(s.h)
    def run(s, t): _run(s.h, int(t))
    def step(s): return _step(s.h)
    def until(s, locs, maxt=140448*600):
        n=len(locs); b=(C.c_uint16*n)(*[l[0] for l in locs]); a=(C.c_uint16*n)(*[l[1] for l in locs]); return _until(s.h,b,a,n,int(maxt))
    ticks=property(lambda s:_ticks(s.h)); frames=property(lambda s:_frames(s.h)); polls=property(lambda s:_polls(s.h))
    def save(s): b=C.create_string_buffer(s.ssz); _save(s.h,b); return b.raw
    def load(s, b): r=_load(s.h,b,len(b)); _keys(s.h,s.mask); return r
    def rd(s, a): return _rd(s.h,a)
    def wr(s, a, v): _wr(s.h,a,v)
    def mem(s, what):
        z=C.c_size_t(); k=C.c_uint16(); p=_mem(s.h,MEM[what],C.byref(z),C.byref(k)); return np.ctypeslib.as_array(C.cast(p,u8p),(z.value,)), k.value
    def w(s, sym, n=1, bank=None):          # read WRAM by (bank,addr)
        b,a=sym; r,_=s.mem('ram'); o=a-0xC000 if a<0xD000 else a-0xD000+0x1000*max(b,1); return bytes(r[o:o+n]) if n>1 else int(r[o])
    def sr(s, sym, n=1): b,a=sym; r,_=s.mem('sram'); o=b*0x2000+a-0xA000; return bytes(r[o:o+n]) if n>1 else int(r[o])
    def hr(s, a): r,_=s.mem('hram'); return int(r[a-0xFF80])
    def regs(s): o=(C.c_uint16*6)(); _regs(s.h,o); return dict(zip(('af','bc','de','hl','sp','pc'),o))
    def fb(s): return np.ctypeslib.as_array(_fb(s.h),(144*160,)).copy().view('u1').reshape(144,160,4)[:,:,:3]
    def png(s, path, scale=3):
        from PIL import Image; Image.fromarray(s.fb()).resize((160*scale,144*scale),0).save(path)
    def audio(s, on): _aon(s.h,int(on))
    def take(s): n=_aln(s.h); o=np.zeros(n,'i2'); _atk(s.h,o.ctypes.data,n); return o.reshape(-1,2)
    def hook(s, on=True): _hook(s.h,int(on))
    def stream(s, d): s._st=np.frombuffer(d,'u1') if d is not None else None; _stream(s.h, s._st.ctypes.data if d is not None else None, 0 if d is None else len(d))
    spos=property(lambda s:_spos(s.h))
    def wlog(s, on, lo=0, hi=0xFFFF): _wl(s.h,int(on),lo,hi)
    def wlog_get(s, n=1<<22): o=np.zeros(n,'u4'); k=_wlg(s.h,o.ctypes.data,n); return o[:k].reshape(-1,4)
    def render(s,on): _rend(s.h,int(on))
_wdbg=_f('gbh_wdbg',None,vp,C.c_int); _dbg=_f('gbh_dbg',C.c_uint32,vp)
_hp=_f('gbh_highpass',None,vp,C.c_int)
def dbgbits(v): return dict(vlock=v&1,plock=v>>1&1,mode=v>>2&3,ly=v>>4&255,idx=v>>12&31,cd=v>>17&2047,on=v>>28&1)
def boot(seed=1, rate=48000, model=0x205, rom=None):
    rom = rom or os.environ.get('CRYSTAL_ROM',ROOT+'/ext/pokecrystal/pokecrystal.gbc')
    br = os.environ.get('CGB_BOOT',ROOT+'/ext/SameBoy/build/bin/BootROMs/cgb_boot.bin')
    return GB(open(rom,'rb').read(), open(br,'rb').read(), model, seed, rate)
_scan=_f('gbh_scan16',None,vp,C.c_char_p,C.c_size_t,C.c_int,C.c_int,C.c_int,C.c_uint64,C.c_int,C.c_int,vp)
def scan16(g, st, addr, lo, hi, maxt, start=0, count=65536):
    o=np.zeros(count,'u1'); _scan(g.h,st,len(st),addr,lo,hi,int(maxt),start,count,o.ctypes.data); return o
_setregs=_f('gbh_setregs',None,vp,C.POINTER(C.c_uint16))
def setregs(g,**k):
    d=g.regs(); d.update(k); _setregs(g.h,(C.c_uint16*6)(*[d[x] for x in ('af','bc','de','hl','sp','pc')]))
_sc=_f('gbh_scanclock',C.c_int,vp,C.c_char_p,C.c_size_t,C.c_char_p,C.c_int,C.c_int,C.c_int,vp,C.c_int)
def scanclock(g, st, clk, lo, hi, steps=120, maxhits=4096):
    o=np.zeros(maxhits,'u2'); n=_sc(g.h,st,len(st),bytes(clk),lo,hi,steps,o.ctypes.data,maxhits); return o[:n].copy()
