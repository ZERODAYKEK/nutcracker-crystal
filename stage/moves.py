"""shared helpers for the ensemble numbers"""
from show import *
def grid(n,w,y0,dy=1.1,per=4): 
    o=[]; r=0
    while len(o)<n: k=min(per,n-len(o)); o+=[((i-(k-1)/2)*w/(per-1)*(1 if k==per else 1),y0+r*dy) for i in range(k)]; r+=1
    return o
def vee(n,dx=.62,dy=.55,y=0): return [((-1)**i*((i+1)//2)*dx,y+((i+1)//2)*dy) for i in range(n)]
def ring(n,r,cx=0,cy=1.2,a0=0,sq=.62): return [(cx+r*np.sin(a0+2*np.pi*i/n),cy-r*sq*np.cos(a0+2*np.pi*i/n)) for i in range(n)]
def lines(n,x,y0=.0,dy=.85): return [(x if i%2 else -x,y0+(i//2)*dy) for i in range(n)]
def orbit(d,t0,t1,cx,cy,r,a0,turns,sq=.62,face=True): 
    """walk an ellipse; a0 in turns, 0 = nearest the audience"""
    f=lambda u:(cx+r*np.sin(2*np.pi*(a0+turns*u)),cy-r*sq*np.cos(2*np.pi*(a0+turns*u))); return d.pathfn(f,t0,t1,face)
def lookat(d,x,y): p=d.v['pos'][-1]; return np.degrees(np.arctan2(x-p[0],-(y-p[1])))
def hand(q,i,k='R'): o=12 if k=='R' else 8; return q['J'][i,o].astype(float),q['J'][i,o-1].astype(float)
def frame(o,z,x=(1,0,0)): z=unit(z); x=np.array(x,float); x=x-z*(x@z); x=unit(x) if np.linalg.norm(x)>1e-3 else unit(np.cross(z,(0,1,0))); y=np.cross(z,x); return np.concatenate([o,x,y,z])
# ---- props that follow a hand
def parasol(idx,cols,when=lambda t:True,hand_='R'):
    from rd import lin
    def f(r,t,i,M):
        if not when(t): return
        q=M.solved[idx]
        if q['hide'][i]: return
        h,w=hand(q,i,hand_); up=unit(A(0,0,1)*.8+(h-w)*2.2); a=t*4.0; f0=frame(h+up*.42,up,(np.cos(a),np.sin(a),0)); m=r.mat(lin(cols[0]),lin(cols[1]),spec=.2,wrap=.4,trans=.5,pat=3,pp=(5,0,.2,0)); s=r.mat(lin('#d8b060'),spec=.5); r.prop(1,f0,[.40,.36,.26,.13,.01,-.03,.03,.085,.12,.135],m,idx+1,16); r.prop(3,frame(A(0,0,0),(0,0,1)),np.stack([np.append(h-up*.16,.010),np.append(h+up*.50,.010)]),s,idx+1,5)
    return f
def flute(idx,when=lambda t:True):
    from rd import lin
    def f(r,t,i,M):
        q=M.solved[idx]
        if q['hide'][i] or not when(t): return
        a,_=hand(q,i,'L'); b,_=hand(q,i,'R'); d=unit(b-a); hd=q['J'][i,4].astype(float); m=r.mat(lin('#e8c868'),spec=.9,gloss=30); p0=a-d*.10; r.prop(3,frame(A(0,0,0),(0,0,1)),np.stack([np.append(p0+d*k*.50,.013) for k in (0,.5,1)]),m,idx+1,6)
    return f
def hoop(idx,cols=('#ffffff','#e0242c'),when=lambda t:True,R=.46):
    from rd import lin
    def f(r,t,i,M):
        q=M.solved[idx]
        if q['hide'][i] or not when(t): return
        a,wa=hand(q,i,'L'); b,wb=hand(q,i,'R'); c=(a+b)/2; w=np.linalg.norm(b-a); ax=unit(b-a); up=unit((a-wa)+(b-wb)+A(0,0,.02)); up=unit(up-ax*(up@ax)); h=np.sqrt(max(R*R-w*w/4,0)); o=c+up*h; m=r.mat(lin(cols[0]),lin(cols[1]),spec=.4,pat=3,pp=(8,0,.2,0)); r.prop(2,np.concatenate([o,ax,up,np.cross(ax,up)]),[R,.022],m,idx+1,40)
    return f
def doll(idx,when=lambda t:True,hand_='R',scale=.24,cos=None,both=False,off=(0,0,.0)):
    """a little nutcracker held in a hand: the big costume, small"""
    c=cos or K.C['nutcracker'](); d=Dancer(8,male=True); d.pose(0,.05,arms='rest'); s=d.solve(); vec=c.vec(scale,1,1)
    def f(r,t,i,M):
        if not when(t): return
        q=M.solved[idx]
        if q['hide'][i]: return
        h,w=hand(q,i,hand_); 
        if both: h2,_=hand(q,i,'L'); h=(h+h2)/2
        hd=q['hdg'][i]; cs,sn=np.cos(hd),np.sin(hd); Rz=np.array([[cs,-sn,0],[sn,cs,0],[0,0,1]]); J=(s['J'][4]*scale)@Rz.T; J=J-np.array([0,0,.02])+h+np.array(off); F=(s['F'][4].reshape(9,3)@Rz.T).reshape(27); m=c.add(r); r.dancer(np.ascontiguousarray(J,'f4'),np.ascontiguousarray(F,'f4'),s['S'][4]*0,vec,m,idx+1)
    return f
def ribbonpath(idx,hand_='R',n=22,dt=.028,col='#ff5a78',w=.030,when=lambda t:True):
    from rd import lin
    def f(r,t,i,M):
        if not when(t): return
        q=M.solved[idx]; o=12 if hand_=='R' else 8; k=np.maximum(i-(np.arange(n)*dt*FPS).astype(int),0); p=q['J'][k,o].astype(float); s=np.arange(n)*dt; p[:,2]-=.9*s*s*1.6; p[:,2]=np.maximum(p[:,2],.02); m=r.mat(lin(col),spec=.4,wrap=.5,trans=.5); r.prop(3,frame(A(0,0,0),(0,0,1)),np.concatenate([p,(w*(.35+.65*np.sin(np.pi*np.clip(s/s[-1]+.1,0,1))))[:,None]],1),m,idx+1,4)
    return f
# ---- captions: small serif lettering drawn into the 160x144 picture
_font={}
def text(im,s,x,y,size=11,col=(1,.95,.82),alpha=1.,anchor='mm',font='serif',shadow=.75,track=0):
    from PIL import Image,ImageDraw,ImageFont
    k=(font,size)
    if k not in _font: _font[k]=ImageFont.truetype({'serif':FONT,'bold':FONTB,'ital':FONTI}[font],size*4)
    f=_font[k]; key=(s,k,anchor,track)
    if key not in _font:
        L_=Image.new('L',(640,144*4)); d=ImageDraw.Draw(L_)
        if track:
            w=sum(f.getlength(c) for c in s)+track*4*(len(s)-1); q=320-w/2
            for c in s: d.text((q,288),c,font=f,fill=255,anchor='lm'); q+=f.getlength(c)+track*4
        else: d.text((320 if anchor[0]=='m' else 0,288),s,font=f,fill=255,anchor=anchor)
        _font[key]=np.asarray(L_.resize((160,144),Image.BOX)).astype('f4')/255
    m=_font[key]; m=np.roll(m,(int(y)-72,int(x)-(80 if anchor[0]=='m' else 0)),(0,1)); m=np.clip(m*1.35,0,1)*alpha; sh=np.maximum.reduce([np.roll(m,(1,1),(0,1)),np.roll(m,(1,0),(0,1)),np.roll(m,(0,1),(0,1)),np.roll(m,(-1,0),(0,1)),np.roll(m,(0,-1),(0,1))]); im=im*(1-shadow*sh[...,None]); return im*(1-m[...,None])+np.array(col)*m[...,None]
def caption(M,t0,t1,lines_,y=128,size=11,col=(1,.95,.82),fade_=.5,gap=None,font='serif',track=0):
    gap=gap or size+2
    def f(im,t,cam):
        a=np.clip(min((t-t0)/fade_,(t1-t)/fade_),0,1)
        if a<=0: return im
        a=np.round(a*6)/6
        for i,l in enumerate(lines_): im=text(im,l,80,y+i*gap,size,col,a,font=font,track=track)
        return im
    M.posts.append(f)
import glob
def _pick(*c): 
    for x in c:
        g=glob.glob('/usr/share/fonts/**/'+x,recursive=True)
        if g: return g[0]
D_='/usr/share/fonts/truetype/ebgaramond/'; FONT=D_+'EBGaramond12-AllSC.ttf'; FONTB=D_+'EBGaramond12-Regular.ttf'; FONTI=D_+'EBGaramond12-Italic.ttf'
def light_plot(*K):
    """colour of the stage light over time, from (seconds, red, green, blue) points. It is applied to the palettes, so it costs no tiles"""
    K=np.array(K,float); return lambda t:np.array([np.interp(t,K[:,0],K[:,c]) for c in (1,2,3)])
