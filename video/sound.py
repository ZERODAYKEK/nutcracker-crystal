"""Emulator sound, 147169 Hz -> 48 kHz, low-passed above 15.5 kHz (that is where the player parks its noise)."""
import sys, os, subprocess, numpy as np
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CAP=R_+'/build/cap/'; RATE=147169; SR=48000
def convert(tag='final'):
    out=CAP+tag+'_48k.f32'; subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(RATE),'-ac','2','-i',CAP+tag+'.pcm','-af','aresample=48000:resampler=soxr:precision=28:cutoff=0.646','-f','f32le',out],check=True); return out
def load(tag='final'): return np.memmap(CAP+tag+'_48k.f32','<f4','r').reshape(-1,2)
if __name__=='__main__':
    t=sys.argv[1] if len(sys.argv)>1 else 'final'; convert(t); x=load(t); print(x.shape,len(x)/SR,'s peak',np.abs(x).max())
