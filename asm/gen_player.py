#!/usr/bin/env python3
"""Cycle scheduler for the streaming player.

The player never looks at LY or STAT once it is running: every pass of the frame loop is exactly 35112
double-speed M-cycles, one LCD frame, and every joypad read happens at a fixed cycle. This script packs the
work (sound, palettes, tiles, attributes) into that time line and writes player.inc plus slots.json, which
tells the encoder what each successive joypad nibble means.

Time 0 of a block is the start of HBlank on the line before it, so line k of a block is
  [228k, 228k+142) VRAM and colour RAM free, [228k+142, 228k+228) locked while the LCD draws.
"""
import json, sys
LINE, FREE, S = 228, 142, 57
TILES, NPAL, VTILES, NSTAT, R = 6, 24, 3, 16, 6      # per 8-line block / per vblank, R = tile bytes read ahead
PHASE = 34                                           # NR50 writes aim at PHASE + 57k
BYTE = ['ld a, [hl]', 'swap a', 'xor [hl]']          # 6 cycles, two joypad nibbles -> one byte in A

class Sched:
    def __init__(s, length, vblank):
        s.t = 0; s.len = length; s.vb = vblank; s.out = []; s.slots = []; s.ev = []; s.wv = []; s.wait = 0
        s.nr = 0; s.wa = 0; s.data = R; s.kick = 0; s.dest = 0
    def emit(s, ins, cyc, slots=()):
        s.out += ['    ' + i for i in ins]; s.slots += slots; s.t += cyc
    def free(s, a, b):                               # is [a,b] (cycle numbers) entirely outside mode 3?
        return s.vb or (a // LINE == b // LINE and a % LINE >= 5 and b % LINE <= FREE - 3)
    def nr50(s):
        s.emit(BYTE + ['ldh [c], a'], 8, [('nr50', s.nr, 1), ('nr50', s.nr, 0)]); s.ev.append(s.t - 1); s.nr += 1
    def wave(s):
        s.emit(BYTE + ['ldh [$ff30], a'], 9, [('wave', s.wa, 1), ('wave', s.wa, 0)]); s.wv.append(s.t - 1); s.wa += 1
    def audio(s, cost):                              # run sound work that would be late if a task of this cost went first
        did = False
        while True:
            due = PHASE + S * s.nr; w = PHASE - 8 + S * (2 * s.wa + 1) + 28    # middle of the low-nibble period
            if s.nr < s.len // S and s.t + cost + 8 - 1 - due > due - (s.t + 8 - 1): s.nr50(); did = True; continue
            if s.wa < s.len // S // 2 and s.t + 9 - 1 >= w - 14 and s.t + cost + 17 > w: s.wave(); did = True; continue
            return did
    def nops(s, n):
        s.emit(['nop'] * n, n); s.wait += n

def block():
    s = Sched(8 * LINE, False); pal = 0; tail = 5
    total = 16 * TILES + R; lcdc = False; reset = False
    while True:
        # nothing more to do?
        if s.kick == TILES and s.data == total and pal == NPAL + 1 and lcdc: break
        # pick the task that would run now, then let sound go first if it is due
        def pick():
            t = s.t
            if not lcdc: return ('lcdc', 9)
            if s.kick < TILES and s.data - R * 0 >= 16 * (s.kick + 1) and s.dest > s.kick and s.free(t + 3, t + 21): return ('kick', 21)
            if s.kick < TILES and s.data >= 16 * (s.kick + 1) - 3 and s.dest == s.kick: return ('dest', 16)
            if pal < NPAL + 1 and s.free(t + 8, t + 8) : return ('pal', 9)
            if s.data == 16 * TILES and not reset: return ('reset', 2)
            if s.data < total: return ('data', 9)
            return ('nop', 1)
        k, c = pick()
        if s.audio(c): continue
        if k == 'lcdc': assert s.free(s.t + 8, s.t + 8); s.emit(BYTE + ['ldh [$ff40], a'], 9, [('lcdc', 0, 1), ('lcdc', 0, 0)]); lcdc = True
        elif k == 'kick':
            s.emit(['xor a', 'ldh [$ff55], a'], 21); s.kick += 1
            if s.kick == TILES: s.emit(['ldh [$ff52], a'], 3)      # A is 0: rewind the DMA source
        elif k == 'dest':
            s.emit(BYTE + ['ldh [$ff53], a', 'ld a, [hl]', 'swap a', 'ldh [$ff54], a'], 16, [('dhi', s.dest, 1), ('dhi', s.dest, 0), ('dlo', s.dest, 0)]); s.dest += 1
        elif k == 'pal':
            if pal == 0: s.emit(BYTE + ['ldh [$ff68], a'], 9, [('pidx', 0, 1), ('pidx', 0, 0)])
            else: s.emit(BYTE + ['ldh [$ff69], a'], 9, [('pal', pal - 1, 1), ('pal', pal - 1, 0)])
            pal += 1
        elif k == 'reset': s.emit(['ld e, 0'], 2); reset = True
        elif k == 'data': s.emit(BYTE + ['ld [de], a', 'inc e'], 9, [('data', s.data, 1), ('data', s.data, 0)]); s.data += 1
        else: s.nops(1)
    while s.nr < 32 or s.wa < 16:
        if not s.audio(1): s.nops(1)
    pad = s.len - tail - s.t; assert pad >= 0, ('block overflows by', -pad)
    s.nops(pad); s.emit(['dec b', 'jp nz, RowLoop'], tail)
    return s

def vblank():
    s = Sched(10 * LINE, True); s.t = -1; s.nops(1)  # the row loop falls through one cycle early
    todo = [('ex', 6, ['ld a, [hl]', 'rra', 'jp nc, Exit'], [('exit', 0, 0)]),
            ('vbk1', 5, ['ld a, 1', 'ldh [$ff4f], a'], []),
            ('ad', 7, BYTE + ['ld d, a'], [('adst', 0, 1), ('adst', 0, 0)]), ('ae', 7, BYTE + ['ld e, a'], [('adst', 1, 1), ('adst', 1, 0)])]
    for r in range(9):
        for c in range(20): todo.append(('attr', 5, ['ld a, [hl]', 'ld [de], a', 'inc e'], [('attr', r * 20 + c, 0)]))
        if r < 8: todo.append(('row', 7, ['ld a, e', 'add 12', 'ld e, a', 'adc d', 'sub e', 'ld d, a'], []))
    todo += [('vbk', 5, ['ld a, [hl]', 'ldh [$ff4f], a'], [('vbk', 0, 0)]), ('de', 5, ['ld d, HIGH(TileBuf)', 'ld e, %d' % R], []),
             ('si', 9, BYTE + ['ldh [$ff68], a'], [('sidx', 0, 1), ('sidx', 0, 0)])]
    todo[-2] = ('de', 4, todo[-2][2], [])
    todo += [('sp', 9, BYTE + ['ldh [$ff69], a'], [('spal', i, 1), ('spal', i, 0)]) for i in range(NSTAT)]
    d = R
    for i in range(VTILES):
        while d < 16 * (i + 1): todo.append(('data', 9, BYTE + ['ld [de], a', 'inc e'], [('data', d, 1), ('data', d, 0)])); d += 1
        todo += [('dest', 16, BYTE + ['ldh [$ff53], a', 'ld a, [hl]', 'swap a', 'ldh [$ff54], a'], [('dhi', i, 1), ('dhi', i, 0), ('dlo', i, 0)]), ('kick', 21, ['xor a', 'ldh [$ff55], a'], [])]
    todo += [('rewind', 3, ['ldh [$ff52], a'], []), ('reset', 2, ['ld e, 0'], [])]
    while d < 16 * VTILES + R: todo.append(('data', 9, BYTE + ['ld [de], a', 'inc e'], [('data', d, 1), ('data', d, 0)])); d += 1
    i = 0
    while i < len(todo):
        k, c, ins, sl = todo[i]
        if k != 'rewind' and s.audio(c): continue     # the rewind needs A = 0 from the kick
        s.emit(ins, c, sl); i += 1
    while s.nr < 40 or s.wa < 20:
        if not s.audio(1): s.nops(1)
    pad = s.len - 6 - s.t; assert pad >= 0, ('vblank overflows by', -pad)
    s.nops(pad); s.emit(['ld b, 18', 'jp RowLoop'], 6)
    return s

if __name__ == '__main__':
    b, v = block(), vblank()
    assert b.t == 8 * LINE and v.t == 10 * LINE, (b.t, v.t)
    print('block: slack %d, nibbles %d | vblank: slack %d, nibbles %d' % (b.wait, len(b.slots), v.wait, len(v.slots)))
    jit = [e - PHASE - S * i for i, e in enumerate(b.ev)]; print('nr50 jitter', min(jit), max(jit), jit)
    jv = [e - PHASE - S * i for i, e in enumerate(v.ev)]; print('vblank jitter', min(jv), max(jv))
    wj = [e - (PHASE - 8 + S * (2 * i + 1)) for i, e in enumerate(b.wv)]; print('wave offset inside its 57-cycle slot', min(wj), max(wj)); wj = [e - (PHASE - 8 + S * (2 * i + 1)) for i, e in enumerate(v.wv)]; print('   vblank', min(wj), max(wj))
    open('player.inc', 'w').write('; generated by gen_player.py -- do not edit\nRowLoop:\n' + '\n'.join(b.out) + '\n; ---- vertical blank ----\n' + '\n'.join(v.out) + '\n')
    json.dump(dict(block=b.slots, vblank=v.slots, nr50=b.ev, nr50v=v.ev, wave=b.wv, wavev=v.wv, TILES=TILES, NPAL=NPAL, VTILES=VTILES, NSTAT=NSTAT, R=R, PHASE=PHASE), open('slots.json', 'w'))
    n = 18 * len(b.slots) + len(v.slots); print('nibbles per frame', n, '= %.0f joypad states per second' % (n * 59.7275), '| tiles per frame', 18 * TILES + VTILES)
