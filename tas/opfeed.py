"""Stage 1: the joypad byte itself is executed as an opcode, once per poll.
After UpdateJoypad: B = this input, E = previous input, D = B^E, C = newly pressed, A = $D9.
So "press x, then press $73 (ld [hl],e)" stores x. Values that are not harmless opcodes are reached another way."""
from route import *
def mask(op): return (op >> 4) | ((op & 15) << 4)          # joypad byte -> key mask (d-pad low, buttons high)
SAFE = [0x00,0x03,0x04,0x05,0x07,0x0b,0x0c,0x0d,0x13,0x14,0x15,0x17,0x1a,0x1b,0x1c,0x1d,0x27,0x37,0x3c,0x3d,
        *range(0x40,0x47),0x47,*range(0x48,0x4f),*range(0x50,0x57),0x57,*range(0x58,0x5f),0x78,0x79,0x7a,0x7b,0x7c,0x7d,0x7e,
        *[x for x in range(0x80,0xc0) if x & 15 != 15],0xf3,0xfb]
SAFE = [x for x in SAFE if x & 15 != 15 and x not in (0x02,0x12,0x22,0x32)]
def plan(data, h, l, mem, old=0):
    """shortest opcode list that writes data at HL (HL advances with inc hl) and returns to H:H"""
    ops = []; 
    for i, V in enumerate(data):
        L = (l + i) & 0xff; best = None
        def tail(v):
            d = (V - v) & 0xff
            return [0x34]*d if d <= 128 else [0x35]*(256-d)
        cand = [tail(mem[i])] if True else []
        for pre in [None] + SAFE:
            o = old if pre is None else pre
            for st, v in ((0x73, o), (0x72, o ^ 0x72), (0x70, 0x70), (0x74, h), (0x75, L), (0x77, 0xd9)):
                cand.append(([] if pre is None else [pre]) + [st] + tail(v))
        best = min(cand, key=len); ops += best + [0x23]; old = 0x23
    if (l + len(data)) >> 8: ops.append(0x25)             # back to the starting page
    return ops + [0x6c, 0xe5]
def feed(r, ops, poll=0x0940):
    """Give each opcode to exactly one pass of the loop.
    The VBlank handler polls through the same code, so start just after one and finish before the next."""
    g = r.g; sp = g.regs()['sp']; assert g.regs()['pc'] == poll
    vec = (0x40, 0x48, 0x50, 0x58, 0x60)
    def note(t0, m): r.log.append(['T', m, int(g.ticks - t0)])
    def nextpoll():
        """to the instruction after the poll's first one; returns True if the VBlank handler polled on the way"""
        vb = False
        while True:
            while not (g.regs()['pc'] == poll and g.regs()['sp'] == sp):
                g.step(); g.until([(0, poll)], 140448)
                if g.regs()['sp'] != sp: vb = True
            g.step()
            if g.regs()['pc'] == poll + 2: return vb
    t0 = g.ticks; g.keys(0); seen = False
    for i in range(400):                                   # nothing pressed = opcode 00 = nop
        if nextpoll(): seen = True; break
    assert seen
    note(t0, 0)
    for op in ops:
        t0 = g.ticks; g.keys(mask(op)); vb = nextpoll(); note(t0, mask(op))
        if vb: return False
    return True
STAGE2 = bytes.fromhex('f3 af e000 2100ff 1100c8 7e cb37 ae 12 13 cb52 28f6 c300c8')
