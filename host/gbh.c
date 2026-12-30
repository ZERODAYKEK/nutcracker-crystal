// Thin deterministic host around the SameBoy core (Expat license, Lior Halphon).
// Everything a player could do is a key mask or the power switch. Memory peeks are for logging only.
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include "Core/gb.h"
#include "Core/random.h"

uint32_t dbg_state(GB_gameboy_t *gb);   // gbh_dbg.c: PPU lock flags and wave-channel phase
typedef struct {
    GB_gameboy_t *gb;
    uint32_t fb[160*144];
    uint32_t last[160*144];
    uint8_t *boot; size_t bootlen;
    uint64_t ticks;            // 8 MHz ticks since power-on
    uint64_t frames;
    int vblank;
    // audio
    int16_t *aud; size_t alen, acap; int aon;
    // poll stream
    const uint8_t *st; size_t stlen, stpos; int sten; uint64_t polls;
    // write log
    int wlog, wdbg; uint16_t wlo, whi; uint32_t *wl; size_t wn, wcap;
} H;

static uint32_t enc(GB_gameboy_t *gb, uint8_t r, uint8_t g, uint8_t b) { return 0xFF000000u | (b<<16) | (g<<8) | r; }
static void vb(GB_gameboy_t *gb, GB_vblank_type_t t) { H *h = GB_get_user_data(gb); h->vblank = 1; h->frames++; memcpy(h->last, h->fb, sizeof h->fb); }
static void bootcb(GB_gameboy_t *gb, GB_boot_rom_t t) { H *h = GB_get_user_data(gb); GB_load_boot_rom_from_buffer(gb, h->boot, h->bootlen); }
static void logcb(GB_gameboy_t *gb, const char *s, GB_log_attributes_t a) { if (getenv("GBH_LOG")) fputs(s, stderr); }
static void smp(GB_gameboy_t *gb, GB_sample_t *s) {
    H *h = GB_get_user_data(gb);
    if (!h->aon) return;
    if (h->alen + 2 > h->acap) { h->acap = h->acap ? h->acap*2 : 1<<20; h->aud = realloc(h->aud, h->acap*2); }
    h->aud[h->alen++] = s->left; h->aud[h->alen++] = s->right;
}
static uint8_t rdcb(GB_gameboy_t *gb, uint16_t a, uint8_t d) {
    if (a != 0xFF00) return d;
    H *h = GB_get_user_data(gb);
    h->polls++;
    if (!h->sten) return d;
    uint8_t n = 0xF;
    if (h->stpos < h->stlen*2) { uint8_t b = h->st[h->stpos>>1]; n = (h->stpos & 1) ? (b & 0xF) : (b >> 4); h->stpos++; }
    return (d & 0xF0) | n;
}
static bool wrcb(GB_gameboy_t *gb, uint16_t a, uint8_t v) {
    H *h = GB_get_user_data(gb);
    if (h->wlog && a >= h->wlo && a <= h->whi) {
        if (h->wn + 4 > h->wcap) { h->wcap = h->wcap ? h->wcap*2 : 4096; h->wl = realloc(h->wl, h->wcap*4); }
        h->wl[h->wn++] = (uint32_t)h->ticks; h->wl[h->wn++] = a; h->wl[h->wn++] = v; h->wl[h->wn++] = h->wdbg ? dbg_state(gb) : GB_get_registers(gb)->pc;
    }
    return true;
}

H *gbh_new(const uint8_t *rom, size_t romlen, const uint8_t *boot, size_t bootlen, int model, uint64_t seed, int rate) {
    H *h = calloc(1, sizeof *h);
    h->boot = malloc(bootlen); memcpy(h->boot, boot, bootlen); h->bootlen = bootlen;
    GB_random_seed(seed);
    h->gb = GB_init(GB_alloc(), model);
    GB_set_user_data(h->gb, h);
    GB_set_log_callback(h->gb, logcb);
    GB_set_boot_rom_load_callback(h->gb, bootcb);
    GB_set_rgb_encode_callback(h->gb, enc);
    GB_set_pixels_output(h->gb, h->fb);
    GB_set_vblank_callback(h->gb, vb);
    GB_set_color_correction_mode(h->gb, GB_COLOR_CORRECTION_DISABLED);
    GB_set_rtc_mode(h->gb, GB_RTC_MODE_ACCURATE);
    GB_set_turbo_mode(h->gb, true, true);
    GB_set_emulate_joypad_bouncing(h->gb, false);
    GB_set_allow_illegal_inputs(h->gb, true);
    GB_set_sample_rate(h->gb, rate);
    GB_set_highpass_filter_mode(h->gb, GB_HIGHPASS_ACCURATE);
    GB_apu_set_sample_callback(h->gb, smp);
    GB_load_rom_from_buffer(h->gb, rom, romlen);
    GB_random_seed(seed ^ 0x9E3779B97F4A7C15ull);
    GB_reset(h->gb);
    return h;
}
void gbh_free(H *h) { GB_free(h->gb); GB_dealloc(h->gb); free(h->boot); free(h->aud); free(h->wl); free(h); }
void gbh_power(H *h) { GB_reset(h->gb); }          // power switch: RAM is lost, cartridge SRAM stays
void gbh_keys(H *h, int mask) { GB_set_key_mask(h->gb, mask); }
uint64_t gbh_ticks(H *h) { return h->ticks; }
uint64_t gbh_frames(H *h) { return h->frames; }
uint64_t gbh_polls(H *h) { return h->polls; }
unsigned gbh_step(H *h) { unsigned t = GB_run(h->gb); h->ticks += t; return t; }
void gbh_run_ticks(H *h, uint64_t n) { uint64_t e = h->ticks + n; while (h->ticks < e) h->ticks += GB_run(h->gb); }
int gbh_frame(H *h) { // one vblank, or one frame's worth of time with the LCD off
    h->vblank = 0; uint64_t e = h->ticks + 140448;
    while (!h->vblank && h->ticks < e) h->ticks += GB_run(h->gb);
    return h->vblank;
}
int gbh_until(H *h, const uint16_t *banks, const uint16_t *addrs, int n, uint64_t max) {
    uint64_t e = h->ticks + max;
    uint8_t *rom = 0; size_t sz; uint16_t bank;
    (void)rom;
    while (h->ticks < e) {
        h->ticks += GB_run(h->gb);
        uint16_t pc = GB_get_registers(h->gb)->pc;
        for (int i = 0; i < n; i++) if (addrs[i] == pc) {
            if (pc >= 0x4000 && pc < 0x8000) { GB_get_direct_access(h->gb, GB_DIRECT_ACCESS_ROM, &sz, &bank); if (bank != banks[i]) continue; }
            return i;
        }
    }
    return -1;
}
size_t gbh_state_size(H *h) { return GB_get_save_state_size(h->gb) + 32; }
void gbh_save(H *h, uint8_t *b) { memcpy(b, &h->ticks, 8); memcpy(b+8, &h->frames, 8); memcpy(b+16, &h->polls, 8); memcpy(b+24,&h->stpos,8); GB_save_state_to_buffer(h->gb, b+32); }
int gbh_load(H *h, const uint8_t *b, size_t n) { memcpy(&h->ticks, b, 8); memcpy(&h->frames, b+8, 8); memcpy(&h->polls, b+16, 8); memcpy(&h->stpos,b+24,8); return GB_load_state_from_buffer(h->gb, b+32, n-32); }
int gbh_rd(H *h, int a) { GB_gameboy_t *gb = h->gb; return GB_safe_read_memory(gb, a); }
void gbh_wr(H *h, int a, int v) { GB_write_memory(h->gb, a, v); }
void *gbh_mem(H *h, int what, size_t *sz, uint16_t *bank) { return GB_get_direct_access(h->gb, what, sz, bank); }
void gbh_regs(H *h, uint16_t *o) { GB_registers_t *r = GB_get_registers(h->gb); o[0]=r->af;o[1]=r->bc;o[2]=r->de;o[3]=r->hl;o[4]=r->sp;o[5]=r->pc; }
const uint32_t *gbh_fb(H *h) { return h->last; }
void gbh_audio(H *h, int on) { h->aon = on; }
size_t gbh_audio_take(H *h, int16_t *out, size_t max) { size_t n = h->alen < max ? h->alen : max; memcpy(out, h->aud, n*2); memmove(h->aud, h->aud+n, (h->alen-n)*2); h->alen -= n; return n; }
size_t gbh_audio_len(H *h) { return h->alen; }
void gbh_hookreads(H *h, int on) { GB_set_read_memory_callback(h->gb, on ? rdcb : NULL); }
void gbh_stream(H *h, const uint8_t *d, size_t n) { h->st = d; h->stlen = n; h->stpos = 0; h->sten = d != NULL; }
size_t gbh_stream_pos(H *h) { return h->stpos; }
void gbh_wlog(H *h, int on, int lo, int hi) { h->wlog = on; h->wlo = lo; h->whi = hi; h->wn = 0; GB_set_write_memory_callback(h->gb, on ? wrcb : NULL); }
size_t gbh_wlog_get(H *h, uint32_t *o, size_t max) { size_t n = h->wn < max ? h->wn : max; memcpy(o, h->wl, n*4); return n; }
void gbh_render(H *h, int on) { GB_set_rendering_disabled(h->gb, !on); }
// reconnaissance: for every 16-bit value at WRAM bank1 addr, does execution reach [lo,hi)?
void gbh_scan16(H *h, const uint8_t *st, size_t n, int addr, int lo, int hi, uint64_t max, int start, int count, uint8_t *out) {
    size_t sz; uint16_t bk;
    for (int v = start; v < start + count; v++) {
        gbh_load(h, st, n);
        uint8_t *ram = GB_get_direct_access(h->gb, GB_DIRECT_ACCESS_RAM, &sz, &bk);
        ram[addr - 0xC000] = v >> 8; ram[addr - 0xC000 + 1] = v & 0xFF;
        uint64_t e = h->ticks + max; out[v - start] = 0;
        while (h->ticks < e) {
            h->ticks += GB_run(h->gb);
            uint16_t pc = GB_get_registers(h->gb)->pc; uint16_t q = pc >= 0xE000 && pc < 0xFE00 ? pc - 0x2000 : pc;
            if (q >= lo && q < hi) { out[v - start] = 1 + (q - lo); break; }
            if (pc == 0x38 || pc == 0x150) { out[v - start] = 0; break; }
        }
    }
}
void gbh_setregs(H *h, const uint16_t *o) { GB_registers_t *r = GB_get_registers(h->gb); r->af=o[0]; r->bc=o[1]; r->de=o[2]; r->hl=o[3]; r->sp=o[4]; r->pc=o[5]; }
// fast variant: start already at the clock bytes, patch [day,hour,minute] and the ID, restore only registers and touched RAM
int gbh_scanclock(H *h, const uint8_t *st, size_t n, const uint8_t *clk, int lo, int hi, int steps, uint16_t *hits, int maxhits) {
    size_t sz; uint16_t bk; gbh_load(h, st, n);
    uint8_t *ram = GB_get_direct_access(h->gb, GB_DIRECT_ACCESS_RAM, &sz, &bk);
    static uint8_t keep[0x8000]; memcpy(keep, ram, sz);
    GB_registers_t r0 = *GB_get_registers(h->gb); int nh = 0;
    for (int v = 0; v < 65536; v++) {
        memcpy(ram, keep, 0x2000); *GB_get_registers(h->gb) = r0;
        ram[0x1466] = clk[0]; ram[0x1467] = clk[1]; ram[0x1468] = clk[2]; ram[0x147b] = v >> 8; ram[0x147c] = v & 0xFF;
        int ok = 0; uint16_t last = 0; int same = 0;
        for (int i = 0; i < steps; i++) {
            GB_run(h->gb); if (GB_get_registers(h->gb)->pc == last && ++same > 2) { gbh_load(h, st, n); break; } last = GB_get_registers(h->gb)->pc; uint16_t pc = GB_get_registers(h->gb)->pc, q = pc >= 0xE000 && pc < 0xFE00 ? pc - 0x2000 : pc;
            if (q >= lo && q < hi) { ok = 1; break; }
            if (pc < 0x4000 || (pc >= 0x8000 && pc < 0xC000) || pc >= 0xFE00) { if (pc != 0x30 && pc != 0x31 && pc != 0x32) break; }
        }
        if (ok && nh < maxhits) hits[nh++] = v;
    }
    gbh_load(h, st, n);
    return nh;
}
void gbh_wdbg(H *h, int on) { h->wdbg = on; }
uint32_t gbh_dbg(H *h) { return dbg_state(h->gb); }
void gbh_highpass(H *h, int mode) { GB_set_highpass_filter_mode(h->gb, mode); }
