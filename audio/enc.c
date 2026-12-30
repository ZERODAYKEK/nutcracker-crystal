// Offline encoder: stereo PCM -> Game Boy wave-channel nibbles + NR50 master volumes.
// The picture-side player fixes when each byte lands, so the encoder knows the exact analogue result
// and feeds the error back through a per-block psychoacoustic noise-shaping filter.
#include <stdint.h>
#include <string.h>
#include <math.h>
#define ORD_MAX 32
// x: n*2 floats in units where full scale is +-60. nf: noise filters [frames][ord] (c1..cord), hop samples per frame
// ev_n/ev_d: for each NR50 event the sample index and cycle offset (0..56). D: n nibbles, V: per event (l<<4|r), y: rendered n*2
void encode(const float *x, int64_t n, const float *nf, int64_t frames, int ord, int hop,
            const int64_t *ev_n, const int32_t *ev_d, int64_t ne, float lam, uint8_t *D, uint8_t *V, float *y) {   // channels are mid and side
    float eh[2][ORD_MAX+4]; memset(eh, 0, sizeof eh);       // error history, newest first
    float cl = 8, cr = 8;                                   // multipliers currently in force
    int64_t s = 0;
    float lev[16]; for (int d = 0; d < 16; d++) lev[d] = 7.5f - d;
    for (int64_t j = -1; j < ne; j++) {
        int64_t a = j < 0 ? 0 : ev_n[j], b = j+1 < ne ? ev_n[j+1] : n;
        if (b > n) b = n;
        if (a >= n) break;
        int g = (int)(b - a); if (g <= 0) { if (j >= 0) V[j] = 0x77; continue; }
        if (g > 4) g = 4;
        float w0 = j < 0 ? 0 : ev_d[j]/57.0f;               // share of the first sample still at the old volume
        // base feedback for every sample in the group, without the errors made inside the group
        float base[4][2]; const float *c[4];
        for (int k = 0; k < g; k++) {
            int64_t f = (a + k)/hop; if (f >= frames) f = frames-1; c[k] = nf + f*ord;
            for (int h = 0; h < 2; h++) { float t = 0; for (int i = k; i < ord; i++) t += c[k][i]*eh[h][i-k]; base[k][h] = x[2*(a+k)+h] + t; }
        }
        float best = 1e30f; int bv = 0x77; uint8_t bd[4] = {8,8,8,8}; float be[4][2]; memset(be,0,sizeof be);
        int v0 = j < 0 ? 7 : 0;
        for (int vl = v0; vl < 8; vl++) for (int vr = v0; vr < 8; vr++) {
            float cost = 0, e[4][2]; uint8_t d[4];
            for (int k = 0; k < g; k++) {
                float ml = vl+1, mr = vr+1;
                if (!k) { ml = ml*(1-w0) + cl*w0; mr = mr*(1-w0) + cr*w0; }
                float tl = base[k][0], tr = base[k][1];
                for (int q = 0; q < k; q++) { tl += c[k][q]*e[k-1-q][0]; tr += c[k][q]*e[k-1-q][1]; }
                float mm = (ml+mr)*.5f, ms = (ml-mr)*.5f;
                // weighted least-squares nibble for this pair of gains, then the closest legal one
                float l = (tl*mm + lam*tr*ms)/(mm*mm + lam*ms*ms); int q = (int)lrintf(7.5f - l); if (q < 0) q = 0; if (q > 15) q = 15;
                float el = lev[q]*mm - tl, er = lev[q]*ms - tr;
                d[k] = q; e[k][0] = el; e[k][1] = er; cost += el*el + lam*er*er;
                if (cost >= best) break;
            }
            if (cost < best) { best = cost; bv = vl<<4|vr; memcpy(bd, d, 4); memcpy(be, e, sizeof be); }
        }
        if (j >= 0) V[j] = bv;
        float nl = (bv>>4)+1, nr = (bv&15)+1;
        for (int k = 0; k < g; k++) {
            float ml = nl, mr = nr; if (!k) { ml = nl*(1-w0) + cl*w0; mr = nr*(1-w0) + cr*w0; }
            D[a+k] = bd[k]; y[2*(a+k)] = lev[bd[k]]*(ml+mr)*.5f; y[2*(a+k)+1] = lev[bd[k]]*(ml-mr)*.5f;
            for (int h = 0; h < 2; h++) { memmove(eh[h]+1, eh[h], (ORD_MAX+3)*sizeof(float)); float v = be[k][h]; eh[h][0] = v > 12 ? 12 : v < -12 ? -12 : v; }
        }
        cl = nl; cr = nr;
    }
}
