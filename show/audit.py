"""Checks the captured performance against the plan. Reads files only; changes nothing."""
import sys, os, json, hashlib, zlib, numpy as np
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[R_+'/show',R_+'/audio',R_+'/host']
import pack, program as PR
CAP=R_+'/build/cap/'; NN=pack.NN
def pictures(tag='final',every=61):
    """rebuild the screen from the button stream alone and compare it with what the emulator showed"""
    meta=np.load(CAP+tag+'_meta.npy'); fb=np.memmap(CAP+tag+'.fb','<u2','r',shape=(len(meta),144,160)); head,total=np.load(CAP+tag+'_head.npy'); fr=PR.assemble(); s0=int(np.argmax(meta[:,0]==2)); p=meta[s0:,2]; k0=int(np.flatnonzero(p>=head)[0]); off=s0+int(round(k0-(p[k0]-head)/NN)); n=len(fr); vram=np.zeros((2,0x2000),'u1'); at=np.zeros((2,0x800),'u1'); pal=np.zeros(64,'u1'); vbk=1; bad=0; seen=0; worst=0; badf=[]
    pat=np.array([[(b>>(7-x))&1 for x in range(8)] for b in range(256)],'u1')
    for g in range(n):
        f=fr[g]; chk=g%every==0 and g>2; rows=[]
        for r in range(18):
            if chk: rows.append(None)
            if chk:                                      # what the screen shows on this row right now
                l=int(f['lcdc'][r]); m=0x1C00 if l&8 else 0x1800; b=1 if m==0x1C00 else 0; ids=(np.arange(20)+(r if r<9 else r-9)*20); base=(0 if r<9 else 0x0C00)+ids*16; a=at[b,r*32:r*32+20]; tb=a>>3&1; t=np.stack([vram[tb[q],base[q]:base[q]+16] for q in range(20)]).reshape(20,8,2)[:,::-1]; px=pat[t[...,0]]+2*pat[t[...,1]]; pi=a&7; w=pal[0::2].astype(int)|pal[1::2].astype(int)<<8; rows[r]=w[pi[:,None,None]*4+px].transpose(1,0,2).reshape(8,160)
            i=int(f['pidx'][r])&63; q=(i+np.arange(24))%64; pal[q]=f['pal'][r]
            for q in range(pack.TILES): d=int(f['dest'][r*pack.TILES+q,0])<<8|int(f['dest'][r*pack.TILES+q,1]); d=(d&0x1FF0); vram[vbk,d:d+16]=f['tile'][r*pack.TILES+q]
        if chk:
            e=np.concatenate(rows).astype('u2'); c=fb[off+g+LAG]; d=(e!=c).mean(); seen+=1; bad+=d>0; worst=max(worst,d); badf.append(g) if d>0 else None
        ad=(int(f['adst'][0])<<8|int(f['adst'][1]))-0x9800; bk=1 if ad>=0x400 else 0; full=f['attr'].reshape(9,20)
        for y in range(9): at[bk,(ad&0x3FF)+y*32:(ad&0x3FF)+y*32+20]=full[y]
        vbk=int(f['vbk'])&1; i=int(f['sidx'])&63; pal[(i+np.arange(16))%64]=f['spal']
        for q in range(pack.VT): d=(int(f['dest'][18*pack.TILES+q,0])<<8|int(f['dest'][18*pack.TILES+q,1]))&0x1FF0; vram[vbk,d:d+16]=f['tile'][18*pack.TILES+q]
    return dict(frames=n,checked=seen,different=int(bad),worst_share=float(worst),first_bad=badf[:8],offset=off)
LAG=1                                                     # the picture made from frame g is on screen one capture later
if __name__=='__main__':
    print(json.dumps(pictures(*(sys.argv[1:2] or ['final'])),indent=1))
