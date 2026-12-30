// Picture encoder: fits 3 palettes per tile row plus 2 shared ones, dithers with a fixed blue-noise mask, packs 2bpp tiles.
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define NP 5
static uint8_t BN[16][16]; static float TH[16][16]; static float LAM=.16f;
static float WC=.62f;
void pc_init(const uint8_t*bn,float lam,float wc){memcpy(BN,bn,256);LAM=lam;WC=wc;for(int y=0;y<16;y++)for(int x=0;x<16;x++)TH[y][x]=(BN[y][x]+.5f)/256;}
// working space: luma, scaled chroma (from gamma-coded rgb 0..1)
void pc_ycc(const float*rgb,float*o,int n){for(int i=0;i<n;i++){float r=rgb[i*3],g=rgb[i*3+1],b=rgb[i*3+2];float y=.299f*r+.587f*g+.114f*b;o[i*3]=y;o[i*3+1]=(b-y)*.56f*WC*1.4f;o[i*3+2]=(r-y)*.71f*WC*1.4f;}}
typedef struct{float p[4][3];float d[6][3],l2[6],il[6];}Pal;
static const int PI_[6]={0,0,0,1,1,2},PJ_[6]={1,2,3,2,3,3};
static void prep(Pal*q){for(int k=0;k<6;k++){float s=0;for(int c=0;c<3;c++){q->d[k][c]=q->p[PJ_[k]][c]-q->p[PI_[k]][c];s+=q->d[k][c]*q->d[k][c];}q->l2[k]=s;q->il[k]=s>1e-9f?1/s:0;}}
static inline float best(const Pal*q,const float*c,int*kb,float*ub){float bc=1e9f;int bk=0;float bu=0;for(int k=0;k<6;k++){const float*a=q->p[PI_[k]],*d=q->d[k];float e0=c[0]-a[0],e1=c[1]-a[1],e2=c[2]-a[2];float L=q->l2[k];/* minimise |e-u d|^2 + lam u(1-u) L */float dt=e0*d[0]+e1*d[1]+e2*d[2];float u=q->il[k]*(dt-.5f*LAM*L)/(1-LAM);u=u<0?0:u>1?1:u;float f0=e0-u*d[0],f1=e1-u*d[1],f2=e2-u*d[2];float w=f0*f0+f1*f1+f2*f2+LAM*u*(1-u)*L;if(w<bc){bc=w;bk=k;bu=u;}}*kb=bk;*ub=bu;return bc;}
// SKIN>0: warm pixels (faces, hair, red coats) count more, so that a small face in a cold set keeps its colour
static float SKIN=0; void pc_skin(float k){SKIN=k;}
static inline float warm(const float*p){float w=p[2]*14.f-.35f-(p[1]>0?p[1]*14.f:0);return w<0?0:w>1?1:w;}
static float tcost(const Pal*q,const float*px,float lim){float s=0;int k;float u;if(SKIN>0){for(int i=0;i<64;i++){s+=(1+SKIN*warm(px+i*3))*best(q,px+i*3,&k,&u);if((i&15)==15&&s>lim)return s;}return s;}for(int i=0;i<64;i++){s+=best(q,px+i*3,&k,&u);if((i&15)==15&&s>lim)return s;}return s;}
static int solve4(double A[4][4],double b[4][3],double x[4][3]){double M[4][7];for(int i=0;i<4;i++){for(int j=0;j<4;j++)M[i][j]=A[i][j];for(int c=0;c<3;c++)M[i][4+c]=b[i][c];}for(int i=0;i<4;i++){int p=i;for(int r=i+1;r<4;r++)if(fabs(M[r][i])>fabs(M[p][i]))p=r;if(fabs(M[p][i])<1e-9)return 0;if(p!=i)for(int j=0;j<7;j++){double t=M[i][j];M[i][j]=M[p][j];M[p][j]=t;}for(int r=0;r<4;r++)if(r!=i){double f=M[r][i]/M[i][i];for(int j=i;j<7;j++)M[r][j]-=f*M[i][j];}}for(int i=0;i<4;i++)for(int c=0;c<3;c++)x[i][c]=M[i][4+c]/M[i][i];return 1;}
static uint32_t rs=1;static float rnd(void){rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;return (rs&0xFFFFFF)/16777216.f;}
static void initpal(Pal*q,const float*px){ // colours of one tile: luma quantiles
  float y[64];int id[64];for(int i=0;i<64;i++){y[i]=px[i*3];id[i]=i;}for(int i=1;i<64;i++){int a=id[i],j=i;while(j&&y[id[j-1]]>y[a]){id[j]=id[j-1];j--;}id[j]=a;}for(int k=0;k<4;k++){float s[3]={0,0,0};for(int i=0;i<8;i++){int a=id[k*18+i+1>63?63:k*18+i+1];for(int c=0;c<3;c++)s[c]+=px[a*3+c];}for(int c=0;c<3;c++)q->p[k][c]=s[c]/8+(rnd()-.5f)*.01f;}prep(q);}
// tiles: n tiles of 64*3 ycc; row[n]; w[n]; fg[n]; pal out: 18*3 row palettes then 2 shared, each 4*3 (ycc)
void pc_fit(const float*T,const int*row,const float*w,const float*fg,int n,int iters,int seed,float*out){
  rs=seed*7919+13;int NQ=18*3+2;Pal*P=calloc(NQ,sizeof(Pal));int*as=calloc(n,4);float*co=malloc(n*4);
  // shared palettes start from the dancers
  {float tot=0;for(int i=0;i<n;i++)tot+=w[i]*fg[i];int c0=0;float x=rnd()*tot;for(int i=0;i<n;i++){x-=w[i]*fg[i];if(x<=0){c0=i;break;}}initpal(&P[54],T+c0*192);float t2=0;for(int i=0;i<n;i++){co[i]=fg[i]>0?w[i]*fg[i]*tcost(&P[54],T+i*192,1e9):0;t2+=co[i];}x=rnd()*t2;int c1=c0;for(int i=0;i<n;i++){x-=co[i];if(x<=0&&fg[i]>0){c1=i;break;}}initpal(&P[55],T+c1*192);
   for(int it=0;it<6;it++){double A[2][4][4]={{{0}}},B[2][4][3]={{{0}}};for(int i=0;i<n;i++)if(fg[i]>0){float a=tcost(&P[54],T+i*192,1e9),b=tcost(&P[55],T+i*192,a);int k=b<a;for(int j=0;j<64;j++){int kk;float u;const float*c=T+i*192+j*3;best(&P[54+k],c,&kk,&u);int I=PI_[kk],Jj=PJ_[kk];double ww=w[i]*fg[i]*(SKIN>0?1+SKIN*warm(c):1),lu=LAM*u*(1-u);A[k][I][I]+=ww*((1-u)*(1-u)+lu);A[k][Jj][Jj]+=ww*(u*u+lu);A[k][I][Jj]+=ww*(u*(1-u)-lu);A[k][Jj][I]+=ww*(u*(1-u)-lu);for(int q=0;q<3;q++){B[k][I][q]+=ww*(1-u)*c[q];B[k][Jj][q]+=ww*u*c[q];}}}
     for(int k=0;k<2;k++){double X[4][3];for(int i=0;i<4;i++){A[k][i][i]+=1e-3;for(int q=0;q<3;q++)B[k][i][q]+=1e-3*P[54+k].p[i][q];}if(solve4(A[k],B[k],X))for(int i=0;i<4;i++)for(int q=0;q<3;q++)P[54+k].p[i][q]=X[i][q];prep(&P[54+k]);}}}
  // row palettes: k-means++ on what the shared ones leave over
  for(int r=0;r<18;r++)for(int k=0;k<3;k++){float t=0;for(int i=0;i<n;i++)if(row[i]==r){float b=1e9;for(int q=0;q<k;q++){float c=tcost(&P[r*3+q],T+i*192,b);if(c<b)b=c;}if(k>0||1){float c=tcost(&P[54],T+i*192,b);if(c<b)b=c;c=tcost(&P[55],T+i*192,b);if(c<b)b=c;}co[i]=w[i]*b;t+=co[i];}float x=rnd()*t;int c=-1,la=-1;for(int i=0;i<n;i++)if(row[i]==r){la=i;x-=co[i];if(x<=0){c=i;break;}}if(c<0)c=la;initpal(&P[r*3+k],T+c*192);}
  for(int it=0;it<iters;it++){double(*A)[4][4]=calloc(NQ,sizeof(*A));double(*B)[4][3]=calloc(NQ,sizeof(*B));double*W=calloc(NQ,8);
    for(int i=0;i<n;i++){int r=row[i];int cd[5]={r*3,r*3+1,r*3+2,54,55};float b=1e9;int bi=0;for(int k=0;k<5;k++){int q=k==0?as[i]:cd[k-1];if(it==0&&k==0)continue;float c=tcost(&P[q],T+i*192,b);if(c<b){b=c;bi=q;}}{float c=tcost(&P[55],T+i*192,b);if(c<b){b=c;bi=55;}}as[i]=bi;W[bi]+=w[i];for(int j=0;j<64;j++){int kk;float u;const float*c=T+i*192+j*3;best(&P[bi],c,&kk,&u);int I=PI_[kk],Jj=PJ_[kk];double ww=w[i]*(SKIN>0?1+SKIN*warm(c):1),lu=LAM*u*(1-u);A[bi][I][I]+=ww*((1-u)*(1-u)+lu);A[bi][Jj][Jj]+=ww*(u*u+lu);A[bi][I][Jj]+=ww*(u*(1-u)-lu);A[bi][Jj][I]+=ww*(u*(1-u)-lu);for(int q=0;q<3;q++){B[bi][I][q]+=ww*(1-u)*c[q];B[bi][Jj][q]+=ww*u*c[q];}}}
    for(int k=0;k<NQ;k++)if(W[k]>0){double X[4][3];for(int i=0;i<4;i++){A[k][i][i]+=1e-3;for(int q=0;q<3;q++)B[k][i][q]+=1e-3*P[k].p[i][q];}if(solve4(A[k],B[k],X))for(int i=0;i<4;i++)for(int q=0;q<3;q++)P[k].p[i][q]=X[i][q]<-.7?-.7:X[i][q]>1.1?1.1:X[i][q];prep(&P[k]);}
    free(A);free(B);free(W);}
  for(int k=0;k<NQ;k++)for(int i=0;i<4;i++)for(int q=0;q<3;q++)out[k*12+i*3+q]=P[k].p[i][q];free(P);free(as);free(co);}
// img 144*160*3 ycc; pal [18][5][4][3] ycc (0-2 row, 3-4 shared); tiles[360][16] (upright, normal 2bpp), slot[360], cost[360]
void pc_enc(const float*img,const float*pal,uint8_t*tiles,uint8_t*slot,float*cost,const uint8_t*prev,float hyst,const uint8_t*force){for(int r=0;r<18;r++){Pal P[NP];for(int k=0;k<NP;k++){memcpy(P[k].p,pal+(r*5+k)*12,48);prep(&P[k]);}for(int t=0;t<20;t++){float px[192];for(int y=0;y<8;y++)memcpy(px+y*24,img+((r*8+y)*160+t*8)*3,96);float b=1e9;int bk=0;int id=r*20+t;if(force&&force[id]==254)continue;for(int k=0;k<NP;k++){if(force&&force[id]<NP&&force[id]!=k)continue;float c=tcost(&P[k],px,b);if(prev&&prev[id]==k)c*=hyst;if(c<b){b=c;bk=k;}}cost[id]=b;slot[id]=bk;for(int y=0;y<8;y++){int lo=0,hi=0;for(int x=0;x<8;x++){int k;float u;best(&P[bk],px+(y*8+x)*3,&k,&u);int I=PI_[k],Jj=PJ_[k];float th=.055f+.89f*TH[(r*8+y)&15][(t*8+x)&15];int c;if(P[bk].p[I][0]<=P[bk].p[Jj][0])c=u>th?Jj:I;else c=(1-u)>th?I:Jj;lo|=(c&1)<<(7-x);hi|=(c>>1)<<(7-x);}tiles[id*16+y*2]=lo;tiles[id*16+y*2+1]=hi;}}}}
// decode to palette colours (rgb float pal555) for previews: pal8 [18][5][4][3]
void pc_dec(const uint8_t*tiles,const uint8_t*slot,const uint8_t*pal8,uint8_t*out){for(int id=0;id<360;id++){int r=id/20,t=id%20;const uint8_t*p=pal8+(r*5+slot[id])*12;for(int y=0;y<8;y++)for(int x=0;x<8;x++){int c=((tiles[id*16+y*2]>>(7-x))&1)|(((tiles[id*16+y*2+1]>>(7-x))&1)<<1);memcpy(out+((r*8+y)*160+t*8+x)*3,p+c*3,3);}}}
