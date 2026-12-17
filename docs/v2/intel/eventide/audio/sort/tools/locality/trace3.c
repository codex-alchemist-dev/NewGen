/* SoRT V2 round 3 locality + step simulator (Dec 17 2026).
   Adds to trace.c: two proxy LODs (fine, coarse = 4x fewer tris), bounce LOD (bounce>=k on coarse),
   wavefront tracing (all rays of a bounce, then the next) with per-bounce coherence sort,
   sort keys: none / room+octant+azimuth (round 2) / Morton(origin) + fine direction bins,
   leaf size option, L0 size option. Caches: 32 lanes x L0 -> S5 4 MB -> bLLC ; Atom: 2 lanes x L0 -> 1 MB -> DRAM.
   Build: cc -O2 -o trace3 trace3.c -lm
   Usage: trace3 P blocks bounces sortmode(0/1/2) wavefront(0/1) lod_from_bounce(-1 none, 0 all coarse, k) leafmax L0KB atomL0KB seed [scene 0 rooms/1 museum/2 urban] [HLOD m] [SAH 0 median/1 binned SAH]
   Round 4 adds scenes 1-2 and the LOD skin (HLOD; default 1e-3 keeps round-3 results identical). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{float x,y,z;}V;
static V v(float x,float y,float z){V r={x,y,z};return r;}
static V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static V nrm(V a){float l=sqrtf(dot(a,a));return mul(a,1.f/l);}
static unsigned long long rs=88172645463325252ULL;
static double rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
typedef struct{V a,b,c;}T;
typedef struct{V lo,hi;int l,r,first,cnt;}BN;
typedef struct{V lo[8],hi[8];int child[8];int nc;int leaf[8];}N8;
typedef struct{T*tri;int ntri,cap;int*ti;V*cen;BN*bn;int nbn;N8*n8;int nn8;int keybase;}S;
static S SC[2]; static S*cur; static int LEAFMAX=4;
#define RXN 16
#define RZN 12
#define RW 6.f
#define RD 5.f
#define RH 3.f
static void addtri(V a,V b,V c){S*s=cur;if(s->ntri==s->cap){s->cap=s->cap?s->cap*2:65536;s->tri=realloc(s->tri,s->cap*sizeof(T));}s->tri[s->ntri].a=a;s->tri[s->ntri].b=b;s->tri[s->ntri].c=c;s->ntri++;}
static int DIV=1;
static void quad(V o,V u,V w,int n,int m){n=n/DIV>0?n/DIV:1;m=m/DIV>0?m/DIV:1;for(int i=0;i<n;i++)for(int j=0;j<m;j++){V p=add(o,add(mul(u,(float)i/n),mul(w,(float)j/m)));V du=mul(u,1.f/n),dw=mul(w,1.f/m);addtri(p,add(p,du),add(add(p,du),dw));addtri(p,add(add(p,du),dw),add(p,dw));}}
static void box(V lo,V hi,int s){V d=sub(hi,lo);quad(lo,v(d.x,0,0),v(0,d.y,0),s,s);quad(v(lo.x,lo.y,hi.z),v(d.x,0,0),v(0,d.y,0),s,s);quad(lo,v(d.x,0,0),v(0,0,d.z),s,s);quad(v(lo.x,hi.y,lo.z),v(d.x,0,0),v(0,0,d.z),s,s);quad(lo,v(0,d.y,0),v(0,0,d.z),s,s);quad(v(hi.x,lo.y,lo.z),v(0,d.y,0),v(0,0,d.z),s,s);}
static void scene0(unsigned long long seed){unsigned long long keep=rs;rs=seed;
 for(int i=0;i<RXN;i++)for(int k=0;k<RZN;k++){float x0=i*RW,z0=k*RD;
  quad(v(x0,0,z0),v(RW,0,0),v(0,0,RD),24,20);quad(v(x0,RH,z0),v(RW,0,0),v(0,0,RD),24,20);
  float dx=x0+RW/2-0.5f;quad(v(x0,0,z0),v(dx-x0,0,0),v(0,RH,0),20,12);quad(v(dx+1,0,z0),v(x0+RW-dx-1,0,0),v(0,RH,0),20,12);quad(v(dx,2.1f,z0),v(1,0,0),v(0,RH-2.1f,0),4,4);
  float dz=z0+RD/2-0.5f;quad(v(x0,0,z0),v(0,0,dz-z0),v(0,RH,0),18,12);quad(v(x0,0,dz+1),v(0,0,z0+RD-dz-1),v(0,RH,0),18,12);quad(v(x0,2.1f,dz),v(0,0,1),v(0,RH-2.1f,0),4,4);
  for(int f=0;f<10;f++){float fx=x0+0.5f+rnd()*(RW-2),fz=z0+0.5f+rnd()*(RD-2),w=0.4f+rnd()*1.0f,h=0.4f+rnd()*1.4f,d=0.4f+rnd()*1.0f;box(v(fx,0,fz),v(fx+w,h,fz+d),8);}}
 quad(v(RXN*RW,0,0),v(0,0,RZN*RD),v(0,RH,0),RZN*18,12);quad(v(0,0,RZN*RD),v(RXN*RW,0,0),v(0,RH,0),RXN*20,12);rs=keep;}
/* ---- round 4 scenes (Dec 17 2026) ---- */
static int SCN=0; static float BX=RXN*RW,BZ=RZN*RD; /* scene bounds */
static int sdiv(int n){int k=n/(DIV*DIV);return k<4?4:k;}
static void cyl(float cx,float cz,float r,float y0,float y1,int nseg){nseg=sdiv(nseg);for(int i=0;i<nseg;i++){float a0=6.2832f*i/nseg,a1=6.2832f*(i+1)/nseg;V p0=v(cx+r*cosf(a0),y0,cz+r*sinf(a0)),p1=v(cx+r*cosf(a1),y0,cz+r*sinf(a1));quad(p0,sub(p1,p0),v(0,y1-y0,0),1,(int)(y1-y0)*2+1);}
 for(int i=0;i<nseg;i++){float a0=6.2832f*i/nseg,a1=6.2832f*(i+1)/nseg;addtri(v(cx,y1,cz),v(cx+r*cosf(a1),y1,cz+r*sinf(a1)),v(cx+r*cosf(a0),y1,cz+r*sinf(a0)));}}
/* wall along x or z with an arched opening (semicircular head) of width ow centred at oc */
static void wallx(float x0,float x1,float z,float H,float oc,float ow,float oh){quad(v(x0,0,z),v(oc-ow/2-x0,0,0),v(0,H,0),(int)(oc-ow/2-x0)*2+1,(int)H*2);quad(v(oc+ow/2,0,z),v(x1-oc-ow/2,0,0),v(0,H,0),(int)(x1-oc-ow/2)*2+1,(int)H*2);
 int n=sdiv(32);float r=ow/2;for(int i=0;i<n;i++){float a0=3.1416f*i/n,a1=3.1416f*(i+1)/n;V p0=v(oc+r*cosf(a0),oh+r*sinf(a0),z),p1=v(oc+r*cosf(a1),oh+r*sinf(a1),z);addtri(p0,p1,v(p0.x,H,z));addtri(p1,v(p1.x,H,z),v(p0.x,H,z));}
 quad(v(oc-ow/2,0,z),v(0,oh,0),v(0,0,0.6f),(int)oh*2,1);quad(v(oc+ow/2,0,z),v(0,oh,0),v(0,0,0.6f),(int)oh*2,1);}
static void wallz(float z0,float z1,float x,float H,float oc,float ow,float oh){quad(v(x,0,z0),v(0,0,oc-ow/2-z0),v(0,H,0),(int)(oc-ow/2-z0)*2+1,(int)H*2);quad(v(x,0,oc+ow/2),v(0,0,z1-oc-ow/2),v(0,H,0),(int)(z1-oc-ow/2)*2+1,(int)H*2);
 int n=sdiv(32);float r=ow/2;for(int i=0;i<n;i++){float a0=3.1416f*i/n,a1=3.1416f*(i+1)/n;V p0=v(x,oh+r*sinf(a0),oc+r*cosf(a0)),p1=v(x,oh+r*sinf(a1),oc+r*cosf(a1));addtri(p0,p1,v(x,H,p0.z));addtri(p1,v(x,H,p1.z),v(x,H,p0.z));}}
/* scene 1: museum / church interior. 6 x 4 vaulted halls 20 x 14 m, 9 m walls + barrel vault, arched doorways,
   column rows, display cases, round plinths, benches. */
#define MX 6
#define MZ 4
static void museum(){float HW=20,HD=14,H=9;BX=MX*HW;BZ=MZ*HD;
 quad(v(0,0,0),v(BX,0,0),v(0,0,BZ),MX*40,MZ*28);
 for(int i=0;i<MX;i++)for(int k=0;k<MZ;k++){float x0=i*HW,z0=k*HD;
  int ns=sdiv(128);for(int j=0;j<ns;j++){float a0=3.1416f*j/ns,a1=3.1416f*(j+1)/ns;V p0=v(x0+HW/2-HW/2*cosf(a0),H+HW/2*0.5f*sinf(a0),z0),p1=v(x0+HW/2-HW/2*cosf(a1),H+HW/2*0.5f*sinf(a1),z0);quad(p0,sub(p1,p0),v(0,0,HD),1,28);}
  for(int e=0;e<2;e++){float z=z0+e*HD;for(int j=0;j<ns;j++){float a0=3.1416f*j/ns,a1=3.1416f*(j+1)/ns;addtri(v(x0+HW/2,H,z),v(x0+HW/2-HW/2*cosf(a0),H+HW/2*0.5f*sinf(a0),z),v(x0+HW/2-HW/2*cosf(a1),H+HW/2*0.5f*sinf(a1),z));}}
  wallx(x0,x0+HW,z0,H,x0+HW/2,4,4);wallz(z0,z0+HD,x0,H,z0+HD/2,4,4);
  for(int c=0;c<5;c++){cyl(x0+3.5f+c*3.25f,z0+3,0.45f,0,H,64);cyl(x0+3.5f+c*3.25f,z0+HD-3,0.45f,0,H,64);}
  for(int f=0;f<6;f++){float fx=x0+2+rnd()*(HW-5),fz=z0+4+rnd()*(HD-8);box(v(fx,0,fz),v(fx+0.6f+rnd()*1.5f,0.8f+rnd()*1.2f,fz+0.6f+rnd()*1.0f),8);}
  for(int f=0;f<3;f++)cyl(x0+3+rnd()*(HW-6),z0+5+rnd()*(HD-10),0.4f+rnd()*0.4f,0,0.9f+rnd()*0.8f,48);
  for(int f=0;f<4;f++){float fx=x0+3+f*4,fz=z0+HD/2+1.5f;box(v(fx,0,fz),v(fx+2.5f,0.45f,fz+0.5f),6);}}
 quad(v(BX,0,0),v(0,0,BZ),v(0,H,0),MZ*28,18);quad(v(0,0,BZ),v(BX,0,0),v(0,H,0),MX*40,18);}
/* scene 2: urban outdoor. 10 x 10 blocks (30 m buildings on a 42 m grid, 12 m streets), heights 9-60 m,
   facades with window recesses and balconies, parked cars, round tree trunks + canopies, open sky (rays escape). */
#define UN 10
static void urban(){float G=42,B=30;BX=UN*G;BZ=UN*G;quad(v(-6,0,-6),v(BX+12,0,0),v(0,0,BZ+12),UN*84,UN*84);
 for(int i=0;i<UN;i++)for(int k=0;k<UN;k++){float x0=i*G,z0=k*G;float h=9+floorf(rnd()*17)*3;
  quad(v(x0,0,z0),v(B,0,0),v(0,h,0),60,(int)h);quad(v(x0,0,z0+B),v(B,0,0),v(0,h,0),60,(int)h);quad(v(x0,0,z0),v(0,0,B),v(0,h,0),60,(int)h);quad(v(x0+B,0,z0),v(0,0,B),v(0,h,0),60,(int)h);quad(v(x0,h,z0),v(B,0,0),v(0,0,B),30,30);
  for(int fl=1;fl*3<h-1;fl+=2)for(int w=0;w<6;w++){float wx=x0+2+w*4.6f;box(v(wx,fl*3,z0-1.2f),v(wx+2.4f,fl*3+0.15f,z0),2);box(v(wx,fl*3,z0+B),v(wx+2.4f,fl*3+0.15f,z0+B+1.2f),2);box(v(x0-1.2f,fl*3,z0+2+w*4.6f),v(x0,fl*3+0.15f,z0+4.4f+w*4.6f),2);}
  for(int c=0;c<4;c++){float cx=x0+2+rnd()*(B-6);box(v(cx,0,z0+B+1.5f),v(cx+4.4f,1.5f,z0+B+3.3f),4);}
  for(int t=0;t<3;t++){float tx=x0+5+t*10,tz=z0-2;cyl(tx,tz,0.25f,0,4,32);box(v(tx-2,4,tz-2),v(tx+2,7,tz+2),6);}}}
static void scene(unsigned long long seed){if(SCN==1){unsigned long long keep=rs;rs=seed;museum();rs=keep;return;}if(SCN==2){unsigned long long keep=rs;rs=seed;urban();rs=keep;return;}
 BX=RXN*RW;BZ=RZN*RD;scene0(seed);}

static void bound(int f,int c,V*lo,V*hi){S*s=cur;*lo=v(1e30,1e30,1e30);*hi=v(-1e30,-1e30,-1e30);for(int i=f;i<f+c;i++){T*t=&s->tri[s->ti[i]];V p[3]={t->a,t->b,t->c};for(int j=0;j<3;j++){lo->x=fminf(lo->x,p[j].x);lo->y=fminf(lo->y,p[j].y);lo->z=fminf(lo->z,p[j].z);hi->x=fmaxf(hi->x,p[j].x);hi->y=fmaxf(hi->y,p[j].y);hi->z=fmaxf(hi->z,p[j].z);}}}
static int gax;static int cmpc(const void*a,const void*b){float x=((float*)&cur->cen[*(int*)a])[gax],y=((float*)&cur->cen[*(int*)b])[gax];return x<y?-1:x>y;}
static int SAH=0;
static float barea(V lo,V hi){V d=sub(hi,lo);return d.x*d.y+d.y*d.z+d.z*d.x;}
static void grow(V*lo,V*hi,T*t){V p[3]={t->a,t->b,t->c};for(int j=0;j<3;j++){lo->x=fminf(lo->x,p[j].x);lo->y=fminf(lo->y,p[j].y);lo->z=fminf(lo->z,p[j].z);hi->x=fmaxf(hi->x,p[j].x);hi->y=fmaxf(hi->y,p[j].y);hi->z=fmaxf(hi->z,p[j].z);}}
/* binned SAH split (16 bins per axis on centroid bounds); returns split count h or -1 */
static int sahsplit(int f,int c){S*s=cur;V cl=v(1e30,1e30,1e30),ch=v(-1e30,-1e30,-1e30);for(int i=f;i<f+c;i++){V p=s->cen[s->ti[i]];cl.x=fminf(cl.x,p.x);cl.y=fminf(cl.y,p.y);cl.z=fminf(cl.z,p.z);ch.x=fmaxf(ch.x,p.x);ch.y=fmaxf(ch.y,p.y);ch.z=fmaxf(ch.z,p.z);}
 float best=1e30f;int bax=-1,bb=-1;enum{NBIN=16};
 for(int ax=0;ax<3;ax++){float lo=((float*)&cl)[ax],hi=((float*)&ch)[ax];if(hi-lo<1e-6f)continue;int cnt[NBIN]={0};V bl[NBIN],bh[NBIN];for(int k=0;k<NBIN;k++){bl[k]=v(1e30,1e30,1e30);bh[k]=v(-1e30,-1e30,-1e30);}
  for(int i=f;i<f+c;i++){int k=(int)((((float*)&s->cen[s->ti[i]])[ax]-lo)/(hi-lo)*NBIN);if(k>=NBIN)k=NBIN-1;cnt[k]++;grow(&bl[k],&bh[k],&s->tri[s->ti[i]]);}
  float ra[NBIN];int rc[NBIN];V l=v(1e30,1e30,1e30),h=v(-1e30,-1e30,-1e30);int n=0;for(int k=NBIN-1;k>0;k--){n+=cnt[k];if(cnt[k]){l=v(fminf(l.x,bl[k].x),fminf(l.y,bl[k].y),fminf(l.z,bl[k].z));h=v(fmaxf(h.x,bh[k].x),fmaxf(h.y,bh[k].y),fmaxf(h.z,bh[k].z));}ra[k]=n?barea(l,h):0;rc[k]=n;}
  l=v(1e30,1e30,1e30);h=v(-1e30,-1e30,-1e30);n=0;for(int k=0;k<NBIN-1;k++){n+=cnt[k];if(cnt[k]){l=v(fminf(l.x,bl[k].x),fminf(l.y,bl[k].y),fminf(l.z,bl[k].z));h=v(fmaxf(h.x,bh[k].x),fmaxf(h.y,bh[k].y),fmaxf(h.z,bh[k].z));}
   if(n==0||rc[k+1]==0)continue;float cost=(n?barea(l,h):0)*n+ra[k+1]*rc[k+1];if(cost<best){best=cost;bax=ax;bb=k;}}}
 if(bax<0)return -1;float lo=((float*)&cl)[bax],hi=((float*)&ch)[bax];int i=f,j=f+c-1;
 while(i<=j){int k=(int)((((float*)&s->cen[s->ti[i]])[bax]-lo)/(hi-lo)*NBIN);if(k>=NBIN)k=NBIN-1;if(k<=bb)i++;else{int t=s->ti[i];s->ti[i]=s->ti[j];s->ti[j]=t;j--;}}
 int h=i-f;return (h>0&&h<c)?h:-1;}
static int build(int f,int c){S*s=cur;int id=s->nbn++;BN*n=&s->bn[id];bound(f,c,&n->lo,&n->hi);n->first=f;n->cnt=c;n->l=n->r=-1;if(c<=LEAFMAX)return id;int h=SAH?sahsplit(f,c):-1;if(h<0){V d=sub(n->hi,n->lo);gax=d.x>d.y?(d.x>d.z?0:2):(d.y>d.z?1:2);qsort(s->ti+f,c,sizeof(int),cmpc);h=c/2;}int l=build(f,h);int r=build(f+h,c-h);s->bn[id].l=l;s->bn[id].r=r;s->bn[id].cnt=0;return id;}
static float area(BN*b){V d=sub(b->hi,b->lo);return d.x*d.y+d.y*d.z+d.z*d.x;}
static int collapse(int b){S*s=cur;int id=s->nn8++;int set[8],ns=0;set[ns++]=b;
 while(ns<8){int best=-1;float ba=-1;for(int i=0;i<ns;i++)if(s->bn[set[i]].cnt==0){float a=area(&s->bn[set[i]]);if(a>ba){ba=a;best=i;}}if(best<0)break;int x=set[best];set[best]=s->bn[x].l;set[ns++]=s->bn[x].r;}
 s->n8[id].nc=ns;int kids[8];for(int i=0;i<ns;i++){s->n8[id].lo[i]=s->bn[set[i]].lo;s->n8[id].hi[i]=s->bn[set[i]].hi;s->n8[id].leaf[i]=s->bn[set[i]].cnt>0;kids[i]=set[i];}
 for(int i=0;i<ns;i++){if(!s->n8[id].leaf[i]){int c=collapse(kids[i]);s->n8[id].child[i]=c;}else s->n8[id].child[i]=kids[i];}return id;}
static void make(int lod,int div){cur=&SC[lod];DIV=div;scene(12345);S*s=cur;s->ti=malloc(s->ntri*sizeof(int));s->cen=malloc(s->ntri*sizeof(V));for(int i=0;i<s->ntri;i++){s->ti[i]=i;s->cen[i]=mul(add(add(s->tri[i].a,s->tri[i].b),s->tri[i].c),1/3.f);}
 s->bn=malloc(2*s->ntri*sizeof(BN));build(0,s->ntri);s->n8=malloc(s->nbn*sizeof(N8));collapse(0);}
typedef struct{int cap;int*keys;unsigned char*ref;int hand;int*where;long long hit,miss;}CL;
static CL mk(int cap,int nn){CL c;c.cap=cap;c.keys=malloc(cap*sizeof(int));for(int i=0;i<cap;i++)c.keys[i]=-1;c.ref=calloc(cap,1);c.hand=0;c.where=malloc(nn*sizeof(int));for(int i=0;i<nn;i++)c.where[i]=-1;c.hit=c.miss=0;return c;}
static int acc(CL*c,int k){int s=c->where[k];if(s>=0){c->ref[s]=1;c->hit++;return 1;}c->miss++;for(;;){int h=c->hand;c->hand=(h+1)%c->cap;if(c->keys[h]<0||!c->ref[h]){if(c->keys[h]>=0)c->where[c->keys[h]]=-1;c->keys[h]=k;c->where[k]=h;c->ref[h]=1;return 0;}c->ref[h]=0;}}
#define LANES 32
static CL L0[LANES],S5,ATOM,AL0[2];
static long long steps,leaves,s5m,atm,paths;
static void fetch(int k,int lane){if(!acc(&L0[lane],k)){if(!acc(&S5,k))s5m++;}if(!acc(&AL0[lane&1],k)){if(!acc(&ATOM,k))atm++;}}
static int isect(V o,V d,T*t,float*tt){V e1=sub(t->b,t->a),e2=sub(t->c,t->a),p=cross(d,e2);float det=dot(e1,p);if(fabsf(det)<1e-9f)return 0;float inv=1/det;V s=sub(o,t->a);float u=dot(s,p)*inv;if(u<0||u>1)return 0;V q=cross(s,e1);float w=dot(d,q)*inv;if(w<0||u+w>1)return 0;float x=dot(e2,q)*inv;if(x>1e-4f&&x<*tt){*tt=x;return 1;}return 0;}
static int slab(V o,V id,V lo,V hi,float tmax,float*tn){float t1=(lo.x-o.x)*id.x,t2=(hi.x-o.x)*id.x;float a=fminf(t1,t2),b=fmaxf(t1,t2);t1=(lo.y-o.y)*id.y;t2=(hi.y-o.y)*id.y;a=fmaxf(a,fminf(t1,t2));b=fminf(b,fmaxf(t1,t2));t1=(lo.z-o.z)*id.z;t2=(hi.z-o.z)*id.z;a=fmaxf(a,fminf(t1,t2));b=fminf(b,fmaxf(t1,t2));*tn=a;return b>=fmaxf(a,0)&&a<tmax;}
static int trace1(S*s,V o,V d,int lane,float*th,int*hitt){V id=v(1/d.x,1/d.y,1/d.z);int st[256],sp=0;st[sp++]=0;float best=1e30;int bt=-1;
 while(sp){int n=st[--sp];steps++;fetch(s->keybase+n,lane);N8*x=&s->n8[n];int hs[8];float hd[8];int nh=0;
  for(int i=0;i<x->nc;i++){float tn;if(slab(o,id,x->lo[i],x->hi[i],best,&tn)){
   if(x->leaf[i]){leaves++;fetch(s->keybase+s->nn8+x->child[i],lane);BN*b=&s->bn[x->child[i]];for(int k=b->first;k<b->first+b->cnt;k++)if(isect(o,d,&s->tri[s->ti[k]],&best))bt=s->ti[k];}
   else{hs[nh]=x->child[i];hd[nh]=tn;nh++;}}}
  for(int a=0;a<nh;a++)for(int b=a+1;b<nh;b++)if(hd[b]>hd[a]){float t=hd[a];hd[a]=hd[b];hd[b]=t;int q=hs[a];hs[a]=hs[b];hs[b]=q;}
  for(int a=0;a<nh&&sp<256;a++)st[sp++]=hs[a];}
 *th=best;*hitt=bt;return bt>=0;}
static V rdir(){for(;;){V d=v(rnd()*2-1,rnd()*2-1,rnd()*2-1);float l=dot(d,d);if(l>0.01f&&l<1)return nrm(d);}}
typedef struct{V o,d;unsigned long long key;int alive;}R;
static int SORT;
static unsigned long long part(unsigned x){unsigned long long r=0;for(int i=0;i<10;i++)r|=((unsigned long long)((x>>i)&1))<<(3*i);return r;}
static unsigned long long keyof(V o,V d){
 if(SORT==1){int cx=(int)(o.x/RW),cz=(int)(o.z/RD);int oct=(d.x>0)|((d.y>0)<<1)|((d.z>0)<<2);int az=(int)((atan2f(d.z,d.x)+3.1416f)/6.2832f*16)&15;return ((unsigned long long)(cx*RZN+cz)<<8)|(oct<<4)|az;}
 /* SORT 2: Morton code of origin on a 0.5 m grid (high bits) + 64 direction bins (octahedral 8x8) */
 unsigned qx=(unsigned)(o.x/0.5f)&1023,qy=(unsigned)(o.y/0.5f)&1023,qz=(unsigned)(o.z/0.5f)&1023;unsigned long long m=part(qx)|(part(qy)<<1)|(part(qz)<<2);
 float s=fabsf(d.x)+fabsf(d.y)+fabsf(d.z);float px=d.x/s,pz=d.z/s;if(d.y<0){float tx=(1-fabsf(pz))*(px>=0?1:-1),tz=(1-fabsf(px))*(pz>=0?1:-1);px=tx;pz=tz;}
 int bx=(int)((px+1)*4);if(bx>7)bx=7;int bz=(int)((pz+1)*4);if(bz>7)bz=7;return (m<<6)|(bx*8+bz);}
static int cmpr(const void*a,const void*b){unsigned long long x=((R*)a)->key,y=((R*)b)->key;return x<y?-1:x>y;}
int main(int argc,char**argv){int P=atoi(argv[1]),B=atoi(argv[2]),BO=atoi(argv[3]);SORT=atoi(argv[4]);int WF=atoi(argv[5]),LODB=atoi(argv[6]);LEAFMAX=atoi(argv[7]);int L0KB=atoi(argv[8]),AL0KB=atoi(argv[9]);rs+=atoi(argv[10]);SCN=argc>11?atoi(argv[11]):0;float HLOD=argc>12?atof(argv[12]):1e-3f;SAH=argc>13?atoi(argv[13]):0;
 make(0,1);make(1,2);SC[0].keybase=0;SC[1].keybase=SC[0].nn8+SC[0].nbn;int NK=SC[1].keybase+SC[1].nn8+SC[1].nbn;
 for(int l=0;l<LANES;l++)L0[l]=mk(L0KB*1024/80,NK);S5=mk(4*1048576/80,NK);ATOM=mk(1048576/80,NK);for(int l=0;l<2;l++)AL0[l]=mk(AL0KB*1024/80,NK);
 fprintf(stderr,"fine: %d tris %d nodes (%.1f MB) | coarse: %d tris %d nodes (%.1f MB)\n",SC[0].ntri,SC[0].nn8,SC[0].nn8*80/1048576.,SC[1].ntri,SC[1].nn8,SC[1].nn8*80/1048576.);
 R*r=malloc(sizeof(R)*P);
 for(int blk=0;blk<B;blk++){V L=v(RW*(RXN/2)+0.5f+1.5f*blk*(128/48000.f),1.6f,RD*(RZN/2)+RD/2);float SPX=RW*1.5f,SPZ=RD*1.5f;
  if(SCN==1){L=v(BX/2+1+1.5f*blk*(128/48000.f),1.6f,BZ/2+0.5f);SPX=20;SPZ=14;}
  if(SCN==2){L=v(BX/2-6+1.5f*blk*(128/48000.f),1.6f,BZ/2-6);SPX=40;SPZ=40;}
  V src[64];for(int s=0;s<64;s++){src[s]=v(fminf(fmaxf(L.x+(rnd()*2-1)*SPX,0.3f),BX-0.3f),0.3f+rnd()*2.4f,fminf(fmaxf(L.z+(rnd()*2-1)*SPZ,0.3f),BZ-0.3f));
   if(SCN==2){if(rnd()<0.5f)src[s].x=floorf(src[s].x/42)*42-6+(rnd()*8-4);else src[s].z=floorf(src[s].z/42)*42-6+(rnd()*8-4);} /* on a street */}
  if(blk==1){for(int l=0;l<LANES;l++)L0[l].hit=L0[l].miss=0;S5.hit=S5.miss=0;ATOM.hit=ATOM.miss=0;AL0[0].hit=AL0[0].miss=AL0[1].hit=AL0[1].miss=0;steps=leaves=s5m=atm=paths=0;}
  for(int i=0;i<P;i++){r[i].o=(i&1)?L:src[(i>>1)&63];r[i].d=rdir();r[i].alive=1;}
  if(!WF){ if(SORT){for(int i=0;i<P;i++)r[i].key=keyof(r[i].o,r[i].d);qsort(r,P,sizeof(R),cmpr);}
   for(int i=0;i<P;i++){int lane=SORT?(int)((long long)i*LANES/P):i%LANES;V o=r[i].o,d=r[i].d;
    for(int b=0;b<BO;b++){S*s=(LODB>=0&&b>=LODB)?&SC[1]:&SC[0];float th;int ht;if(!trace1(s,o,d,lane,&th,&ht))break;T*t=&s->tri[ht];V n=nrm(cross(sub(t->b,t->a),sub(t->c,t->a)));if(dot(n,d)>0)n=mul(n,-1);o=add(add(o,mul(d,th)),mul(n,(LODB>0&&b+1==LODB)?HLOD:1e-3f));V rr=sub(d,mul(n,2*dot(d,n)));V q=rdir();if(dot(q,n)<0)q=mul(q,-1);d=nrm(add(mul(rr,0.7f),mul(q,0.3f)));}
    paths++;}}
  else{ for(int b=0;b<BO;b++){S*s=(LODB>=0&&b>=LODB)?&SC[1]:&SC[0];
    if(SORT){for(int i=0;i<P;i++)r[i].key=r[i].alive?keyof(r[i].o,r[i].d):~0ULL;qsort(r,P,sizeof(R),cmpr);}
    int na=0;for(int i=0;i<P;i++)na+=r[i].alive;int k=0;
    for(int i=0;i<P;i++){if(!r[i].alive)continue;int lane=SORT?(int)((long long)k*LANES/na):k%LANES;k++;float th;int ht;
     if(!trace1(s,r[i].o,r[i].d,lane,&th,&ht)){r[i].alive=0;continue;}T*t=&s->tri[ht];V d=r[i].d;V n=nrm(cross(sub(t->b,t->a),sub(t->c,t->a)));if(dot(n,d)>0)n=mul(n,-1);r[i].o=add(add(r[i].o,mul(d,th)),mul(n,(LODB>0&&b+1==LODB)?HLOD:1e-3f));V rr=sub(d,mul(n,2*dot(d,n)));V q=rdir();if(dot(q,n)<0)q=mul(q,-1);r[i].d=nrm(add(mul(rr,0.7f),mul(q,0.3f)));}}
   paths+=P;}}
 long long h=0,m=0;for(int l=0;l<LANES;l++){h+=L0[l].hit;m+=L0[l].miss;}double tot=h+m;long long ah=AL0[0].hit+AL0[1].hit;
 printf("P=%d BO=%d sort=%d wf=%d lodb=%d leaf=%d L0=%dKB aL0=%dKB | nodes/path %.1f leaves/path %.1f | R4 L0 %.1f S5 %.1f bLLC %.2f | Atom L0 %.1f store %.1f DRAM %.2f\n",
  P,BO,SORT,WF,LODB,LEAFMAX,L0KB,AL0KB,steps/(double)paths,leaves/(double)paths,100*h/tot,100*S5.hit/tot,100*s5m/tot,100*ah/tot,100*ATOM.hit/tot,100*atm/tot);
 return 0;}
