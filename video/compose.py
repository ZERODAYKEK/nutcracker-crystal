"""Lays the captured pictures beside the buttons that made them. 1920x1080, 60 fps, straight to yuv420p."""
import sys, os, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[R_+'/show']
import program as PR
CAP=R_+'/build/cap/'; OUT=R_+'/build/video/'; os.makedirs(OUT,exist_ok=True); TICK=8388608; SRC=TICK/140448; W,H=1920,1080; GX,GY,K=36,36,7; PX=GX+160*K+38; PW=W-PX-36; NN=6889
BG=(20,16,26); LINE=(62,50,68); CREAM=(246,235,214); GOLD=(231,184,92); MUTE=(164,150,168); DIM=(140,127,146)
G='/usr/share/fonts/truetype/ebgaramond/'; FT={}
def font(n,s):
    if (n,s) not in FT: FT[n,s]=ImageFont.truetype({'r':G+'EBGaramond12-Regular.ttf','i':G+'EBGaramond12-Italic.ttf','b':G+'EBGaramond12-Bold.otf' if os.path.exists(G+'EBGaramond12-Bold.otf') else '/usr/share/fonts/opentype/ebgaramond/EBGaramond12-Bold.otf','n':'/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Medium.ttf','l':'/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Regular.ttf'}[n],s)
    return FT[n,s]
# ---- colour: BT.709, studio range
M=np.array([[.2126,.7152,.0722],[-.1146,-.3854,.5],[.5,-.4542,-.0458]])
def yuv(a): a=np.asarray(a,np.float32); y=a@M.T.astype('f4'); return np.stack([16+y[...,0]*219/255,128+y[...,1]*224/255,128+y[...,2]*224/255],-1)
_i=np.arange(32768); _c=np.stack([_i&31,_i>>5&31,_i>>10&31],-1); _c=(_c<<3)|(_c>>2); LUT=np.clip(np.round(yuv(_c)),0,255).astype('u1')
class Canvas:
    def __init__(s): s.Y=np.zeros((H,W),'u1'); s.U=np.zeros((H//2,W//2),'u1'); s.V=np.zeros((H//2,W//2),'u1'); s.put(Image.new('RGB',(W,H),BG),0,0)
    def put(s,im,x,y):
        a=yuv(np.asarray(im)); h,w=a.shape[:2]; assert x%2==0 and y%2==0 and h%2==0 and w%2==0,(x,y,w,h); q=np.clip(np.round(a),0,255); s.Y[y:y+h,x:x+w]=q[...,0]; c=a[...,1:].reshape(h//2,2,w//2,2,2).mean((1,3)); c=np.clip(np.round(c),0,255).astype('u1'); s.U[y//2:(y+h)//2,x//2:(x+w)//2]=c[...,0]; s.V[y//2:(y+h)//2,x//2:(x+w)//2]=c[...,1]
    def game(s,fb,k=1.0):
        t=LUT[fb]; 
        if k<1: t=(np.array([16,128,128])+(t-np.array([16,128,128]))*k).round().astype('u1')
        s.Y[GY:GY+144*K,GX:GX+160*K]=np.repeat(np.repeat(t[...,0],K,0),K,1); iy=(np.arange(72*K)*2+1)//K; ix=(np.arange(80*K)*2+1)//K; iy=np.minimum(iy,143); ix=np.minimum(ix,159); c=t[iy][:,ix]; s.U[GY//2:GY//2+72*K,GX//2:GX//2+80*K]=c[...,1]; s.V[GY//2:GY//2+72*K,GX//2:GX//2+80*K]=c[...,2]
    def bytes(s): return b''.join((s.Y.tobytes(),s.U.tobytes(),s.V.tobytes()))
# ---- the pad
SS=4; PADW,PADH=PW-PW%2,168
KEYS=dict(R=1,L=2,U=4,D=8,A=16,B=32,s=64,S=128)
def pad_art():
    """two pictures of the same buttons, up and down, and where each one sits"""
    def art(on):
        im=Image.new('RGB',(PADW*SS,PADH*SS),BG); d=ImageDraw.Draw(im); f=lambda v:tuple(int(x*SS) for x in v); body=(52,43,58) if not on else GOLD; edge=(92,78,98) if not on else (255,226,160); ink=CREAM if not on else (40,26,20); cx,cy,a,b=118,84,25,78
        for k,(dx,dy) in dict(U=(0,-1),D=(0,1),L=(-1,0),R=(1,0)).items():
            x0,x1=(cx-a,cx+a) if dx==0 else ((cx-b,cx-a) if dx<0 else (cx+a,cx+b)); y0,y1=(cy-a,cy+a) if dy==0 else ((cy-b,cy-a) if dy<0 else (cy+a,cy+b)); d.rounded_rectangle(f((x0,y0,x1,y1)),7*SS,fill=body,outline=edge,width=2*SS); mx,my=(x0+x1)/2,(y0+y1)/2; q=9; tri=[(mx+dx*q,my+dy*q),(mx-dx*q*.7+dy*q,my-dy*q*.7+dx*q),(mx-dx*q*.7-dy*q,my-dy*q*.7-dx*q)]; d.polygon([tuple(c*SS for c in p) for p in tri],fill=ink)
        d.rectangle(f((cx-a+1,cy-a+1,cx+a-1,cy+a-1)),fill=(52,43,58))
        for k,x,y in (('B',PADW-170,104),('A',PADW-74,62)): r=43; d.ellipse(f((x-r,y-r,x+r,y+r)),fill=body,outline=edge,width=2*SS); d.text((x*SS,y*SS-2*SS),k,font=font('n',44*SS),fill=ink,anchor='mm')
        for k,x,t in (('s',286,'SELECT'),('S',394,'START')): d.rounded_rectangle(f((x-46,100,x+46,128)),14*SS,fill=body,outline=edge,width=2*SS); d.text((x*SS,146*SS),t,font=font('n',18*SS),fill=MUTE if not on else GOLD,anchor='mm')
        return np.asarray(im.resize((PADW,PADH),Image.LANCZOS)).astype('f4')
    off,on=art(0),art(1); cx,cy,a,b=118,84,25,78; box=dict(U=(cx-a-2,cy-b-2,cx+a+2,cy-a),D=(cx-a-2,cy+a,cx+a+2,cy+b+2),L=(cx-b-2,cy-a-2,cx-a,cy+a+2),R=(cx+a,cy-a-2,cx+b+2,cy+a+2),B=(PADW-216,58,PADW-124,150),A=(PADW-120,16,PADW-28,108),s=(236,96,336,158),S=(344,96,444,158)); return off,on,{k:tuple(int(v) for v in x) for k,x in box.items()}
OFF,ON,BOX=pad_art()
def pad(cv,x,y,level):
    a=OFF.copy()
    for k,v in level.items():
        if v>0: x0,y0,x1,y1=BOX[k]; a[y0:y1,x0:x1]=OFF[y0:y1,x0:x1]*(1-v)+ON[y0:y1,x0:x1]*v
    cv.put(a,x,y)
NAMES=[(4,'Up'),(8,'Down'),(2,'Left'),(1,'Right'),(16,'A'),(32,'B'),(64,'Select'),(128,'Start')]
def keyname(m): return ' + '.join(n for b,n in NAMES if m&b)
def wrap(d,t,f,w):
    o=[]; l=''
    for x in t.split(): 
        q=(l+' '+x).strip()
        if d.textlength(q,font=f)>w and l: o.append(l); l=x
        else: l=q
    return o+[l]
def title(cv,small='in Pokémon Crystal, through the buttons'):
    im=Image.new('RGB',(PW-PW%2,136),BG); d=ImageDraw.Draw(im); d.text((0,0),'The Nutcracker',font=font('r',76),fill=CREAM); d.text((0,88),small,font=font('r',34),fill=GOLD); cv.put(im,PX,GY)
def footer(cv,t='Emulator footage. Not tested on a console yet.'):
    im=Image.new('RGB',(PW-PW%2,34),BG); d=ImageDraw.Draw(im); d.text((0,2),t,font=font('l',26),fill=DIM); cv.put(im,PX,GY+144*K-32)
def heading(cv,label,head,text,segs=None,y=196,h=356):
    """what is happening now, large; segs: [(length, done 0..1)] drawn as one bar"""
    im=Image.new('RGB',(PW-PW%2,h),BG); d=ImageDraw.Draw(im); yy=0; d.text((0,yy),label,font=font('l',26),fill=MUTE); yy+=38
    for l in wrap(d,head,font('r',56),PW-4)[:2]: d.text((-1,yy),l,font=font('r',56),fill=CREAM); yy+=62
    yy+=12
    for l in wrap(d,text,font('l',30),PW-8)[:4]: d.text((0,yy),l,font=font('l',30),fill=(222,206,196)); yy+=39
    if segs: bar(im,segs,h-16)
    cv.put(im,PX,y)
def bar(im,segs,y):
    d=ImageDraw.Draw(im); tot=sum(a for a,_ in segs); g=5; W_=PW-PW%2-g*(len(segs)-1); x=0
    for a,k in segs:
        w=max(3,a/tot*W_); d.rectangle((x,y,x+w,y+7),fill=(62,50,68))
        if k>0: d.rectangle((x,y,x+w*k,y+7),fill=GOLD)
        x+=w+g
def frame_line(cv):
    a=Image.new('RGB',(160*K+8,144*K+8),LINE); cv.put(a,GX-4,GY-4)
class Out:
    def __init__(s,name,fps=60,crf=20,preset='veryfast'):
        s.fin=OUT+name+'.mp4'; s.tmp=OUT+'_'+name+'.tmp.mp4'; s.p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','yuv420p','-s','%dx%d'%(W,H),'-r',str(fps),'-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-i','-','-c:v','libx264','-preset',preset,'-crf',str(crf),'-pix_fmt','yuv420p','-g','120','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',s.tmp],stdin=subprocess.PIPE)
        s.n=0
    def write(s,cv): s.p.stdin.write(cv.bytes()); s.n+=1
    def close(s):
        s.p.stdin.close(); assert s.p.wait()==0; os.replace(s.tmp,s.fin); return s.fin
class Capture:
    def __init__(s,tag='final'): s.meta=np.load(CAP+tag+'_meta.npy'); s.fb=np.memmap(CAP+tag+'.fb','<u2','r',shape=(len(s.meta),144,160)); s.nib=np.memmap(CAP+tag+'.nib','u1','r'); s.head,s.total=np.load(CAP+tag+'_head.npy'); s.phase=s.meta[:,0]; s.show0=int(np.argmax(s.phase==2)); s.epi0=int(np.argmax(s.phase==3)); s.n=len(s.meta); s.tick=s.meta[:,3].copy()
    def nibbles(s,a,b): q=s.nib[a//2:(b+1)//2+1]; o=np.empty(len(q)*2,'u1'); o[0::2]=q>>4; o[1::2]=q&15; return o[a%2:a%2+b-a]
STEPS=[(0,'Clear any old save','Start from nothing: Up + B + Select on the title screen.'),(9.89,'Choose the trainer number','Waiting 477 frames in the intro decides it: D5C0.'),(22.40,'New game: her name is Clara','The clock is set to 11:28 PM. Her trainer number and the time will both run as code.'),(66.9,'Save, and cut the power','Switched off in the middle of the second save. The file is half old, half new.'),(81.42,'Continue anyway','The game trusts the broken save. One step down leads off the map, and the PACK goes wrong.'),(94.6,'Edit memory with the PACK','It lists the game\'s own memory as items. Tossing and swapping them rewrites it.'),(151.96,'Get a Pokémon to hold a letter','SELECT runs an item that should not exist.'),(155.57,'Write the letter','Line 1: THE NUTCRACKER. Line 2 is machine code. The game will run both lines.'),(178.3,'Use TM33 with A + Down held','The game jumps into the letter. From here on, buttons are code.')]
SHOWN=[('00_tuning','Tuning'),('01_overture','Miniature Overture'),('02_march','March'),('03_midnight','Midnight'),('04_snow','Pas de Deux in the Snow'),('04b_sweets','The Kingdom of Sweets'),('05_coffee','Coffee'),('06_tea','Tea'),('07_trepak','Candy Canes'),('08_marzipan','Marzipan'),('09_flowers','Waltz of the Flowers'),('10_sugarplum','Sugar Plum Fairy'),('11_bows','Curtain call')]
NOTES=['The orchestra tunes. The sound arrives through the buttons as well.','Christmas Eve at Clara\'s house, while a toymaker finishes his nutcracker.','The party. Clara gets her nutcracker.','The clock strikes twelve, and the tree starts to grow.','The nutcracker, now a prince, leads Clara through the winter forest.','The Sugar Plum Fairy welcomes them.','Slow and smoky, by lantern light.','Parasols and porcelain.','The Trepak, as fast as the orchestra dares.','The reed flutes, on a cake-shop floor.','Eight flowers and a dewdrop.','A celesta, one dancer, and a window made of sugar lace.','Everyone takes a bow.']
GRID=np.array([[(34,26,42),(120,84,70),(176,132,82),(226,178,96),(250,232,196)][bin(i^15).count('1')] for i in range(16)],'u1')
def commas(n): return f'{n:,}'
def held(cap,i,st):
    """buttons held in this picture, plus any that were only held in pictures a sped-up scene skipped"""
    a=min(st.get('prev',i-1)+1,i); st['prev']=i; return int(np.bitwise_or.reduce(cap.meta[max(a,0):i+1,1]))
def panel_route(cv,cap,i,st):
    """steps, pad, and the last presses"""
    tm=cap.meta[i,3]/8388608; step=max(k for k,s in enumerate(STEPS) if s[0]<=tm+1e-6); m=held(cap,i,st)
    e=[q[0] for q in STEPS]+[181.5]; pr=int(np.clip((tm-e[step])/(e[step+1]-e[step]),0,1)*24)
    if st.get('step')!=(step,pr): heading(cv,'Step %d of %d'%(step+1,len(STEPS)),STEPS[step][1],STEPS[step][2],[(max(e[q+1]-e[q],4),1 if q<step else pr/24 if q==step else 0) for q in range(len(STEPS))]); st['step']=(step,pr)
    if st.get('mask')!=m: pad(cv,PX,GY+538,{k:1. for k,b in KEYS.items() if m&b}); st['mask']=m
    log(cv,cap,i,st,'Presses')
def log(cv,cap,i,st,head):
    if 'runs' not in st:
        ph=cap.meta[:,0]; k=cap.meta[:,1]; e=np.flatnonzero(np.diff(k)!=0)+1; a=np.concatenate([[0],e]); b=np.concatenate([e,[len(k)]]); q=[(int(x),int(y),int(k[x])) for x,y in zip(a,b) if k[x] and ph[x]!=2]; st['runs']=q; st['starts']=np.array([x[0] for x in q])
    n=int(np.searchsorted(st['starts'],i,'right')); cur=st['runs'][n-1] if n else None; held=(min(i+1,cur[1])-cur[0]) if cur else 0; key=(n,held)
    if st.get('logkey')==key: return
    st['logkey']=key; im=Image.new('RGB',(PW-PW%2,234),BG); d=ImageDraw.Draw(im); d.text((0,-2),f'{head}: {n:,}',font=font('l',26),fill=MUTE)
    for r in range(5):
        j=n-1-r
        if j<0: break
        x,y,m=st['runs'][j]; h=held if r==0 else y-x; c=CREAM if r==0 else (MUTE if r<3 else DIM); d.text((0,36+r*39),keyname(m),font=font('n' if r==0 else 'l',33),fill=c); d.text((PW-8,39+r*39),'%d frame%s'%(h,'' if h==1 else 's'),font=font('l',28),fill=c,anchor='ra')
    cv.put(im,PX,GY+538+168+16)
def panel_show(cv,cap,i,st,j):
    """running order, pad, one frame of the stream as an 83 x 83 square"""
    f=i-cap.show0-st['off']; tl=st['tl']; cur=-1
    for k,e in enumerate(tl):
        if f>=e['g0']-20: cur=k
    c_=max(cur,0); e=tl[c_]; pr=int(np.clip((f-e['g0'])/e['n'],0,1)*60)
    if st.get('cur')!=(cur,pr): heading(cv,'%d of %d'%(c_+1,len(tl)),SHOWN[c_][1],NOTES[c_],[(q['n'],1 if k<c_ else pr/60 if k==c_ and cur>=0 else 0) for k,q in enumerate(tl)]); st['cur']=(cur,pr)
    pos=int(cap.meta[i,2]); 
    if j%5==0:                                             # one of the frame's states, twelve times a second
        v=int(cap.nibbles(max(pos-NN,0)+(j*1237)%NN,max(pos-NN,0)+(j*1237)%NN+1)[0])^15; m={'A':v&1,'B':v>>1&1,'s':v>>2&1,'S':v>>3&1}; pad(cv,PX,GY+538,{k:float(x) for k,x in m.items()})
    if j%15==0:
        q=cap.nibbles(max(pos-NN,0),max(pos,NN)).reshape(83,83); cv.put(np.repeat(np.repeat(GRID[q],3,0),3,1)[:248,:248],PX,GY+538+168+10)
    if j%2==0:
        im=Image.new('RGB',(PW-PW%2-268,234),BG); d=ImageDraw.Draw(im); d.text((0,-2),'button states so far',font=font('l',27),fill=MUTE); num(d,-1,32,commas(pos),font('n',54),CREAM,31); d.text((0,104),'411,463 every second',font=font('l',27),fill=MUTE); d.text((0,158),'The square is one frame of them:',font=font('l',25),fill=DIM); d.text((0,190),'6,889 states, 83 by 83.',font=font('l',25),fill=DIM); cv.put(im,PX+268,GY+538+168+16)
def num(d,x,y,t,f,c,w):
    for ch in t:
        cw=w if ch.isdigit() else w*.45; d.text((x+cw/2,y),ch,font=f,fill=c,anchor='ma'); x+=cw
def panel_epi(cv,cap,i,st):
    if st.get('epi') is None:
        heading(cv,'After the show','Back at the Ruins of Alph','The show unloads itself and hands the game back. The researchers have new lines, and those came in through the buttons too.'); st['epi']=1
    m=held(cap,i,st)
    if st.get('mask')!=m: pad(cv,PX,GY+538,{k:1. for k,b in KEYS.items() if m&b}); st['mask']=m
    log(cv,cap,i,st,'Presses')
def fresh(small=None): cv=Canvas(); frame_line(cv); title(cv,*( [small] if small else [])); footer(cv); return cv
def scene(name,cap,a,kind,n,j0=0,speed=1.,fin=0,fout=0,small=None,fps=60,crf=20,extra=None):
    """film frames j0..j0+n of a run that starts at picture a; the emulator's own clock decides which picture is up. kind: route | show | epi"""
    cv=fresh(small); st=dict(tl=PR.timeline()[0],off=SHOW_OFF(cap)); o=Out(name,fps,crf); t0=int(cap.tick[a])
    for j in range(n):
        i=int(np.searchsorted(cap.tick,t0+int((j+j0)*TICK*speed/fps)+64,'right'))-1; k=1.
        if fin: k=min(k,(j+1)/fps/fin)
        if fout: k=min(k,(n-j)/fps/fout)
        cv.game(cap.fb[i],min(k,1)); (panel_route(cv,cap,i,st) if kind=='route' else panel_show(cv,cap,i,st,j+j0) if kind=='show' else panel_epi(cv,cap,i,st))
        if extra: extra(cv,j,n)
        o.write(cv)
    return o.close(),n
_so={}
def SHOW_OFF(cap):
    """pictures between the start of the stream and frame 0 of the player"""
    if 'o' not in _so:
        p=cap.meta[cap.show0:cap.show0+400,2]; k=np.flatnonzero(p>=cap.head)[0]; _so['o']=int(round(k-(p[k]-cap.head)/NN))
    return _so['o']
def preview(cap,items,path):
    ims=[]
    for a,kind in items:
        cv=fresh(); st=dict(tl=PR.timeline()[0],off=SHOW_OFF(cap)); cv.game(cap.fb[a]); (panel_route(cv,cap,a,st) if kind=='route' else panel_show(cv,cap,a,st,0) if kind=='show' else panel_epi(cv,cap,a,st)); ims.append(rgb(cv))
    for i,m in enumerate(ims): m.save(path%i)
def rgb(cv):
    y=cv.Y.astype('f4'); u=np.repeat(np.repeat(cv.U,2,0),2,1).astype('f4')-128; v=np.repeat(np.repeat(cv.V,2,0),2,1).astype('f4')-128; y=(y-16)*255/219; u*=255/224; v*=255/224; return Image.fromarray(np.clip(np.stack([y+1.5748*v,y-.1873*u-.4681*v,y+1.8556*u],-1),0,255).astype('u1'))

# ---- cards
def lines(cv,rows,y=GY,h=1008,w=None):
    """rows: (font, size, colour, text, gap after)"""
    w=PW-PW%2; im=Image.new('RGB',(w,h),BG); d=ImageDraw.Draw(im); yy=0
    for f,z,c,t,g in rows:
        for l in wrap(d,t,font(f,z),w-4): d.text((-1,yy),l,font=font(f,z),fill=c); yy+=int(z*1.22)
        yy+=g
    cv.put(im,PX,y)
def cold_open(cap,name='s0_open',local=205.4,dur=10.2,piece='04_snow',fps=60,cues=(1.6,5.2)):
    tl=PR.timeline()[0]; e=[q for q in tl if q['piece']==piece][0]; off=SHOW_OFF(cap); a=cap.show0+off+e['g0']+int(round(local*SRC)); cv=Canvas(); frame_line(cv); footer(cv); o=Out(name,fps); n=int(dur*fps); R0=[('r',84,CREAM,'This is Pokémon Crystal.',30)]; R1=R0+[('l',40,(222,206,196),'No mods. No patched ROM.',26),('l',40,(222,206,196),'Every picture and every note is a button press.',44)]; R2=R1+[('r',46,GOLD,'It performs The Nutcracker, and it starts from power-on.',0)]; last=None
    for j in range(n):
        t=j/fps; k=min(1,(n-j)/fps/.6); st=0 if t<cues[0] else 1 if t<cues[1] else 2
        if st!=last: lines(cv,(R0,R1,R2)[st],GY+20,940); last=st
        cv.game(cap.fb[a+int(j*SRC/fps)],k); o.write(cv)
    return o.close(),n,a
CREDITS=[('Music','P. I. Tchaikovsky, The Nutcracker Suite, Op. 71a (1892), and the Pas de Deux. Orchestrated here from the 1922 Schirmer piano score, MidiSheetMusic note data, and Cindy Bui\'s Pas de Deux score (MIT).'),('Idea and method','Lazy Chill Zone (Hamlet in Super Mario Bros.), CasualPokePlayer, gifvex and MrWint for Crystal glitches and input streaming, and the pret disassembly.'),('Made with','SameBoy, RGBDS, Blender, LilyPond, FluidSynth, MuseScore General.')]
def outro(name='s9_credits',dur=11.,fps=60):
    cv=Canvas(); im=Image.new('RGB',(W-240,H-200),BG); d=ImageDraw.Draw(im); d.text((0,0),'The Nutcracker',font=font('r',96),fill=CREAM); d.text((2,118),'performed by Pokémon Crystal, through the buttons',font=font('r',44),fill=GOLD); yy=220
    for h,t in CREDITS:
        d.text((0,yy),h,font=font('n',32),fill=MUTE); yy+=44
        for l in wrap(d,t,font('l',34),W-260): d.text((0,yy),l,font=font('l',34),fill=(226,212,202)); yy+=44
        yy+=22
    d.text((0,H-250),'Emulator footage. Not tested on a console yet.',font=font('l',30),fill=DIM); base=np.asarray(im).astype('f4'); bg=np.array(BG,'f4'); o=Out(name,fps); n=int(dur*fps); lastk=None
    for j in range(n):
        k=round(min(1,(j+1)/fps/.8,(n-j)/fps/1.2),2)
        if k!=lastk: cv.put((bg+(base-bg)*k),120,100); lastk=k
        o.write(cv)
    return o.close(),n
def endcard(name,rows,dur=5.,fps=60):
    """a still card: (font, size, colour, text, gap after)"""
    cv=Canvas(); im=Image.new('RGB',(W-240,H-200),BG); d=ImageDraw.Draw(im); yy=60
    for f,z,c,t,g in rows:
        for l in wrap(d,t,font(f,z),W-260): d.text((0,yy),l,font=font(f,z),fill=c); yy+=int(z*1.24)
        yy+=g
    d.text((0,H-250),'Emulator footage. Not tested on a console yet.',font=font('l',30),fill=DIM); base=np.asarray(im).astype('f4'); bg=np.array(BG,'f4'); o=Out(name,fps); n=int(round(dur*fps)); last=None
    for j in range(n):
        k=round(min(1,(j+1)/fps/.5,(n-j)/fps/.8),2)
        if k!=last: cv.put(bg+(base-bg)*k,120,100); last=k
        o.write(cv)
    return o.close(),n
