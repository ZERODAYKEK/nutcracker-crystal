// Small software renderer for the ballet: skinned-by-construction dancers, G-buffer, shadow map, floor reflection.
// World: X right, Y away from the audience, Z up, metres. Original code for this project.
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef struct {float x,y,z;} V;
static inline V v(float x,float y,float z){V r={x,y,z};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);} static inline V mad(V a,V b,float s){return v(a.x+b.x*s,a.y+b.y*s,a.z+b.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float len(V a){return sqrtf(dot(a,a));} static inline V nrm(V a){float l=len(a);return l>1e-9f?mul(a,1/l):v(0,0,1);}
static inline V lerp(V a,V b,float t){return v(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t,a.z+(b.z-a.z)*t);}
static inline float clampf(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float mixf(float a,float b,float t){return a+(b-a)*t;}
static inline float sstep(float a,float b,float x){float t=clampf((x-a)/(b-a),0,1);return t*t*(3-2*t);}
#define PI 3.14159265f
#define MAXV 400000
#define MAXT 700000
#define SM 768
typedef struct {V p,n,l;} Vt;                     // position, normal, local (pattern) coordinate
typedef struct {int a,b,c; uint16_t mat; uint8_t two; uint8_t grp;} Tr;
typedef struct {float col[3],col2[3]; float spec,gloss,wrap,trans,emis,cover; int pat; float pp[8];} Mat;
#define MAXM 1024
typedef struct {
  int W,H; float *bg,*bp,*bz,*gl; float *z; Vt *vt; Tr *tr; int nv,nt; Mat mat[MAXM]; int nm;
  V *gn,*gll; int32_t *gm; V eye,cr,cu,cf; float fx,cx,cy; float *sm; V lx,ly,lz; float sx,sy,ss,sz;
  float key[3],kdir[3],fil[3],fdir[3],sky[3],gnd[3],rim[3],rdir[3]; float shk,refl,expo; float *col; float *rc; int nbase; float ambs; float shf[3];
} R;
R*rs_new(int W,int H){R*r=calloc(1,sizeof(R));int n=W*H;r->W=W;r->H=H;r->bg=calloc(n*3,4);r->bp=calloc(n*3,4);r->bz=calloc(n,4);r->gl=calloc(n,4);r->z=calloc(n,4);r->gn=calloc(n,sizeof(V));r->gll=calloc(n,sizeof(V));r->gm=calloc(n,4);r->vt=malloc(sizeof(Vt)*MAXV);r->tr=malloc(sizeof(Tr)*MAXT);r->sm=malloc(SM*SM*4);r->col=calloc(n*3,4);r->rc=calloc(n*4,4);r->expo=1;return r;}
void rs_bg(R*r,const float*c,const float*p,const float*g){int n=r->W*r->H;memcpy(r->bg,c,n*12);if(p)memcpy(r->bp,p,n*12);else for(int i=0;i<n*3;i++)r->bp[i]=1e6f;if(g)memcpy(r->gl,g,n*4);else memset(r->gl,0,n*4);}
void rs_cam(R*r,const float*e,const float*b,float fx,float cx,float cy){r->eye=v(e[0],e[1],e[2]);r->cr=v(b[0],b[1],b[2]);r->cu=v(b[3],b[4],b[5]);r->cf=v(b[6],b[7],b[8]);r->fx=fx;r->cx=cx;r->cy=cy;
  int n=r->W*r->H;for(int i=0;i<n;i++){V p=v(r->bp[i*3],r->bp[i*3+1],r->bp[i*3+2]);float d=dot(sub(p,r->eye),r->cf);r->bz[i]=(fabsf(p.x)>9e5f||d<.01f||(p.x==0&&p.y==0&&p.z==0))?1e-6f:1/d;}}
// lights: 32 floats
void rs_light(R*r,const float*f){memcpy(r->key,f,12);memcpy(r->kdir,f+3,12);memcpy(r->fil,f+6,12);memcpy(r->fdir,f+9,12);memcpy(r->sky,f+12,12);memcpy(r->gnd,f+15,12);memcpy(r->rim,f+18,12);memcpy(r->rdir,f+21,12);r->shk=f[24];r->refl=f[25];r->expo=f[26];r->ambs=f[27];memcpy(r->shf,f+28,12);}
void rs_begin(R*r){r->nv=r->nt=r->nm=0;}
int rs_mat(R*r,const float*f){Mat*m=&r->mat[r->nm];memcpy(m->col,f,12);memcpy(m->col2,f+3,12);m->spec=f[6];m->gloss=f[7];m->wrap=f[8];m->trans=f[9];m->emis=f[10];m->cover=f[11];m->pat=(int)f[12];memcpy(m->pp,f+13,32);return r->nm++;}
static inline int pv(R*r,V p,V n,V l){if(r->nv>=MAXV-1)return 0;Vt*q=&r->vt[r->nv];q->p=p;q->n=n;q->l=l;return r->nv++;}
static inline void pt(R*r,int a,int b,int c,int m,int two,int g){if(r->nt>=MAXT-1)return;Tr*t=&r->tr[r->nt++];t->a=a;t->b=b;t->c=c;t->mat=m;t->two=two;t->grp=g;}
// ---- primitives
typedef struct {V o,x,y,z;} Fr;                    // frame: x right, y forward, z up
static Fr frlerp(Fr a,Fr b,float t){Fr f;f.o=lerp(a.o,b.o,t);f.z=nrm(lerp(a.z,b.z,t));f.x=lerp(a.x,b.x,t);f.x=nrm(mad(f.x,f.z,-dot(f.x,f.z)));f.y=cross(f.z,f.x);return f;}
static V loc(Fr*f,float x,float y,float z){return mad(mad(mad(f->o,f->x,x),f->y,y),f->z,z);}
static V dirv(Fr*f,float x,float y,float z){return mad(mad(mul(f->x,x),f->y,y),f->z,z);}
// loft n rings; ring i has frame f[i], radii a[i] (x) b[i] (y); local coordinate = (angle/2pi, i-parameter u[i], tag)
static void loft(R*r,int n,Fr*f,float*a,float*b,float*u,int seg,int mat,int grp,float tag,int cap,int two){
  int base=r->nv; for(int i=0;i<n;i++){int i0=i?i-1:0,i1=i<n-1?i+1:n-1;float da=a[i1]-a[i0],db=b[i1]-b[i0];float dl=len(sub(f[i1].o,f[i0].o));if(dl<1e-5f)dl=1e-5f;
    for(int s=0;s<seg;s++){float t=2*PI*s/seg,c=cosf(t),q=sinf(t);V p=loc(&f[i],a[i]*c,b[i]*q,0);float sl=(da*c*c+db*q*q)/dl;V nn=nrm(dirv(&f[i],c/fmaxf(a[i],1e-3f)*fminf(a[i],b[i]),q/fmaxf(b[i],1e-3f)*fminf(a[i],b[i]),-sl));pv(r,p,nn,v((float)s/seg,u[i],tag));}}
  for(int i=0;i<n-1;i++)for(int s=0;s<seg;s++){int s1=(s+1)%seg;int A=base+i*seg+s,B=base+i*seg+s1,C=base+(i+1)*seg+s,D=base+(i+1)*seg+s1;pt(r,A,B,D,mat,two,grp);pt(r,A,D,C,mat,two,grp);}
  if(cap&1){int c=pv(r,f[0].o,mul(f[0].z,-1),v(0,u[0],tag));for(int s=0;s<seg;s++)pt(r,c,base+(s+1)%seg,base+s,mat,two,grp);}
  if(cap&2){int c=pv(r,f[n-1].o,f[n-1].z,v(0,u[n-1],tag));int q=base+(n-1)*seg;for(int s=0;s<seg;s++)pt(r,c,q+s,q+(s+1)%seg,mat,two,grp);}}
// tube through centreline points with reference side vector
static void tube(R*r,int n,V*c,float*a,float*b,float*u,V side,int seg,int mat,int grp,float tag,int cap){
  Fr f[64];for(int i=0;i<n;i++){V t=nrm(sub(c[i<n-1?i+1:i],c[i?i-1:i]));f[i].o=c[i];f[i].z=t;V x=mad(side,t,-dot(side,t));if(len(x)<1e-4f)x=mad(v(0,0,1),t,-t.z);f[i].x=nrm(x);f[i].y=cross(f[i].z,f[i].x);}
  loft(r,n,f,a,b,u,seg,mat,grp,tag,cap,0);}
static void ellipsoid(R*r,Fr f,float rx,float ry,float rz,int mat,int grp,float tag,int nu,int nv_){
  int base=r->nv;for(int i=0;i<=nv_;i++){float th=PI*i/nv_;for(int j=0;j<nu;j++){float ph=2*PI*j/nu;float x=sinf(th)*cosf(ph),y=sinf(th)*sinf(ph),z=cosf(th);pv(r,loc(&f,rx*x,ry*y,rz*z),nrm(dirv(&f,x/rx,y/ry,z/rz)),v(x,y,z+tag*10));}}
  for(int i=0;i<nv_;i++)for(int j=0;j<nu;j++){int j1=(j+1)%nu;int A=base+i*nu+j,B=base+i*nu+j1,C=base+(i+1)*nu+j,D=base+(i+1)*nu+j1;pt(r,A,C,D,mat,0,grp);pt(r,A,D,B,mat,0,grp);}}
// surface of revolution: profile (rad,z) n points
static void lathe(R*r,Fr f,int n,const float*rad,const float*z,int seg,int mat,int grp,float tag,int two){
  Fr g[32];float u[32];for(int i=0;i<n;i++){g[i]=f;g[i].o=mad(f.o,f.z,z[i]);u[i]=(float)i/(n-1);}
  int base=r->nv;for(int i=0;i<n;i++){int i0=i?i-1:0,i1=i<n-1?i+1:n-1;float dr=rad[i1]-rad[i0],dz=z[i1]-z[i0];float l=sqrtf(dr*dr+dz*dz)+1e-6f;for(int s=0;s<seg;s++){float t=2*PI*s/seg,c=cosf(t),q=sinf(t);pv(r,loc(&g[i],rad[i]*c,rad[i]*q,0),nrm(dirv(&f,c*dz/l,q*dz/l,-dr/l)),v((float)s/seg,u[i],tag));}}
  for(int i=0;i<n-1;i++)for(int s=0;s<seg;s++){int s1=(s+1)%seg;int A=base+i*seg+s,B=base+i*seg+s1,C=base+(i+1)*seg+s,D=base+(i+1)*seg+s1;pt(r,A,B,D,mat,two,grp);pt(r,A,D,C,mat,two,grp);}}
static void torus(R*r,Fr f,float R0,float r0,int nu,int nw,int mat,int grp){int base=r->nv;for(int i=0;i<nu;i++){float a=2*PI*i/nu;V c=dirv(&f,cosf(a),sinf(a),0);for(int j=0;j<nw;j++){float b=2*PI*j/nw;V n=mad(mul(c,cosf(b)),f.z,sinf(b));pv(r,mad(mad(f.o,c,R0),n,r0),n,v((float)i/nu,(float)j/nw,0));}}
  for(int i=0;i<nu;i++)for(int j=0;j<nw;j++){int i1=(i+1)%nu,j1=(j+1)%nw;int A=base+i*nw+j,B=base+i1*nw+j,C=base+i*nw+j1,D=base+i1*nw+j1;pt(r,A,B,D,mat,0,grp);pt(r,A,D,C,mat,0,grp);}}
// ---- the dancer
static inline float hairf(V l){ // > 0 where the head carries hair (l on the unit sphere, y forward)
  float a=l.z-(.60f-.95f*l.x*l.x-.05f*l.x), b=(l.z>-.38f?.13f:mixf(.13f,-.42f,sstep(-.38f,-.62f,l.z)))-l.y; if(l.y<0&&l.z>-.38f)return .3f; return fmaxf(l.y>0?a:-1,b);}
enum {J_PEL,J_WAI,J_CHE,J_NEC,J_HEA,J_SHL,J_ELL,J_WRL,J_HAL,J_SHR,J_ELR,J_WRR,J_HAR,J_HIL,J_KNL,J_ANL,J_TOL,J_HIR,J_KNR,J_ANR,J_TOR,NJ};
// costume: 64 floats, material slots are ints relative to base
enum {M_SKIN,M_HAIR,M_BOD,M_SK1,M_SK2,M_LEG,M_SHOE,M_ACC,M_SLV,M_HAT,M_FACE,M_PROP,NMAT};
static void limb(R*r,V a,V b,V c,V side,const float*rad,const float*uu,int n,float k,int seg,int mat,int grp,float tag,float flat){
  V p[32];float ra[32],rb[32],u[32];for(int i=0;i<n;i++){float s=uu[i];V q;if(s<.86f)q=lerp(a,b,s);else if(s>1.14f)q=lerp(b,c,s-1);else{float t=(s-.86f)/.28f;V q0=lerp(a,b,.86f),q1=lerp(b,c,.14f);V m=b;q=lerp(lerp(q0,m,t),lerp(m,q1,t),t);}p[i]=q;ra[i]=rad[i]*k;rb[i]=rad[i]*k*flat;u[i]=s;}
  tube(r,n,p,ra,rb,u,side,seg,mat,grp,tag,3);}
void rs_dancer(R*r,const float*J,const float*F,const float*S,const float*C,int m0,int grp){
  // J: NJ*3 joints; F: pelvis,chest,head frames (x,y,z rows) 27; S: skirt state; C: costume parameters
  V j[NJ];for(int i=0;i<NJ;i++)j[i]=v(J[i*3],J[i*3+1],J[i*3+2]);
  Fr fp,fc,fh;Fr*ff[3]={&fp,&fc,&fh};int jo[3]={J_PEL,J_CHE,J_HEA};for(int k=0;k<3;k++){const float*q=F+k*9;ff[k]->x=v(q[0],q[1],q[2]);ff[k]->y=v(q[3],q[4],q[5]);ff[k]->z=v(q[6],q[7],q[8]);ff[k]->o=j[jo[k]];}
  float sc=C[0],wid=C[1],legk=C[2],armk=C[3],headk=C[4];int male=(int)C[5];int m=m0; int lod=(int)C[63]; int sa=lod?8:10, sb=lod?12:16;
  // torso: spine curve pelvis -> neck base
  {static const float tf[12]={-.24f,-.13f,0.f,.14f,.29f,.42f,.55f,.68f,.80f,.90f,.965f,1.06f};
   static const float wf[12]={.050f,.128f,.150f,.132f,.103f,.108f,.128f,.144f,.157f,.146f,.078f,.043f},df[12]={.060f,.098f,.108f,.093f,.077f,.080f,.095f,.104f,.092f,.072f,.054f,.044f},yf[12]={0,-.006f,-.006f,-.002f,.002f,.006f,.012f,.016f,.008f,0,0,0};
   static const float wm[12]={.055f,.124f,.142f,.136f,.126f,.132f,.152f,.172f,.180f,.160f,.086f,.054f},dm[12]={.064f,.098f,.106f,.098f,.092f,.096f,.110f,.118f,.108f,.084f,.062f,.054f};
   Fr f[12];float a[12],b[12],u[12];V p0=j[J_PEL],p1=j[J_NEC];float L=len(sub(p1,p0));V t0=mul(fp.z,L*1.05f),t1=mul(fc.z,L*1.05f);
   for(int i=0;i<12;i++){float t=tf[i];float tc=clampf(t,0,1);float h1=2*t*t*t-3*t*t+1,h2=t*t*t-2*t*t+t,h3=-2*t*t*t+3*t*t,h4=t*t*t-t*t;V p=t<0?mad(p0,fp.z,t*L):t>1?mad(p1,fc.z,(t-1)*L):add(add(mul(p0,h1),mul(t0,h2)),add(mul(p1,h3),mul(t1,h4)));
     Fr q=frlerp(fp,fc,sstep(0,.85f,tc));q.o=p;const float*w=male?wm:wf,*d=male?dm:df;f[i]=q;f[i].o=mad(p,q.y,yf[i]*sc);a[i]=w[i]*sc*wid;b[i]=d[i]*sc*wid;u[i]=t;}
   loft(r,12,f,a,b,u,sb,m+M_BOD,grp,1,3,0);
   // shoulders
   for(int k=0;k<2;k++){Fr e=fc;e.o=mad(lerp(j[k?J_SHR:J_SHL],j[J_NEC],.13f),fc.z,-.012f*sc);float q=(male?.062f:.052f)*sc*armk*(C[6]>0?1.0f+C[6]:1);ellipsoid(r,e,q,q*.95f,q,m+(C[7]>.5f?M_SLV:M_SKIN),grp,2,10,7);}
   // neck
   V nb=mad(j[J_NEC],fc.z,-.035f*sc),hb=mad(mad(j[J_HEA],fh.z,-.062f*sc*headk),fh.y,-.012f*sc);V p[4]={nb,lerp(nb,hb,.35f),lerp(nb,hb,.7f),hb};float q=male?.054f:.038f;float ra[4]={q*1.18f*sc,q*sc,q*.96f*sc,q*1.0f*sc},uu[4]={0,.3f,.6f,1};tube(r,4,p,ra,ra,uu,fc.x,sa,m+(C[8]>.5f?M_BOD:M_SKIN),grp,3,0);}
  // head
  {int nu=lod?14:20,nw=lod?10:14;int base=r->nv;float rx=.074f*sc*headk,ry=.090f*sc*headk,rz=.108f*sc*headk;for(int i=0;i<=nw;i++){float th=PI*i/nw;for(int k=0;k<nu;k++){float ph=2*PI*k/nu;float x=sinf(th)*cosf(ph),y=sinf(th)*sinf(ph),z=cosf(th);float w=1-.24f*sstep(0,-1,z),yy=y+(z<0&&y>0?.10f*y*(-z):0);V l=v(x,y,z);float g=1+.075f*sstep(-.02f,.10f,hairf(l));pv(r,loc(&fh,rx*x*w*g,ry*yy*g,rz*z*g),nrm(dirv(&fh,x/rx,y/ry,z/rz)),l);}}
   for(int i=0;i<nw;i++)for(int k=0;k<nu;k++){int k1=(k+1)%nu;int A=base+i*nu+k,B=base+i*nu+k1,Cc=base+(i+1)*nu+k,D=base+(i+1)*nu+k1;pt(r,A,Cc,D,m+M_FACE,0,grp);pt(r,A,D,B,m+M_FACE,0,grp);}
   Fr e=fh;e.o=loc(&fh,0,.092f*sc*headk,-.012f*sc*headk);ellipsoid(r,e,.012f*sc*headk,.016f*sc*headk,.020f*sc*headk,m+M_SKIN,grp,2,6,5);
   int hs=(int)C[9];if(hs==1||hs==3){e=fh;e.o=loc(&fh,0,-.088f*sc*headk,.055f*sc*headk);ellipsoid(r,e,.046f*sc*headk,.040f*sc*headk,.044f*sc*headk,m+M_HAIR,grp,2,10,7);}
   if(hs==2){ // long loose hair / ponytail that lags
     V a=loc(&fh,0,-.085f*sc*headk,.04f*sc*headk);V d=v(-S[1]*.6f,-S[2]*.6f,-1);V p[6];float ra[6]={.030f,.044f,.046f,.040f,.028f,.008f},rb[6],u[6];for(int i=0;i<6;i++){float t=i/5.f;p[i]=add(mad(a,mul(fh.y,-1),.05f*sc*sinf(t*2.4f)),mul(d,.36f*sc*t));ra[i]*=sc*headk;rb[i]=ra[i]*.6f;u[i]=t;}tube(r,6,p,ra,rb,u,fh.x,8,m+M_HAIR,grp,2,3);}
   if(hs==4){for(int k=-1;k<=1;k+=2){V a=loc(&fh,k*.072f*sc*headk,-.03f*sc*headk,-.02f*sc*headk);V p[5];float ra[5]={.018f,.026f,.026f,.020f,.006f},u[5];for(int i=0;i<5;i++){float t=i/4.f;p[i]=add(mad(a,fh.x,k*.03f*sc*t),v(-S[1]*.12f*t,-S[2]*.12f*t,-.17f*sc*headk*t));ra[i]*=sc*headk;u[i]=t;}tube(r,5,p,ra,ra,u,fh.y,7,m+M_HAIR,grp,2,3);}}
   // hats and head-dresses
   int ht=(int)C[10];Fr h=fh;
   if(ht==1){ // tiara
     for(int k=-3;k<=3;k++){float a=k*.26f;V b=loc(&fh,.076f*sc*headk*sinf(a),.050f*sc*headk*cosf(a)+.012f*sc*headk,.082f*sc*headk-.018f*sc*headk*fabsf(a));Fr c=fh;c.o=b;float hh=(k==0?.052f:k&1?.030f:.040f)*sc*headk;float rr[3]={.012f*sc*headk,.009f*sc*headk,.001f},zz[3]={0,hh*.6f,hh};lathe(r,c,3,rr,zz,5,m+M_HAT,grp,1,1);}}
   if(ht==2){ // tall shako
     h.o=loc(&fh,0,-.004f*sc,.050f*sc*headk);float k=sc*headk;float rr[6]={.092f*k,.092f*k,.088f*k,.100f*k,.100f*k,.001f},zz[6]={0,.02f*k,.10f*k,.19f*k,.20f*k,.205f*k};lathe(r,h,6,rr,zz,14,m+M_HAT,grp,1,1);Fr e=h;e.o=loc(&fh,0,.085f*k,.30f*k);ellipsoid(r,e,.020f*k,.020f*k,.055f*k,m+M_ACC,grp,2,7,6);e.o=loc(&fh,0,.092f*k,.150f*k);ellipsoid(r,e,.026f*k,.010f*k,.030f*k,m+M_PROP,grp,2,7,5);
     float r2[2]={.085f*k,.125f*k},z2[2]={.012f*k,-.006f*k};Fr g=h;g.z=nrm(mad(fh.z,fh.y,.35f));g.y=nrm(mad(fh.y,g.z,-dot(fh.y,g.z)));g.x=cross(g.y,g.z);lathe(r,g,2,r2,z2,14,m+M_PROP,grp,1,1);}
   if(ht==3){ // fur hat
     h.o=loc(&fh,0,0,.045f*sc*headk);float k=sc*headk;float rr[7]={.080f*k,.104f*k,.110f*k,.110f*k,.100f*k,.070f*k,.001f},zz[7]={0,.012f*k,.04f*k,.075f*k,.10f*k,.115f*k,.118f*k};lathe(r,h,7,rr,zz,14,m+M_HAT,grp,1,1);}
   if(ht==4){ // flower wreath
     for(int k=0;k<9;k++){float a=2*PI*k/9;Fr e=fh;e.o=loc(&fh,.080f*sc*headk*cosf(a),.086f*sc*headk*sinf(a)-.004f,.052f*sc*headk+.012f*sc*headk*sinf(a));ellipsoid(r,e,.024f*sc*headk,.024f*sc*headk,.022f*sc*headk,m+(k&1?M_HAT:M_ACC),grp,2,6,5);}}
   if(ht==5){ // big bow
     for(int k=-1;k<=1;k+=2){Fr e;e.o=loc(&fh,k*.040f*sc*headk,-.055f*sc*headk,.105f*sc*headk);e.x=nrm(mad(mul(fh.x,k),fh.z,.45f));e.y=fh.y;e.z=cross(e.x,e.y);ellipsoid(r,e,.050f*sc*headk,.020f*sc*headk,.030f*sc*headk,m+M_HAT,grp,2,8,6);}}
   if(ht==6){ // top hat
     h.o=loc(&fh,0,-.006f*sc,.055f*sc*headk);float k=sc*headk;float rr[7]={.150f*k,.150f*k,.090f*k,.084f*k,.092f*k,.092f*k,.001f},zz[7]={-.004f*k,.004f*k,.008f*k,.10f*k,.19f*k,.195f*k,.196f*k};lathe(r,h,7,rr,zz,16,m+M_HAT,grp,1,1);}
   if(ht==7){ // mouse ears and snout and crown
     float k=sc*headk;for(int q=-1;q<=1;q+=2){Fr e=fh;e.o=loc(&fh,q*.080f*k,-.02f*k,.100f*k);ellipsoid(r,e,.055f*k,.016f*k,.058f*k,m+M_HAIR,grp,2,10,7);e.o=loc(&fh,q*.080f*k,-.008f*k,.100f*k);ellipsoid(r,e,.038f*k,.012f*k,.042f*k,m+M_ACC,grp,2,8,6);}
     Fr e=fh;e.o=loc(&fh,0,.10f*k,-.03f*k);ellipsoid(r,e,.044f*k,.080f*k,.040f*k,m+M_HAIR,grp,2,10,7);e.o=loc(&fh,0,.180f*k,-.022f*k);ellipsoid(r,e,.014f*k,.014f*k,.012f*k,m+M_ACC,grp,2,6,5);
     if(C[11]>.5f)for(int q=0;q<8;q++){float a=2*PI*q/8;Fr c=fh;c.o=loc(&fh,.058f*k*cosf(a),.058f*k*sinf(a)-.01f*k,.098f*k);float rr[3]={.018f*k,.012f*k,.001f},zz[3]={0,.035f*k,.075f*k};lathe(r,c,3,rr,zz,5,m+M_HAT,grp,1,1);}}
   if(ht==8){ // veil: a sheet from the crown down the back
     int nx=8,nz=9,b0=r->nv;V o=loc(&fh,0,-.055f*sc*headk,.085f*sc*headk);V lag=v(-S[1]*1.1f,-S[2]*1.1f,-1);for(int a=0;a<=nz;a++){float t=(float)a/nz;for(int q=0;q<=nx;q++){float s=(q-nx*.5f)/(nx*.5f);float w=(.055f+.20f*t)*sc;V p=mad(mad(add(o,mul(lag,C[12]*sc*t)),fh.x,s*w),fc.y,(-.05f*sinf(t*2.5f)-.03f*(1-s*s)-.02f*sinf(s*9+t*4))*sc);V n=nrm(mad(mul(fc.y,-1),fh.x,.5f*cosf(s*9+t*4)));pv(r,p,n,v(s*.5f+.5f,t,5));}}
     for(int a=0;a<nz;a++)for(int q=0;q<nx;q++){int A=b0+a*(nx+1)+q;pt(r,A,A+1,A+nx+2,m+M_HAT,1,grp);pt(r,A,A+nx+2,A+nx+1,m+M_HAT,1,grp);}}
   if(ht==9){ // toque / chef-like puff crown for confectioners
     h.o=loc(&fh,0,-.02f*sc*headk,.07f*sc*headk);float k=sc*headk;float rr[7]={.074f*k,.076f*k,.080f*k,.096f*k,.098f*k,.070f*k,.001f},zz[7]={0,.03f*k,.05f*k,.075f*k,.11f*k,.14f*k,.146f*k};lathe(r,h,7,rr,zz,14,m+M_HAT,grp,1,1);}
  }
  // arms
  {static const float uu[11]={0,.18f,.4f,.65f,.86f,1.f,1.14f,1.35f,1.6f,1.82f,2.f},rf[11]={.044f,.043f,.038f,.034f,.031f,.030f,.031f,.031f,.027f,.021f,.018f};
   for(int k=0;k<2;k++){int o=k?J_SHR:J_SHL;V a=j[o],b=j[o+1],c=j[o+2],h=j[o+3];V side=nrm(cross(sub(b,a),sub(c,b)));if(len(cross(sub(b,a),sub(c,b)))<1e-5f)side=fc.y;float rr[11];int st=(int)C[13];for(int i=0;i<11;i++){rr[i]=rf[i]*(male?1.28f:1);if(st==2)rr[i]+=.030f*sstep(0,.25f,uu[i])*(1-sstep(.75f,.95f,uu[i]));if(st==3)rr[i]+=.012f+.022f*sstep(1.0f,1.75f,uu[i])*(uu[i]<1.9f);if(st==4)rr[i]+=.010f;}
     limb(r,a,b,c,side,rr,uu,11,sc*armk,sa,m+(st?M_SLV:M_SKIN),grp,4,1);
     V d=sub(h,c);V hs=nrm(cross(d,side));V p[5]={mad(c,d,-.04f),mad(c,d,.22f),mad(c,d,.5f),mad(c,d,.8f),h};float ra[5]={.017f,.024f,.025f,.017f,.006f},rb[5]={.015f,.013f,.012f,.009f,.005f},u[5]={0,.25f,.5f,.8f,1};for(int i=0;i<5;i++){ra[i]*=sc*armk*(male?1.2f:1);rb[i]*=sc*armk*(male?1.2f:1);}tube(r,5,p,ra,rb,u,hs,7,m+(C[14]>.5f?M_ACC:M_SKIN),grp,5,3);
     if(C[15]>.5f){Fr e;e.o=mad(c,sub(b,c),.10f);e.z=nrm(sub(c,b));e.x=side;e.y=cross(e.z,e.x);torus(r,e,.026f*sc,.009f*sc,10,5,m+M_ACC,grp);e.o=lerp(a,b,.62f);e.z=nrm(sub(b,a));e.x=nrm(mad(side,e.z,-dot(side,e.z)));e.y=cross(e.z,e.x);torus(r,e,.040f*sc,.008f*sc,10,5,m+M_ACC,grp);}}}
  // legs
  {static const float uu[13]={0,.12f,.3f,.55f,.86f,1.f,1.14f,1.3f,1.45f,1.6f,1.78f,1.92f,2.f},rf[13]={.076f,.078f,.071f,.059f,.047f,.044f,.043f,.047f,.048f,.043f,.032f,.025f,.024f};int lt=(int)C[16];
   for(int k=0;k<2;k++){int o=k?J_HIR:J_HIL;V a=j[o],b=j[o+1],c=j[o+2],h=j[o+3];V side=cross(sub(b,a),sub(c,b));if(len(side)<2e-4f)side=fp.x;side=nrm(side);float rr[13];for(int i=0;i<13;i++){float u=uu[i];rr[i]=rf[i]*(male?1.12f:1);if(lt==1)rr[i]+=.055f*sstep(.05f,.55f,u)*(1-sstep(1.35f,1.55f,u))+.012f*(u>1.45f);if(lt==2)rr[i]+=.050f*sstep(.1f,.9f,u)*(1-sstep(1.72f,1.9f,u));if(lt==3)rr[i]+=.018f*(1-sstep(.9f,1.2f,u))+.012f*(u>1.18f);if(lt==4)rr[i]+=.022f*sstep(0,.3f,u);}
     limb(r,a,b,c,side,rr,uu,13,sc*legk,sa+1,m+M_LEG,grp,6,1);
     V d=sub(h,c),sd=nrm(sub(c,b));V hl=mad(mad(c,nrm(d),-.030f*sc),sd,.030f*sc);V up=nrm(mad(mul(sd,-1),nrm(d),dot(sd,nrm(d))));V p[6]={mad(hl,nrm(d),-.012f*sc),lerp(hl,h,.12f),lerp(hl,h,.35f),lerp(hl,h,.6f),lerp(hl,h,.85f),h};float ra[6]={.012f,.027f,.029f,.029f,.025f,.012f},rb[6]={.014f,.030f,.034f,.026f,.018f,.012f},u[6]={0,.12f,.35f,.6f,.85f,1};float kk=sc*legk*(male?1.12f:1)*(C[17]>0?C[17]:1);for(int i=0;i<6;i++){ra[i]*=kk;rb[i]*=kk;}V x=nrm(cross(nrm(d),up));tube(r,6,p,ra,rb,u,x,8,m+M_SHOE,grp,7,3);}}
  // skirt
  int sk=(int)C[18];if(sk){float L=C[19]*sc,fl=C[20]+S[0],droop=C[21];int seg=lod?26:44;Fr q=fp;float wz=.10f*sc; // waist ring sits a little above the pelvis centre
    V lag=v(S[1],S[2],0);float lx=dot(lag,q.x),ly=dot(lag,q.y);
    if(sk==1){ // pancake tutu: decorated top plate, ruffles underneath
      int nr=6;for(int layer=0;layer<3;layer++){int base=r->nv;float RR=L*(1-.10f*layer);for(int i=0;i<=nr;i++){float t=(float)i/nr;float rad=mixf(.112f*sc*wid,RR,t);for(int s=0;s<seg;s++){float a=2*PI*s/seg;float c=cosf(a),z=sinf(a);float wob=.010f*sc*t*sinf(a*11+layer*2)+.006f*sc*t*sinf(a*23+1);float tilt=-(c*lx+z*ly)*.55f*t;float zz=wz-layer*(.014f+.020f*t)*C[29]*sc-droop*t*t*sc*(1+.5f*layer)+wob+tilt*sc+S[4]*t*t*sc;float ca=a+S[3]*t;V p=loc(&q,rad*cosf(ca),rad*sinf(ca),zz);float dz=-2*droop*t/(RR)*sc;V n=nrm(dirv(&q,-dz*c+.35f*cosf(a*11+layer*2)*-z,-dz*z+.35f*cosf(a*11+layer*2)*c,1));if(layer==2)n=mul(n,-1);pv(r,p,n,v((float)s/seg,t,8+layer));}}
        for(int i=0;i<nr;i++)for(int s=0;s<seg;s++){int s1=(s+1)%seg;int A=base+i*seg+s,B=base+i*seg+s1,Cc=base+(i+1)*seg+s,D=base+(i+1)*seg+s1;pt(r,A,Cc,D,m+(layer?M_SK2:M_SK1),1,grp);pt(r,A,D,B,m+(layer?M_SK2:M_SK1),1,grp);}}
      Fr e=q;e.o=loc(&q,0,0,.03f*sc);ellipsoid(r,e,.150f*sc*wid,.112f*sc*wid,.085f*sc,m+M_SK2,grp,2,12,6);
    } else { // bell skirts of any length, draped over lifted legs
      int nr=lod?7:10,layers=(sk==3||sk==5)?2:1;float phi[2],bet[2],pw[2];for(int k=0;k<2;k++){int o=k?J_HIR:J_HIL;V d=sub(lerp(j[o+1],j[o+2],.35f),j[o]);float dx=dot(d,q.x),dy=dot(d,q.y),dz=dot(d,q.z);phi[k]=atan2f(dy,dx);bet[k]=atan2f(sqrtf(dx*dx+dy*dy),-dz);pw[k]=1;}
      for(int layer=layers-1;layer>=0;layer--){int base=r->nv;float LL=L*(layer?.93f:1);for(int i=0;i<=nr;i++){float t=(float)i/nr;for(int s=0;s<seg;s++){float a=2*PI*s/seg;float al=fl;float lagd=(cosf(a)*lx+sinf(a)*ly);al-=lagd*.9f*t;for(int k=0;k<2;k++){float d=a-phi[k];while(d>PI)d-=2*PI;while(d<-PI)d+=2*PI;float w=expf(-d*d*(bet[k]>1.f?2.2f:3.2f));float lim=bet[k]+.10f;float g=mixf(al,fmaxf(al,lim),w);al=g;}
            al=clampf(al,-.35f,2.5f);float bend=al*(1-.30f*t*(al>1.0f));if(al>1.2f)bend=al-.55f*(al-1.0f)*t*t;float c=cosf(a),z=sinf(a);float fold=C[22]*sc*t*(sinf(a*C[23]+layer+S[3]*2)+.45f*sinf(a*C[23]*2.1f+1.3f));float r0=(.104f+.040f*sstep(0,.22f,t))*sc*wid;float rr=r0+LL*t*sinf(bend)+fold;float zz=wz-LL*t*cosf(bend)*(1-S[4]*.3f*t);float ca=a+S[3]*t;V p=loc(&q,rr*cosf(ca),rr*sinf(ca)*.94f,0);p=mad(p,mad(mul(q.z,1-.75f*t),v(0,0,1),.75f*t),zz);
            float fd=C[22]*C[23]*2.2f*t*cosf(a*C[23]+layer+S[3]*2)/(.10f+rr/sc);V n=dirv(&q,cosf(ca)*cosf(bend)+fd*sinf(ca),sinf(ca)*cosf(bend)-fd*cosf(ca),sinf(bend));pv(r,p,nrm(n),v((float)s/seg,t,8+layer));}}
        for(int i=0;i<nr;i++)for(int s=0;s<seg;s++){int s1=(s+1)%seg;int A=base+i*seg+s,B=base+i*seg+s1,Cc=base+(i+1)*seg+s,D=base+(i+1)*seg+s1;pt(r,A,Cc,D,m+(layer?M_SK2:M_SK1),1,grp);pt(r,A,D,B,m+(layer?M_SK2:M_SK1),1,grp);}}
      if(C[24]>.5f){ // apron / petal overskirt
        int np=(int)C[24];for(int k=0;k<np;k++){float a0=2*PI*k/np+S[3]*.5f;int b0=r->nv;for(int i=0;i<=5;i++){float t=i/5.f;float w=sinf(clampf(t*1.05f,0,1)*PI*.92f+.12f)*.5f*(2*PI/np)*1.25f;for(int s=0;s<=4;s++){float a=a0+(s-2)/2.f*w;float al=fl+.16f+.25f*t;for(int kk=0;kk<2;kk++){float d=a-phi[kk];while(d>PI)d-=2*PI;while(d<-PI)d+=2*PI;al=mixf(al,fmaxf(al,bet[kk]+.2f),expf(-d*d*2.6f));}float LL=L*C[25];float r0=.112f*sc*wid;float rr=r0+LL*t*sinf(al)+.012f*sc*(1-fabsf(s-2)/2.f);float zz=wz+.012f*sc-LL*t*cosf(al);V p=loc(&q,rr*cosf(a),rr*sinf(a)*.94f,0);p=mad(p,mad(mul(q.z,1-.75f*t),v(0,0,1),.75f*t),zz);V n=dirv(&q,cosf(a)*cosf(al)+(s-2)*.22f*-sinf(a),sinf(a)*cosf(al)+(s-2)*.22f*cosf(a),sinf(al)*.8f+.2f);pv(r,p,nrm(n),v(s/4.f,t,12));}}
          for(int i=0;i<5;i++)for(int s=0;s<4;s++){int A=b0+i*5+s;pt(r,A,A+5,A+6,m+M_ACC,1,grp);pt(r,A,A+6,A+1,m+M_ACC,1,grp);}}}
    }
    // sash
    if(C[26]>.5f){Fr e=q;float rr[4]={.106f*sc*wid,.112f*sc*wid,.110f*sc*wid,.103f*sc*wid},zz[4]={.075f*sc,.09f*sc,.115f*sc,.13f*sc};lathe(r,e,4,rr,zz,14,m+M_ACC,grp,1,1);if(C[26]>1.5f)for(int k=-1;k<=1;k+=2){Fr b;b.o=loc(&q,k*.055f*sc,-.105f*sc,.11f*sc);b.x=nrm(mad(mul(q.x,k),q.z,.3f));b.y=q.y;b.z=cross(b.x,b.y);ellipsoid(r,b,.065f*sc,.026f*sc,.042f*sc,m+M_ACC,grp,2,8,6);}}
  }
  // cape
  if(C[27]>.5f){int nx=10,nz=9,b0=r->nv;float LL=C[27]*sc;for(int a=0;a<=nz;a++){float t=(float)a/nz;V o=mad(j[J_NEC],fc.z,-.03f*sc);for(int q=0;q<=nx;q++){float s=(q-nx*.5f)/(nx*.5f);float w=(.13f+.16f*t)*sc*wid;V p=mad(mad(o,fc.x,s*w),fc.y,(-.075f-.10f*t-.02f*sinf(s*8))*sc*(1-.25f*s*s));p=add(p,mul(v(-S[1]*1.2f,-S[2]*1.2f,-1),LL*t));p.z-=.0f;V n=nrm(mad(mul(fc.y,-1),fc.x,.5f*s+.35f*cosf(s*8)));pv(r,p,n,v(s*.5f+.5f,t,5));}}
    for(int a=0;a<nz;a++)for(int q=0;q<nx;q++){int A=b0+a*(nx+1)+q;pt(r,A,A+1,A+nx+2,m+M_PROP,1,grp);pt(r,A,A+nx+2,A+nx+1,m+M_PROP,1,grp);}}
  // wings
  if(C[28]>.5f)for(int k=-1;k<=1;k+=2)for(int h=0;h<2;h++){int b0=r->nv;V o=loc(&fc,k*.03f*sc,-.08f*sc,.06f*sc);float bl=C[28]*sc*(h?.62f:1),an=(h?-.45f:.62f)+S[5]*.3f;V ax=nrm(dirv(&fc,k*cosf(an),-.35f,sinf(an))),up=nrm(cross(ax,mul(fc.y,k)));for(int i=0;i<=7;i++){float t=i/7.f;float w=bl*.30f*sinf(PI*powf(t,.7f)*.96f+.05f);for(int s=-1;s<=1;s++)pv(r,mad(mad(o,ax,bl*t),up,w*s+.05f*bl*t),mul(fc.y,-1),v(s*.5f+.5f,t,13));}for(int i=0;i<7;i++)for(int s=0;s<2;s++){int A=b0+i*3+s;pt(r,A,A+3,A+4,m+M_PROP,1,grp);pt(r,A,A+4,A+1,m+M_PROP,1,grp);}}
}
// props: kind 0 ellipsoid,1 lathe(profile),2 torus,3 tube; frame 12 floats
void rs_prop(R*r,int kind,const float*f,const float*p,int np,int mat,int grp,int seg){Fr q;q.o=v(f[0],f[1],f[2]);q.x=v(f[3],f[4],f[5]);q.y=v(f[6],f[7],f[8]);q.z=v(f[9],f[10],f[11]);
  if(kind==0)ellipsoid(r,q,p[0],p[1],p[2],mat,grp,2,seg,seg*2/3);
  if(kind==1){int n=np/2;lathe(r,q,n,p,p+n,seg,mat,grp,1,1);}
  if(kind==2)torus(r,q,p[0],p[1],seg,8,mat,grp);
  if(kind==3){int n=np/4;V c[64];float a[64],u[64];for(int i=0;i<n&&i<64;i++){c[i]=v(p[i*4],p[i*4+1],p[i*4+2]);a[i]=p[i*4+3];u[i]=(float)i/(n-1);}tube(r,n,c,a,a,u,q.x,seg,mat,grp,1,3);}
  if(kind==4){float hx=p[0],hy=p[1],hz=p[2];for(int ax=0;ax<3;ax++)for(int sg=-1;sg<=1;sg+=2){V n=ax==0?q.x:ax==1?q.y:q.z,a=ax==0?q.y:ax==1?q.z:q.x,b=ax==0?q.z:ax==1?q.x:q.y;float hn=ax==0?hx:ax==1?hy:hz,ha=ax==0?hy:ax==1?hz:hx,hb=ax==0?hz:ax==1?hx:hy;V c=mad(q.o,n,sg*hn);int i0=pv(r,mad(mad(c,a,-ha),b,-hb),mul(n,sg),v(0,0,ax));pv(r,mad(mad(c,a,ha),b,-hb),mul(n,sg),v(1,0,ax));pv(r,mad(mad(c,a,ha),b,hb),mul(n,sg),v(1,1,ax));pv(r,mad(mad(c,a,-ha),b,hb),mul(n,sg),v(0,1,ax));pt(r,i0,i0+1,i0+2,mat,1,grp);pt(r,i0,i0+2,i0+3,mat,1,grp);}}
  if(kind==5){ // half-disc fan: p0 radius, p1 half-angle, folds p2
    int n=14,b0=r->nv;pv(r,q.o,q.y,v(.5f,0,1));for(int i=0;i<=n;i++){float a=-p[1]+2*p[1]*i/n;V d=dirv(&q,sinf(a),(i&1?.06f:-.06f),cosf(a));pv(r,mad(q.o,d,p[0]),nrm(mad(q.y,q.x,(i&1?.5f:-.5f))),v((float)i/n,1,1));}for(int i=0;i<n;i++)pt(r,b0,b0+1+i,b0+2+i,mat,1,grp);}
}
void rs_mesh(R*r,const float*vp,const float*vn,const float*vl,int nv,const int*tri,int nt,const float*f,int mat,int two,int grp){Fr q;q.o=v(f[0],f[1],f[2]);q.x=v(f[3],f[4],f[5]);q.y=v(f[6],f[7],f[8]);q.z=v(f[9],f[10],f[11]);int b=r->nv;for(int i=0;i<nv;i++)pv(r,loc(&q,vp[i*3],vp[i*3+1],vp[i*3+2]),nrm(dirv(&q,vn[i*3],vn[i*3+1],vn[i*3+2])),v(vl[i*3],vl[i*3+1],vl[i*3+2]));for(int i=0;i<nt;i++)pt(r,b+tri[i*3],b+tri[i*3+1],b+tri[i*3+2],mat,two,grp);}
// ---- rasteriser
static const uint8_t TH[36]={0,20,9,29,4,24, 27,13,33,16,31,11, 7,23,2,22,6,26, 30,18,34,12,35,15, 3,25,8,28,1,21, 32,14,19,10,17,5};
typedef struct{float x,y,w;}P2;
static void raster(R*r,int mirror){int W=r->W,H=r->H;static P2 *sp=0;static int cap=0;if(cap<r->nv){cap=r->nv+1000;sp=realloc(sp,cap*sizeof(P2));}
  for(int i=0;i<r->nv;i++){V p=r->vt[i].p;if(mirror)p.z=-p.z;V d=sub(p,r->eye);float z=dot(d,r->cf);if(z<.05f){sp[i].w=-1;continue;}float w=1/z;sp[i].w=w;sp[i].x=r->cx+r->fx*dot(d,r->cr)*w;sp[i].y=r->cy-r->fx*dot(d,r->cu)*w;}
  for(int t=0;t<r->nt;t++){Tr*q=&r->tr[t];P2 a=sp[q->a],b=sp[q->b],c=sp[q->c];if(a.w<0||b.w<0||c.w<0)continue;float A=(b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);if(fabsf(A)<1e-7f)continue;int back=mirror?A<0:A>0; if(back&&!q->two)continue;
    float x0=fminf(a.x,fminf(b.x,c.x)),x1=fmaxf(a.x,fmaxf(b.x,c.x)),y0=fminf(a.y,fminf(b.y,c.y)),y1=fmaxf(a.y,fmaxf(b.y,c.y));int ix0=(int)ceilf(x0-.5f),ix1=(int)floorf(x1-.5f),iy0=(int)ceilf(y0-.5f),iy1=(int)floorf(y1-.5f);if(ix0<0)ix0=0;if(iy0<0)iy0=0;if(ix1>=W)ix1=W-1;if(iy1>=H)iy1=H-1;if(ix0>ix1||iy0>iy1)continue;
    float iA=1/A;Mat*m=&r->mat[q->mat];int cov=(int)(m->cover*36+.5f);Vt*va=&r->vt[q->a],*vb=&r->vt[q->b],*vc=&r->vt[q->c];
    for(int y=iy0;y<=iy1;y++){float py=y+.5f;float px=ix0+.5f;float wb=((px-a.x)*(c.y-a.y)-(py-a.y)*(c.x-a.x))*iA,wc=((b.x-a.x)*(py-a.y)-(b.y-a.y)*(px-a.x))*iA;float dwb=(c.y-a.y)*iA,dwc=-(b.y-a.y)*iA;int o=y*W+ix0;
      for(int x=ix0;x<=ix1;x++,o++,wb+=dwb,wc+=dwc){float wa=1-wb-wc;if(wa<0||wb<0||wc<0)continue;float w=wa*a.w+wb*b.w+wc*c.w;if(w<=r->z[o])continue;if(cov<36&&TH[(y%6)*6+x%6]>=cov)continue;r->z[o]=w;
        V n=add(add(mul(va->n,wa),mul(vb->n,wb)),mul(vc->n,wc));if(back)n=mul(n,-1);r->gn[o]=n;r->gll[o]=add(add(mul(va->l,wa),mul(vb->l,wb)),mul(vc->l,wc));r->gm[o]=q->mat|(back<<16)|(q->grp<<20);}}}}
static void shadowmap(R*r){for(int i=0;i<SM*SM;i++)r->sm[i]=-1e9f;V l=nrm(v(r->kdir[0],r->kdir[1],r->kdir[2]));V x=nrm(cross(v(0,1,0.001f),l));V y=cross(l,x);r->lx=x;r->ly=y;r->lz=l;float x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(int i=0;i<r->nv;i++){float a=dot(r->vt[i].p,x),b=dot(r->vt[i].p,y);if(a<x0)x0=a;if(a>x1)x1=a;if(b<y0)y0=b;if(b>y1)y1=b;}if(x1<x0){r->ss=0;return;}float s=fmaxf(x1-x0,y1-y0)+.2f;r->ss=SM/s;r->sx=x0-.1f;r->sy=y0-.1f;
  for(int t=0;t<r->nt;t++){Tr*q=&r->tr[t];Mat*m=&r->mat[q->mat];if(m->emis>.5f)continue;int cov=(int)(m->cover*36+.5f);V p[3]={r->vt[q->a].p,r->vt[q->b].p,r->vt[q->c].p};float X[3],Y[3],Z[3];for(int k=0;k<3;k++){X[k]=(dot(p[k],x)-r->sx)*r->ss;Y[k]=(dot(p[k],y)-r->sy)*r->ss;Z[k]=dot(p[k],l);}float A=(X[1]-X[0])*(Y[2]-Y[0])-(Y[1]-Y[0])*(X[2]-X[0]);if(fabsf(A)<1e-6f)continue;float iA=1/A;
    int ix0=(int)ceilf(fminf(X[0],fminf(X[1],X[2]))-.5f),ix1=(int)floorf(fmaxf(X[0],fmaxf(X[1],X[2]))-.5f),iy0=(int)ceilf(fminf(Y[0],fminf(Y[1],Y[2]))-.5f),iy1=(int)floorf(fmaxf(Y[0],fmaxf(Y[1],Y[2]))-.5f);if(ix0<0)ix0=0;if(iy0<0)iy0=0;if(ix1>=SM)ix1=SM-1;if(iy1>=SM)iy1=SM-1;
    for(int yy=iy0;yy<=iy1;yy++)for(int xx=ix0;xx<=ix1;xx++){float px=xx+.5f,py=yy+.5f;float wb=((px-X[0])*(Y[2]-Y[0])-(py-Y[0])*(X[2]-X[0]))*iA,wc=((X[1]-X[0])*(py-Y[0])-(Y[1]-Y[0])*(px-X[0]))*iA,wa=1-wb-wc;if(wa<0||wb<0||wc<0)continue;if(cov<36&&TH[(yy%6)*6+xx%6]>=cov)continue;float z=wa*Z[0]+wb*Z[1]+wc*Z[2];float*s0=&r->sm[yy*SM+xx];if(z>*s0)*s0=z;}}}
static float shadow(R*r,V p,float bias,float rad,int n){if(r->ss<=0)return 1;float X=(dot(p,r->lx)-r->sx)*r->ss,Y=(dot(p,r->ly)-r->sy)*r->ss,Z=dot(p,r->lz)+bias;if(X<-rad*r->ss||Y<-rad*r->ss||X>SM+rad*r->ss||Y>SM+rad*r->ss)return 1;static const float D[13][2]={{0,0},{.5f,.1f},{-.35f,.4f},{-.3f,-.5f},{.4f,-.45f},{.95f,-.1f},{.6f,.75f},{-.1f,.98f},{-.8f,.55f},{-.95f,-.15f},{-.55f,-.8f},{.15f,-.95f},{.8f,-.6f}};int lit=0;for(int i=0;i<n;i++){int x=(int)(X+D[i][0]*rad*r->ss),y=(int)(Y+D[i][1]*rad*r->ss);if(x<0||y<0||x>=SM||y>=SM){lit++;continue;}lit+=r->sm[y*SM+x]<=Z;}return (float)lit/n;}
static inline float hash2(float a,float b){float s=sinf(a*127.1f+b*311.7f)*43758.5453f;return s-floorf(s);}
static void pattern(Mat*m,V l,float*c,float*spec,float*emis){float*p=m->pp;switch(m->pat){
  case 0:break;
  case 1:{ // torso: u=azimuth (0 right,.25 front), v=height. pp: neckline front, back, strap, trim, midline stripe
    float a=l.x*2*PI,s=sinf(a),cx=cosf(a);float top=mixf(p[1],p[0],s*.5f+.5f)-.035f*(s>0)*(1-fabsf(cx))*p[5];int bare=l.y>top;if(p[2]>0&&bare&&fabsf(fabsf(cx)-.62f)<p[2]&&l.y<.97f)bare=0;if(bare){c[0]=m->col2[0];c[1]=m->col2[1];c[2]=m->col2[2];*spec=.12f;}else{if(l.y>top-p[3]&&p[3]>0){c[0]=c[0]*.3f+.7f*p[6];c[1]=c[1]*.3f+.7f*p[6]*.85f;c[2]=c[2]*.3f+.7f*p[6]*.5f;}else if(p[4]>0&&s>0&&fabsf(cx)<p[4]){c[0]=c[0]*.45f+.55f*p[6];c[1]=c[1]*.45f+.5f*p[6]*.85f;c[2]=c[2]*.45f+.5f*p[6]*.55f;}}break;}
  case 2:{ // face: l is the unit sphere point
    if(hairf(l)>0){float k=.80f+.35f*fabsf(sinf(l.x*9+l.z*5));c[0]=m->col2[0]*k;c[1]=m->col2[1]*k;c[2]=m->col2[2]*k;*spec=.30f;break;}
    float ax=fabsf(l.x);float ex=(ax-.35f)/.150f,ez=(l.z-.02f+.10f*(ax-.35f))/.078f;float e=ex*ex+ez*ez;
    if(e<1&&l.y>0){c[0]=.030f;c[1]=.018f;c[2]=.016f;float hx=(l.x>0?l.x-.37f:l.x+.33f);if(hx*hx+(l.z-.045f)*(l.z-.045f)<.0007f){c[0]=c[1]=c[2]=.75f;}*spec=.2f;}
    else if(ax>.17f&&ax<.54f&&fabsf(l.z-.185f+(ax-.34f)*(ax-.34f)*.9f)<.024f){for(int i=0;i<3;i++)c[i]=mixf(c[i],m->col2[i],.70f);}
    else{float q=(ax-.50f)*(ax-.50f)*13+(l.z+.24f)*(l.z+.24f)*18;float k=.38f*expf(-q);c[0]=mixf(c[0],.80f,k);c[1]=mixf(c[1],.22f,k);c[2]=mixf(c[2],.20f,k);float lz=(l.z+.47f)/.055f,lx=l.x/.18f;if(l.y>0&&lz*lz+lx*lx<1){c[0]=.55f;c[1]=.055f;c[2]=.075f;}}
    if(p[0]>0&&ax<.42f&&l.z<-.42f&&l.y>.1f){c[0]=c[1]=c[2]=.9f;} // beard
    if(p[1]>0&&l.y>.2f&&fabsf(l.z+.36f-.25f*ax*ax)<.055f&&ax<.40f&&ax>.03f){c[0]=c[1]=c[2]=.03f;} // moustache
    break;}
  case 3:{float s=sinf((l.x*p[0]+l.y*p[1])*2*PI);float k=sstep(-p[2],p[2],s-p[3]);for(int i=0;i<3;i++)c[i]=mixf(c[i],m->col2[i],k);break;}   // stripes
  case 4:{ // tutu plate: radial trims and rim band
    float rr=l.y;float k=0;if(rr>1-p[0])k=1;float seg=l.x*p[1];seg-=floorf(seg);if(rr>.42f&&fabsf(seg-.5f)<p[2]*(1.3f-rr))k=fmaxf(k,.9f);float d=rr-.62f;if(p[3]>0&&(d*d*60+(seg-.5f)*(seg-.5f)*18)<p[3])k=1;for(int i=0;i<3;i++)c[i]=mixf(c[i],m->col2[i],k);*spec=mixf(*spec,.6f,k);break;}
  case 5:{ // skirt with hem bands
    float k=sstep(p[0]-.012f,p[0]+.012f,l.y);if(p[1]>0&&l.y>p[1]&&l.y<p[1]+.045f)k=1;for(int i=0;i<3;i++)c[i]=mixf(c[i],m->col2[i],k);break;}
  case 6:{float k=sstep(0,1,l.y);for(int i=0;i<3;i++)c[i]=mixf(c[i],m->col2[i],k);break;}                         // gradient along v
  case 7:{ // dots / florals
    float u=l.x*p[0],w=l.y*p[1];float fu=u-floorf(u)-.5f,fw=w-floorf(w)-.5f;if(((int)floorf(w))&1){fu=u+.5f-floorf(u+.5f)-.5f;}if(fu*fu+fw*fw<p[2]*p[2])for(int i=0;i<3;i++)c[i]=m->col2[i];break;}
  case 8:{int k=(int)floorf(l.x*p[0])+(int)floorf(l.y*p[1]);if(k&1)for(int i=0;i<3;i++)c[i]=m->col2[i];break;}       // checks
  case 9:{ // military jacket: front plate with frogging and belt
    float a=l.x*2*PI,s=sinf(a),cx=cosf(a);if(l.y>.94f)break;if(l.y>.18f&&l.y<.25f){c[0]=.75f;c[1]=.55f;c[2]=.12f;*spec=.7f;}else if(s>.55f&&l.y>.25f){float b=l.y*13;b-=floorf(b);if(b<.34f&&fabsf(cx)<.62f){c[0]=.80f;c[1]=.60f;c[2]=.16f;*spec=.6f;}else if(fabsf(cx)<.70f)for(int i=0;i<3;i++)c[i]=m->col2[i];}break;}
  case 10:{for(int i=0;i<3;i++)c[i]*=.82f+.36f*hash2(floorf(l.x*p[0]),floorf(l.y*p[1]));break;}                    // fur / noise
  }}
static void shade(R*r,int o,float w,float px,float py,float*out,int mirror){Mat*m=&r->mat[r->gm[o]&0xFFFF];V n=nrm(r->gn[o]);if(mirror)n.z=n.z;V d=add(r->cf,add(mul(r->cr,(px-r->cx)/r->fx),mul(r->cu,-(py-r->cy)/r->fx)));V p=mad(r->eye,d,1/w);V vv=nrm(sub(r->eye,p));if(mirror){p.z=-p.z;vv.z=-vv.z;}
  float c[3]={m->col[0],m->col[1],m->col[2]};float spec=m->spec,em=m->emis;if(m->pat)pattern(m,r->gll[o],c,&spec,&em);
  if(em>.99f){for(int i=0;i<3;i++)out[i]=c[i]*em;return;}
  V L=r->lz;float nl=dot(n,L);float sh=mirror?1:shadow(r,p,.030f,.012f,5);float wr=m->wrap;float dk=clampf((nl+wr)/(1+wr),0,1)*(nl>0?mixf(.12f,1,sh):.6f);float tr=m->trans*clampf(-nl,0,1);V F=nrm(v(r->fdir[0],r->fdir[1],r->fdir[2]));float df=clampf((dot(n,F)+.3f)/1.3f,0,1);float up=n.z*.5f+.5f;
  V h=nrm(add(L,vv));float sp=spec*powf(clampf(dot(n,h),0,1),m->gloss)*sh;float fr=1-clampf(fabsf(dot(n,vv)),0,1);V Rr=nrm(v(r->rdir[0],r->rdir[1],r->rdir[2]));float rk=powf(fr,2.2f)*clampf(dot(n,Rr)*.7f+.35f,0,1);float ao=mixf(1,clampf(.55f+p.z*.55f,.55f,1),r->ambs);
  for(int i=0;i<3;i++){float a=mixf(r->gnd[i],r->sky[i],up)*ao;out[i]=c[i]*(a+r->key[i]*(dk+tr)+r->fil[i]*df)+r->key[i]*sp+r->rim[i]*rk*(.35f+.65f*fminf(1,c[i]*1.6f))+c[i]*em;}}
// fx: particles nf*8 floats: x,y,z,radius(m),r,g,b,soft
void rs_render(R*r,float*out,const float*fx,int nf,float*cover){int W=r->W,H=r->H,n=W*H;shadowmap(r);
  // reflection
  int doref=r->refl>0;if(doref){for(int i=0;i<n;i++)r->z[i]=r->gl[i]>0?1e-7f:1e9f;raster(r,1);for(int o=0;o<n;o++){float*q=r->rc+o*4;if(r->gl[o]>0&&r->z[o]>1e-6f){shade(r,o,r->z[o],o%W+.5f,o/W+.5f,q,1);q[3]=1;}else q[0]=q[1]=q[2]=q[3]=0;}}
  memcpy(r->z,r->bz,n*4);for(int i=0;i<n;i++)r->gm[i]=-1;raster(r,0);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int o=y*W+x;float*c=r->col+o*3;if(r->gm[o]>=0){shade(r,o,r->z[o],x+.5f,y+.5f,c,0);}else{float*b=r->bg+o*3;float s=1;V p=v(r->bp[o*3],r->bp[o*3+1],r->bp[o*3+2]);if(r->shk>0&&r->bz[o]>1e-5f){float ht=clampf(p.z,0,3);s=shadow(r,p,.02f,.050f,13);s=mixf(1-r->shk,1,s);
          // contact darkening straight below the bodies is covered by the soft map above
        }for(int i=0;i<3;i++)c[i]=b[i]*(s+(1-s)*r->shf[i]);if(doref&&r->gl[o]>0){float k=0,q[3]={0,0,0};for(int d=-2;d<=2;d++){int yy=y+d*2;if(yy<0||yy>=H)continue;float*e=r->rc+(yy*W+x)*4;q[0]+=e[0];q[1]+=e[1];q[2]+=e[2];k+=e[3];}k/=5;for(int i=0;i<3;i++)q[i]/=5;float g=r->refl*r->gl[o];for(int i=0;i<3;i++)c[i]=c[i]*(1-.75f*g*k)+q[i]*g;}}}
  // particles
  for(int k=0;k<nf;k++){const float*f=fx+k*8;V d=sub(v(f[0],f[1],f[2]),r->eye);float z=dot(d,r->cf);if(z<.1f)continue;float w=1/z,X=r->cx+r->fx*dot(d,r->cr)*w,Y=r->cy-r->fx*dot(d,r->cu)*w,rad=fmaxf(f[3]*r->fx*w,.8f);int x0=(int)(X-rad),x1=(int)(X+rad+1),y0=(int)(Y-rad),y1=(int)(Y+rad+1);if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=W)x1=W-1;if(y1>=H)y1=H-1;for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){int o=y*W+x;if(r->z[o]>w)continue;float dx=(x+.5f-X)/rad,dy=(y+.5f-Y)/rad,q=dx*dx+dy*dy;if(q>=1)continue;float a=f[7]>1.5f?(1-q)*(1-q)*(f[7]-1):sstep(1,1-f[7],sqrtf(q));float*c=r->col+o*3;if(f[7]>1.5f)for(int i=0;i<3;i++)c[i]+=f[4+i]*a;else for(int i=0;i<3;i++)c[i]=mixf(c[i],f[4+i],a);}}
  int ss=W/160;float iv=1.f/(ss*ss);for(int y=0;y<144;y++)for(int x=0;x<160;x++){float q[3]={0,0,0};int cv=0;for(int b=0;b<ss;b++)for(int a=0;a<ss;a++){int o=(y*ss+b)*W+x*ss+a;float*c=r->col+o*3;for(int i=0;i<3;i++)q[i]+=fminf(c[i]*r->expo,4.f);cv+=r->gm[o]>=0;}for(int i=0;i<3;i++)out[(y*160+x)*3+i]=q[i]*iv;if(cover)cover[y*160+x]=cv*iv;}}
int rs_counts(R*r,int*nt){*nt=r->nt;return r->nv;}
