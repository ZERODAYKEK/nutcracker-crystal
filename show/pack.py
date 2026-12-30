"""Turns per-frame records into the joypad stream the player expects."""
import json, os, numpy as np
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=json.load(open(ROOT+'/asm/slots.json')); TILES,NPAL,VT,NSTAT,R=S['TILES'],S['NPAL'],S['VTILES'],S['NSTAT'],S['R']; NT=18*TILES+VT
F=np.dtype([('nr50','u1',616),('wave','u1',308),('lcdc','u1',18),('pidx','u1',18),('pal','u1',(18,NPAL)),('dest','u1',(NT,2)),('tile','u1',(NT,16)),('ahead','u1',R),
            ('attr','u1',180),('adst','u1',2),('vbk','u1'),('sidx','u1'),('spal','u1',NSTAT),('exit','u1')])
OFF={k:F.fields[k][1] for k in F.names}
def _map():
    b,h,x=[],[],[]
    def add(kind,i,hi,row,vb):
        base={'nr50':(576 if vb else row*32)+i,'wave':(288 if vb else row*16)+i,'lcdc':row,'pidx':row,'pal':row*NPAL+i,'dhi':2*((18 if vb else row)*TILES+i),'dlo':2*((18 if vb else row)*TILES+i)+1,
              'data':(18 if vb else row)*TILES*16+i,'attr':i,'adst':i,'vbk':0,'sidx':0,'spal':i,'exit':0}[kind]
        f={'dhi':'dest','dlo':'dest','data':'tile'}.get(kind,kind); b.append(OFF[f]+base); h.append(4*hi); x.append(0 if kind in('dlo','attr','vbk','exit') else 12)
        if kind=='dlo': h[-1]=4
    for row in range(18):
        for k,i,hi in S['block']: add(k,i,hi,row,False)
    for k,i,hi in S['vblank']: add(k,i,hi,0,True)
    return np.array(b),np.array(h,'u1'),np.array(x,'u1')
BI,SH,XO=_map(); NN=len(BI)
def nibbles(fr):
    """fr: array of F records, consecutive frames. 'ahead' must hold the next frame's first R tile bytes. returns packed bytes"""
    raw=fr.view('u1').reshape(len(fr),F.itemsize); n=((raw[:,BI]>>SH)&15)^XO; return n.astype('u1')
def packbits(n): n=n.reshape(-1); n=n if len(n)%2==0 else np.append(n,n[-1]); return (n[0::2]<<4|n[1::2]).astype('u1')
def blank(n):
    f=np.zeros(n,F); f['nr50']=0x77; f['wave']=0x77; f['lcdc'][:,:9]=0x91; f['lcdc'][:,9:]=0x81; f['pidx']=0x80|((np.arange(18)+1)%2*24+16); f['sidx']=0x80; f['exit']=1
    f['dest'][:]=(0x9b,0xf0)     # parking slot: a tile no map cell uses... kept outside the maps' visible cells
    f['adst'][:]=(0x98,0x00); return f
def by(b): b=np.frombuffer(bytes(b),'u1'); return np.stack([(b>>4)^12,(b&15)^12],1).reshape(-1)      # plain bytes as nibbles
EXIT_AT=18*len(S['block'])+[k for k,_,_ in S['vblank']].index('exit')      # the player leaves as soon as it has read this nibble
def closing(n):
    """nibbles of the last frames, cut where the player stops reading"""
    n=n.reshape(-1); return n[:len(n)-NN+EXIT_AT+1]
