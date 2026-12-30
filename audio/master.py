"""Balance, gentle levelling and limiting, stereo narrowing, 44.1 kHz -> 36792.14 Hz. Writes build/audio/<piece>.npy in player units (+-60)."""
import sys, os, json, numpy as np
from scipy.signal import butter, sosfilt, resample_poly, lfilter
from scipy.ndimage import gaussian_filter1d, minimum_filter1d
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SC=R_+'/score/build/'; OUT=R_+'/build/audio/'; os.makedirs(OUT,exist_ok=True); FS=2097152/57
TARGET={'00_tuning':-25,'01_overture':-18.5,'02_march':-16.8,'03_midnight':-19,'04_snow':-16.2,'04b_sweets':-17.5,'05_coffee':-20.5,'06_tea':-17.5,'07_trepak':-15.0,'08_marzipan':-17.8,'09_flowers':-15.8,'10_sugarplum':-19.0,'11_bows':-14.6}
def slow(a,sig,sr,hop=441):
    """wide gaussian smoothing done on a 100 Hz grid"""
    n=len(a); k=n//hop+1; b=np.add.reduceat(a,np.arange(0,n,hop))/np.minimum(hop,n-np.arange(0,n,hop)); b=gaussian_filter1d(b,sig*sr/hop,mode='nearest',truncate=3); return np.interp(np.arange(n),np.arange(len(b))*hop+hop/2,b)
def shelf(x,sr,f,db):                                      # first-order high shelf
    g=10**(db/20); w=np.tan(np.pi*f/sr); a=(w-1)/(w+1); lp=lfilter([w/(1+w),w/(1+w)],[1,a],x,axis=0); return x*g-(g-1)*lp
def master(name,sr=44100,width=.34):
    x=np.load(SC+name+'.npy').astype(np.float64); x=sosfilt(butter(2,42,'high',fs=sr,output='sos'),x,axis=0); x=shelf(x,sr,2600,5.5); x=sosfilt(butter(4,11500,'low',fs=sr,output='sos'),x,axis=0)
    m=x.mean(1); e=np.sqrt(np.maximum(slow(m**2,.35,sr),0)+1e-12); act=e>e.max()*.02; ref=np.sqrt((m[act]**2).mean()); lift=np.clip((ref/np.maximum(e,ref*.06)),.45,3.6)**.48; lift=slow(lift,.5,sr); x=x*lift[:,None]        # quiet passages come up, loud ones hold back
    m=x.mean(1); x*=10**(TARGET[name]/20)/np.sqrt((m[act]**2).mean())
    M=x.mean(1); S=(x[:,0]-x[:,1])/2*width; S=sosfilt(butter(1,180,'high',fs=sr,output='sos'),S); x=np.stack([M+S,M-S],1)
    pk=np.abs(x).max(1); lim=.93; w=int(.004*sr); need=np.minimum(1,lim/np.maximum(minimum_filter1d(-pk,2*w+1)*-1,1e-9)); g=gaussian_filter1d(minimum_filter1d(need,2*w+1),w/2.2,mode='nearest'); x=np.clip(x*g[:,None],-lim,lim); red=20*np.log10(g.min())
    n=int(round(len(x)*FS/sr)); up,dn=1213,1454                                    # 36792.14/44100 = .834289 ; 1213/1454 = .834250; finish with linear correction
    y=resample_poly(x,up,dn,axis=0,window=('kaiser',7.0)); t=np.arange(n)*(len(y)/n); i=np.minimum(t.astype(int),len(y)-2); f=(t-i)[:,None]; y=y[i]*(1-f)+y[i+1]*f
    y*=60; np.save(OUT+name+'.npy',y.astype(np.float32)); m=y.mean(1)/60; print('%-13s %7d samples  rms %.1f dB  peak %.1f  limiter %.1f dB  side %.1f dB'%(name,n,20*np.log10(np.sqrt((m**2).mean())),np.abs(y).max(),red,20*np.log10(np.std((y[:,0]-y[:,1])/2)/np.std(y.mean(1)))),flush=True); return y
if __name__=='__main__':
    for n in (sys.argv[1:] or sorted(TARGET)): master(n)
