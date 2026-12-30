"""Original costumes. mats(): NMAT material rows for the renderer; vec(): 64 shape parameters."""
import numpy as np
from rd import lin
SKINS=dict(a='#f0c4a4',b='#d9a07a',c='#a86e4a',d='#7a4a30',e='#e8b48e',f='#5e3822')
HAIR=dict(k='#1a1210',b='#3c2415',r='#6e2c14',g='#c49a50',w='#e8e4dc',s='#8a8278')
class Costume:
    """order of materials: skin hair bodice skirt1 skirt2 leg shoe accent sleeve hat face prop"""
    def __init__(s,skin='a',hair='b',bod='#ffffff',sk1='#ffffff',sk2='#ffffff',leg='#f6d8cc',shoe='#f0b8a8',acc='#d8a838',slv=None,hat='#e8c860',prop='#ffffff',gold=.75,neck=(.70,.60),strap=.0,trim=.02,mid=.0,bodpat=1,**k):
        s.c=lambda h:tuple(lin(h)); sk=lin(SKINS.get(skin,skin)); hr=lin(HAIR.get(hair,hair)); s.k=k; g=s.c; satin=dict(spec=.35,gloss=18,wrap=.25)
        s.m=[dict(col=sk,spec=.10,gloss=12,wrap=.35),dict(col=hr,spec=.35,gloss=26,wrap=.2),dict(col=g(bod),col2=tuple(sk) if bodpat==1 else g(k.get('plate',acc)),pat=bodpat,pp=k.get('bodpp',(neck[0],neck[1],strap,trim,mid,1.0,gold)),**satin),dict(col=g(sk1),col2=g(k.get('sk1b',acc)),pat=k.get('skpat',0),pp=k.get('skpp',()),spec=k.get('skspec',.18),gloss=16,wrap=.3,trans=k.get('trans',.35),cover=k.get('cover',1.)),dict(col=g(sk2),spec=.05,gloss=10,wrap=.4,trans=.5,cover=k.get('cover2',1.)),dict(col=g(leg),col2=g(k.get('leg2',leg)),pat=k.get('legpat',0),pp=k.get('legpp',()),spec=.12,gloss=14,wrap=.3,cover=k.get('coverleg',1.)),dict(col=g(shoe),spec=.45,gloss=22,wrap=.2),dict(col=g(acc),spec=.5,gloss=22,wrap=.2,emis=k.get('accem',0)),dict(col=g(slv or bod),col2=g(k.get('slv2',acc)),pat=k.get('slvpat',0),pp=k.get('slvpp',()),cover=k.get('coverslv',1.),trans=.2,**satin),dict(col=g(hat),col2=g(k.get('hat2',hat)),pat=k.get('hatpat',0),pp=k.get('hatpp',()),spec=k.get('hatspec',.7),gloss=24,wrap=.2,trans=.3,emis=k.get('hatem',0),cover=k.get('coverhat',1.)),dict(col=sk,col2=tuple(hr),pat=2,pp=k.get('face',(0,0)),spec=.10,gloss=12,wrap=.4),dict(col=g(prop),col2=g(k.get('prop2',acc)),pat=k.get('proppat',0),pp=k.get('proppp',()),spec=.25,gloss=16,wrap=.3,trans=.3,cover=k.get('coverprop',1.))]
    def add(s,r):
        i=None
        for m in s.m: j=r.mat(**m); i=j if i is None else i
        return i
    def vec(s,scale,male=0,lod=0):
        k=s.k; v=np.zeros(64,'f4'); v[0]=scale; v[1]=k.get('wid',1.); v[2]=k.get('legk',1.); v[3]=k.get('armk',1.); v[4]=k.get('headk',1.06); v[5]=male; v[6]=k.get('puff',0); v[7]=k.get('shslv',0); v[8]=k.get('collar',0); v[9]=k.get('hairstyle',1); v[10]=k.get('hatt',0); v[11]=k.get('crown',0); v[12]=k.get('veil',.9); v[13]=k.get('sleeve',0); v[14]=k.get('glove',0); v[15]=k.get('bangle',0); v[16]=k.get('legt',0); v[17]=k.get('shoek',1.); v[18]=k.get('skirt',0); v[19]=k.get('sklen',.4); v[20]=k.get('flare',.4); v[21]=k.get('droop',.05); v[22]=k.get('fold',.02); v[23]=k.get('folds',9); v[24]=k.get('petals',0); v[25]=k.get('petlen',.6); v[26]=k.get('sash',0); v[27]=k.get('cape',0); v[28]=k.get('wings',0); v[29]=k.get('gap',1.); v[63]=lod; return v
TUTU=dict(skirt=1,sklen=.44,droop=.05,skpat=4,skpp=(.07,14,.05,.05))
C={}
C['sugar']=lambda:Costume('a','g',bod='#f4a8c8',sk1='#ffd8ea',sk2='#ffb4d4',acc='#ffe08a',hat='#ffe9a0',leg='#ffe4da',shoe='#ffc4d0',hatt=1,mid=.22,sk1b='#e86aa0',**TUTU)
C['clara']=lambda:Costume('e','b',bod='#f2f0ff',sk1='#eef0ff',sk2='#d8dcf8',acc='#6fa0e8',hat='#6fa0e8',leg='#ffe4d6',shoe='#f8c8c4',hatt=5,hairstyle=2,skirt=3,sklen=.66,flare=.30,fold=.022,folds=8,sash=2,sleeve=2,puff=.5,shslv=1,slv='#f2f0ff',neck=(.86,.86),trim=.03,gold=.9,trans=.4)
C['claradress']=lambda:Costume('e','b',bod='#e86a8a',sk1='#f07a98',sk2='#ffd8e0',acc='#fff0f4',hat='#fff0f4',leg='#ffffff',shoe='#30201c',hatt=5,hairstyle=2,skirt=3,sklen=.50,flare=.48,fold=.026,folds=9,sash=2,puff=.6,shslv=1,neck=(.88,.88),trim=.03,gold=1.0,skpat=5,skpp=(.90,.74))
C['prince']=lambda:Costume('a','b',bod='#c8202c',sk1='#c8202c',sk2='#a01820',acc='#f0c850',leg='#f4f2ee',shoe='#201818',slv='#c8202c',hat='#f0c850',hairstyle=0,sleeve=1,shslv=1,bodpat=9,plate='#8c1018',collar=1,skirt=2,sklen=.17,flare=.30,fold=.004,puff=.12,male=1)
C['nutcracker']=lambda:Costume('b','w',bod='#c8202c',sk1='#c8202c',sk2='#a01820',acc='#f4f0e0',leg='#f4f2ee',shoe='#181414',slv='#c8202c',hat='#20284c',prop='#e8b830',hatt=2,hairstyle=0,sleeve=4,shslv=1,bodpat=9,collar=1,skirt=2,sklen=.14,flare=.30,fold=.003,puff=.35,headk=1.35,face=(1,1),glove=1,male=1)
C['soldier']=lambda:Costume('a','k',bod='#2c4cb0',sk1='#2c4cb0',sk2='#203880',acc='#f0f0f0',leg='#f4f2ee',shoe='#181414',slv='#2c4cb0',hat='#20284c',prop='#e8b830',hatt=2,hairstyle=0,sleeve=4,shslv=1,bodpat=9,collar=1,puff=.3,headk=1.25,glove=1,legt=4,male=1)
def snow(i=0): return Costume('aebc'[i%4],'kbrg'[i%4],bod='#e4f2ff',sk1='#f2f9ff',sk2='#c2dcfa',acc='#a8d4ff',hat='#e8f6ff',leg='#f4e8ec',shoe='#e8dcec',hatt=1,mid=.2,sk1b='#8ab8f0',gold=.9,**TUTU)
def romantic(i=0): return Costume('aecb'[i%4],'bkrg'[i%4],bod='#dceaff',sk1='#eaf4ff',sk2='#b4d0f8',acc='#cfe6ff',hat='#f4fbff',leg='#f4e8ec',shoe='#e8dcec',hatt=1,skirt=3,sklen=.62,flare=.42,fold=.030,folds=11,cover=.80,trans=.6,gold=.9)
FL=[('#f07aa8','#ffb8d0','#fff0b0'),('#f49a5c','#ffcf9a','#fff2c0'),('#b58ae8','#dcc4ff','#fff0b0'),('#f2cf4c','#fff0a0','#ffffff')]
def flower(i=0):
    a,b,c=FL[i%4]; return Costume('aebcfd'[i%6],'bkrgkk'[i%6],bod=a,sk1=b,sk2=a,acc=b,hat=a,leg='#f8dcd0',shoe='#f0b8b0',hatt=4,skirt=3,sklen=.60,flare=.42,fold=.030,folds=10,petals=8,petlen=.55,trans=.5,skpat=6,sk1b=a)
C['dew']=lambda:Costume('a','r',bod='#e8407c',sk1='#ff9cc0',sk2='#e8407c',acc='#ffe08a',hat='#ffe9a0',leg='#f8dcd0',shoe='#f0b8b0',hatt=1,skirt=3,sklen=.46,flare=.62,fold=.030,folds=11,petals=7,petlen=.7,trans=.5,skpat=6,sk1b='#e8407c')
def coffee(i=0,lead=True): return Costume('cbd'[i%3],'k',bod='#0f8f86' if lead else '#8a2f6a',sk1='#38b8a8' if lead else '#b04a88',sk2='#0f8f86',acc='#f0bc48',leg='#48c4b4' if lead else '#c0609a',shoe='#f0bc48',hat='#bff0e4' if lead else '#f0c8e0',hatt=8,veil=.95,hairstyle=3,bangle=1,legt=2,neck=(.70,.58),trim=.05,skirt=2,sklen=.12,flare=.35,fold=.004,coverleg=.85,coverhat=.62,gold=.85,sash=1)
def tea(i=0): 
    p=[('#e8504a','#ffd27a'),('#2f9a68','#ffe08a')][i%2]; return Costume('ae'[i%2],'k',bod=p[0],sk1=p[0],sk2='#fff2dc',acc=p[1],leg='#fff2dc',shoe=p[1],slv=p[0],hat='#ff9ab0',hatt=4,hairstyle=1,sleeve=3,shslv=1,neck=(.92,.92),trim=.05,mid=.10,skirt=2,sklen=.36,flare=.34,fold=.008,skpat=5,skpp=(.86,0),gold=.95)
def candy(i=0): 
    p=[('#e0242c','#ffffff'),('#1f9a5a','#ffffff')][i%2]; return Costume('aebd'[i%4],'kbrk'[i%4],bod=p[0],sk1=p[0],sk2=p[0],acc='#ffffff',leg=p[0],leg2=p[1],legpat=3,legpp=(0,1.9,.25,0),shoe='#d8202c' if i%2==0 else '#14703e',slv='#ffffff',slv2=p[0],slvpat=3,slvpp=(0,2.2,.25,0),hat=p[0],hat2='#ffffff',hatpat=3,hatpp=(4,0,.25,0),hatspec=.2,hatt=3,hairstyle=0,sleeve=2,shslv=1,puff=.4,bodpat=3,bodpp=(5,0,.25,0),male=1,skirt=2,sklen=.17,flare=.42,fold=.004,legt=1,gold=1.)
for c in (candy,):
    pass
def marzipan(i=0):
    p=[('#8fd4b8','#f4fff8','#f7a8b8'),('#f7b8a0','#fff6ee','#8fd4b8'),('#b8a8f0','#f8f4ff','#f7d878')][i%3]; return Costume('aeb'[i%3],'gbk'[i%3],bod=p[0],sk1=p[1],sk2=p[0],acc=p[2],hat=p[2],leg='#fff0e8',shoe=p[0],hatt=9,skirt=1,sklen=.40,droop=.10,skpat=4,skpp=(.10,10,.07,.08),sk1b=p[0],gap=1.7,puff=.55,shslv=1,neck=(.82,.80),trim=.03,mid=.16,gold=.95)
def girl(i=0):
    p=[('#4f8fd8','#fff'),('#58b070','#fff'),('#e8b040','#fff'),('#a868c8','#fff'),('#e87848','#fff')][i%5][0]; return Costume('eabcf'[i%5],'grkbk'[i%5],bod=p,sk1=p,sk2='#ffffff',acc='#fff4e8',hat='#fff4e8',leg='#ffffff',shoe='#30201c',hatt=5,hairstyle=4 if i%2 else 2,skirt=3,sklen=.46,flare=.50,fold=.024,folds=9,sash=2,puff=.6,shslv=1,neck=(.88,.88),trim=.03,gold=1.,skpat=5,skpp=(.90,0))
def boy(i=0):
    p=[('#8a2c30','#3a3048'),('#2c5a48','#4a3a2c'),('#34509a','#3a3a44')][i%3]; return Costume('aebf'[i%4],'bkgk'[i%4],bod=p[0],sk1=p[0],leg=p[1],shoe='#1c1412',slv=p[0],acc='#fff4e8',hairstyle=0,sleeve=4,shslv=1,bodpat=9,collar=1,legt=4,puff=.2,male=1)
C['uncle']=lambda:Costume('b','s',bod='#30204a',sk1='#30204a',sk2='#241838',acc='#c8a040',leg='#241c30',shoe='#100c10',slv='#30204a',hat='#14101c',hatspec=.3,hatt=6,hairstyle=0,sleeve=4,shslv=1,bodpat=9,plate='#e8e0d0',collar=1,cape=1.0,prop='#3a2458',skirt=2,sklen=.36,flare=.16,fold=.006,legt=4,face=(0,1),male=1)
C['mouse']=lambda:Costume('#8c8494','#6c6474',bod='#5a3470',sk1='#5a3470',leg='#6c6474',shoe='#4c4454',acc='#f0a0a8',hat='#f0c850',slv='#5a3470',hatt=7,crown=1,hairstyle=0,sleeve=1,shslv=1,bodpat=9,collar=1,cape=.95,prop='#8a2040',legt=4,headk=1.35,wid=1.12,male=1)
def lady(i=0):
    p=['#5a7ab8','#b85a78','#7a9a5a'][i%3]; return Costume('eac'[i%3],'bks'[i%3],bod=p,sk1=p,sk2=p,acc='#ffe8c0',leg='#ffffff',shoe='#30201c',hairstyle=1,skirt=4,sklen=.92,flare=.34,fold=.030,folds=10,sleeve=1,shslv=1,puff=.6,neck=(.78,.80),trim=.03,gold=1.,sash=1,skpat=5,skpp=(.93,.86))
def gent(i=0): return Costume('aeb'[i%3],'ksb'[i%3],plate=['#e8e4dc','#b8c4d8','#d8c8a8'][i%3],bod='#2c2834',sk1='#2c2834',sk2='#2c2834',acc='#f4f0e8',leg='#3c3844',shoe='#100c10',slv='#2c2834',hairstyle=0,sleeve=4,shslv=1,collar=1,bodpat=9,skirt=2,sklen=.34,flare=.14,fold=.004,legt=4,face=(i%2,1),male=1)
