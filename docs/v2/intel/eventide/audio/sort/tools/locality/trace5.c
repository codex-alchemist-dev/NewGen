/* trace5.c = trace4.c + ECHO (SoRT V2 rev 3.2, Dec 18 2026): env ECHO=1 (wavefront mode, HZEND=0) records, for listener-origin
   rays, a co-located energy echogram (1 ms bins, 0-1 s) by diffuse rain: at every hit a shadow ray to the listener; if visible,
   E*0.88/(d^2+1) arrives at (path length + d)/343 s. Each deposit is tagged by whether the ray has already hit outside the
   N = 4 and the N = 15 resident sets, and each ray's first outside hit (time, energy) is logged for the Horizon Tail model.
   Output: ECHOF file, columns: ms, all, inside4, inside15, cross4, cross15. Cache statistics are polluted by shadow rays in ECHO runs.
   trace4.c = trace3.c + HZEND (SoRT V2 rev 3, Dec 18 2026): env HZEND=1 ends a wavefront ray at its first hit in a zone outside
   the N=4 resident set (2: N=15), i.e. the Horizon Tail portal hand-off; the ended segment's fetches still count (conservative).
   SoRT V2 round 3 locality + step simulator (Dec 17 2026).
   Adds to trace.c: two proxy LODs (fine, coarse = 4x fewer tris), bounce LOD (bounce>=k on coarse),
   wavefront tracing (all rays of a bounce, then the next) with per-bounce coherence sort,
   sort keys: none / room+octant+azimuth (round 2) / Morton(origin) + fine direction bins,
   leaf size option, L0 size option. Caches: 32 lanes x L0 -> S5 4 MB -> bLLC ; Atom: 2 lanes x L0 -> 1 MB -> DRAM.
   Build: cc -O2 -o trace3 trace3.c -lm
   Usage: trace3 P blocks bounces sortmode(0/1/2) wavefront(0/1) lod_from_bounce(-1 none, 0 all coarse, k) leafmax L0KB atomL0KB seed [scene 0 rooms/1 museum/2 urban/3 office/4 forest] [HLOD m] [SAH 0 median/1 binned SAH] [NSRC: >0 = listener-out paths + source-sphere tests, -1 = listener-out, no tests] [SLEAF spheres per source leaf] [FOLV 1 = foliage as volumes (T8)] [HZ 1 = Horizon Tail shares, path-at-a-time mode only] [PORT 1 = portal quads in scene 0 doorways] [DYN 1 crowd/2 doors] [NDYN] [DPOL 0 refit/1 rebuild/2 refit on motion quantum] [AGE s of refit-only motion before measuring] [DQ m]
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
typedef struct{V lo[8],hi[8];int child[8];int nc;int leaf[8];int bid[8];}N8;
typedef struct{T*tri;int ntri,cap;int*ti;V*cen;BN*bn;int nbn;N8*n8;int nn8;int keybase;int pstart;}S;
static int PORT=0; static long long ptests; /* round 6: portal quads (Sonoral Horizon Tail), treated as see-through: tested, never taken as the hit */
static S SC[2]; static S*cur; static int LEAFMAX=4;
#ifndef RXN
#define RXN 16
#endif
#ifndef RZN
#define RZN 12
#endif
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
 quad(v(RXN*RW,0,0),v(0,0,RZN*RD),v(0,RH,0),RZN*18,12);quad(v(0,0,RZN*RD),v(RXN*RW,0,0),v(0,RH,0),RXN*20,12);
 if(PORT){cur->pstart=cur->ntri;int keepdiv=DIV;DIV=1;for(int i=0;i<RXN;i++)for(int k=0;k<RZN;k++){float x0=i*RW,z0=k*RD,dx=x0+RW/2-0.5f,dz=z0+RD/2-0.5f;quad(v(dx,0,z0),v(1,0,0),v(0,2.1f,0),1,1);quad(v(x0,0,dz),v(0,0,1),v(0,2.1f,0),1,1);}DIV=keepdiv;}
 rs=keep;}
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
#ifndef MX
#define MX 6
#endif
#ifndef MZ
#define MZ 4
#endif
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
#ifndef UN
#define UN 10
#endif
static void urban(){float G=42,B=30;BX=UN*G;BZ=UN*G;quad(v(-6,0,-6),v(BX+12,0,0),v(0,0,BZ+12),UN*84,UN*84);
 for(int i=0;i<UN;i++)for(int k=0;k<UN;k++){float x0=i*G,z0=k*G;float h=9+floorf(rnd()*17)*3;
  quad(v(x0,0,z0),v(B,0,0),v(0,h,0),60,(int)h);quad(v(x0,0,z0+B),v(B,0,0),v(0,h,0),60,(int)h);quad(v(x0,0,z0),v(0,0,B),v(0,h,0),60,(int)h);quad(v(x0+B,0,z0),v(0,0,B),v(0,h,0),60,(int)h);quad(v(x0,h,z0),v(B,0,0),v(0,0,B),30,30);
  for(int fl=1;fl*3<h-1;fl+=2)for(int w=0;w<6;w++){float wx=x0+2+w*4.6f;box(v(wx,fl*3,z0-1.2f),v(wx+2.4f,fl*3+0.15f,z0),2);box(v(wx,fl*3,z0+B),v(wx+2.4f,fl*3+0.15f,z0+B+1.2f),2);box(v(x0-1.2f,fl*3,z0+2+w*4.6f),v(x0,fl*3+0.15f,z0+4.4f+w*4.6f),2);}
  for(int c=0;c<4;c++){float cx=x0+2+rnd()*(B-6);box(v(cx,0,z0+B+1.5f),v(cx+4.4f,1.5f,z0+B+3.3f),4);}
  for(int t=0;t<3;t++){float tx=x0+5+t*10,tz=z0-2;cyl(tx,tz,0.25f,0,4,32);box(v(tx-2,4,tz-2),v(tx+2,7,tz+2),6);}}}

/* scene 3 (round 5, adversarial clutter): open-plan office 60 x 40 m, 3 m ceiling with light fixtures, 8 round pillars,
   glass partitions, 240 desks (top + 4 legs), chairs (seat, back, 5 legs), monitors, cable trays, potted plants with leaves. */
static V rdir();
static void leafq(V c,float sz){V a=rdir(),b=nrm(cross(a,rdir()));V u=mul(nrm(cross(a,b)),sz),w=mul(b,sz);quad(sub(c,mul(add(u,w),0.5f)),u,w,1,1);}
static void office(){float W=60,D=40,H=3;BX=W;BZ=D;quad(v(0,0,0),v(W,0,0),v(0,0,D),120,80);quad(v(0,H,0),v(W,0,0),v(0,0,D),120,80);
 quad(v(0,0,0),v(W,0,0),v(0,H,0),120,6);quad(v(0,0,D),v(W,0,0),v(0,H,0),120,6);quad(v(0,0,0),v(0,0,D),v(0,H,0),80,6);quad(v(W,0,0),v(0,0,D),v(0,H,0),80,6);
 for(int i=0;i<4;i++)for(int k=0;k<2;k++)cyl(10+i*13.3f,13+k*14,0.3f,0,H,48);
 for(int i=0;i<20;i++)for(int k=0;k<14;k++){float x=1.5f+i*2.9f,z=1.5f+k*2.75f;box(v(x,2.75f,z),v(x+1.2f,2.8f,z+0.3f),2);}
 for(int g=0;g<10;g++){float x=3+g*5.8f;box(v(x,0,2),v(x+0.02f,1.6f,18),4);box(v(x,0,22),v(x+0.02f,1.6f,38),4);}
 for(int d=0;d<240;d++){int i=d%20,k=d/20;float x=1+i*2.9f+rnd()*0.3f,z=2+k*3.1f+rnd()*0.3f;
  box(v(x,0.72f,z),v(x+1.6f,0.75f,z+0.8f),4);for(int l=0;l<4;l++){float lx=x+(l&1)*1.55f,lz=z+(l>>1)*0.75f;box(v(lx,0,lz),v(lx+0.04f,0.72f,lz+0.04f),1);}
  float mx=x+0.5f;box(v(mx,0.75f,z+0.6f),v(mx+0.6f,1.15f,z+0.63f),2);
  float cx=x+0.6f+rnd()*0.3f,cz=z+0.9f+rnd()*0.3f;box(v(cx,0.45f,cz),v(cx+0.5f,0.5f,cz+0.5f),2);box(v(cx,0.5f,cz+0.45f),v(cx+0.5f,1.0f,cz+0.5f),2);
  for(int l=0;l<5;l++){float a=l*1.2566f;box(v(cx+0.25f+0.22f*cosf(a),0,cz+0.25f+0.22f*sinf(a)),v(cx+0.28f+0.22f*cosf(a),0.45f,cz+0.28f+0.22f*sinf(a)),1);}
  box(v(x,2.4f,z+0.3f),v(x+1.6f,2.45f,z+0.5f),2);
  if(d%6==0){V pc=v(x+1.8f,0,z+0.2f);cyl(pc.x,pc.z,0.2f,0,0.4f,24);for(int f=0;f<(int)(120/(DIV*DIV));f++){V q=rdir();leafq(v(pc.x+q.x*0.35f,0.9f+q.y*0.4f,pc.z+q.z*0.35f),0.08f*DIV);}}}}
/* scene 4 (round 5, adversarial foliage): forest 160 x 160 m, 560 trees (trunk, 6 branches, 900 leaf cards), 1,200 bushes, ground. */
static int FOLV=0; /* T8: 1 = canopies and bushes baked as low-poly scattering volumes (ellipsoid shells) instead of leaf cards */
static void ellip(V c,float rx,float ry,float rz,int nu,int nv){for(int i=0;i<nu;i++)for(int j=0;j<nv;j++){float u0=6.2832f*i/nu,u1=6.2832f*(i+1)/nu,v0=3.1416f*j/nv,v1=3.1416f*(j+1)/nv;
 V p00=v(c.x+rx*sinf(v0)*cosf(u0),c.y+ry*cosf(v0),c.z+rz*sinf(v0)*sinf(u0)),p10=v(c.x+rx*sinf(v0)*cosf(u1),c.y+ry*cosf(v0),c.z+rz*sinf(v0)*sinf(u1)),p01=v(c.x+rx*sinf(v1)*cosf(u0),c.y+ry*cosf(v1),c.z+rz*sinf(v1)*sinf(u0)),p11=v(c.x+rx*sinf(v1)*cosf(u1),c.y+ry*cosf(v1),c.z+rz*sinf(v1)*sinf(u1));
 addtri(p00,p10,p11);addtri(p00,p11,p01);}}
static void forest(){float W=160;BX=W;BZ=W;quad(v(0,0,0),v(W,0,0),v(0,0,W),320,320);
 for(int t=0;t<560;t++){float x=2+rnd()*(W-4),z=2+rnd()*(W-4),h=6+rnd()*8;cyl(x,z,0.18f,0,h,24);
  for(int b=0;b<6;b++){float a=rnd()*6.283f,y=h*(0.5f+0.08f*b);V e=v(x+1.8f*cosf(a),y+1.0f,z+1.8f*sinf(a));quad(v(x,y,z),sub(e,v(x,y,z)),v(0.08f,0.08f,0),1,1);}
  if(FOLV){ellip(v(x,h*0.75f,z),2.5f,2.0f,2.5f,12/DIV,8/DIV);continue;}int nl=900/(DIV*DIV);for(int f=0;f<nl;f++){V q=rdir();float r=2.5f*cbrtf((float)rnd());leafq(v(x+q.x*r,h*0.75f+q.y*r*0.8f,z+q.z*r),0.12f*DIV);}}
 for(int b=0;b<1200;b++){float x=rnd()*W,z=rnd()*W;if(FOLV){ellip(v(x,0.6f,z),0.7f,0.45f,0.7f,8/DIV,4/DIV);continue;}int nl=60/(DIV*DIV);for(int f=0;f<nl;f++){V q=rdir();float r=0.7f*cbrtf((float)rnd());leafq(v(x+q.x*r,0.6f+q.y*r*0.6f,z+q.z*r),0.12f*DIV);}}}
static void scene(unsigned long long seed){if(SCN==1){unsigned long long keep=rs;rs=seed;museum();rs=keep;return;}if(SCN==2){unsigned long long keep=rs;rs=seed;urban();rs=keep;return;}if(SCN==3){unsigned long long keep=rs;rs=seed;office();rs=keep;return;}if(SCN==4){unsigned long long keep=rs;rs=seed;forest();rs=keep;return;}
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
 s->n8[id].nc=ns;int kids[8];for(int i=0;i<ns;i++){s->n8[id].lo[i]=s->bn[set[i]].lo;s->n8[id].hi[i]=s->bn[set[i]].hi;s->n8[id].leaf[i]=s->bn[set[i]].cnt>0;s->n8[id].bid[i]=set[i];kids[i]=set[i];}
 for(int i=0;i<ns;i++){if(!s->n8[id].leaf[i]){int c=collapse(kids[i]);s->n8[id].child[i]=c;}else s->n8[id].child[i]=kids[i];}return id;}
static void make(int lod,int div){cur=&SC[lod];DIV=div;scene(12345);S*s=cur;s->ti=malloc(s->ntri*sizeof(int));s->cen=malloc(s->ntri*sizeof(V));for(int i=0;i<s->ntri;i++){s->ti[i]=i;s->cen[i]=mul(add(add(s->tri[i].a,s->tri[i].b),s->tri[i].c),1/3.f);}
 s->bn=malloc(2*s->ntri*sizeof(BN));build(0,s->ntri);s->n8=malloc(s->nbn*sizeof(N8));collapse(0);}
typedef struct{int cap;int*keys;unsigned char*ref;int hand;int*where;long long hit,miss;int*stamp;int isl0;}CL;
static int DKB0=1<<30,DVER=0; /* dynamic keys >= DKB0; L0 copies older than DVER are stale (refit/rebuild invalidates them) */
static CL mk(int cap,int nn){CL c;c.cap=cap;c.keys=malloc(cap*sizeof(int));for(int i=0;i<cap;i++)c.keys[i]=-1;c.ref=calloc(cap,1);c.hand=0;c.where=malloc(nn*sizeof(int));for(int i=0;i<nn;i++)c.where[i]=-1;c.hit=c.miss=0;c.stamp=calloc(cap,sizeof(int));c.isl0=0;return c;}
static int acc(CL*c,int k){int s=c->where[k];if(s>=0){if(c->isl0&&k>=DKB0&&c->stamp[s]!=DVER){c->stamp[s]=DVER;c->miss++;return 0;}c->ref[s]=1;c->hit++;return 1;}c->miss++;for(;;){int h=c->hand;c->hand=(h+1)%c->cap;if(c->keys[h]<0||!c->ref[h]){if(c->keys[h]>=0)c->where[c->keys[h]]=-1;c->keys[h]=k;c->where[k]=h;c->ref[h]=1;c->stamp[h]=DVER;return 0;}c->ref[h]=0;}}
static int LANES=32; /* round 8: env NL */
static CL L0[64],S5,ATOM,AL0[2];
static long long steps,leaves,s5m,atm,paths;
static int SKB0=1<<30; static long long cx[2][7]; /* per class (0 scene, 1 sources): total, L0, S5, bLLC, aL0, store, DRAM */
static void fetch(int k,int lane){int c=k>=SKB0;cx[c][0]++;if(!acc(&L0[lane],k)){if(!acc(&S5,k)){s5m++;cx[c][3]++;}else cx[c][2]++;}else cx[c][1]++;if(!acc(&AL0[lane&1],k)){if(!acc(&ATOM,k)){atm++;cx[c][6]++;}else cx[c][5]++;}else cx[c][4]++;}
static int isect(V o,V d,T*t,float*tt){V e1=sub(t->b,t->a),e2=sub(t->c,t->a),p=cross(d,e2);float det=dot(e1,p);if(fabsf(det)<1e-9f)return 0;float inv=1/det;V s=sub(o,t->a);float u=dot(s,p)*inv;if(u<0||u>1)return 0;V q=cross(s,e1);float w=dot(d,q)*inv;if(w<0||u+w>1)return 0;float x=dot(e2,q)*inv;if(x>1e-4f&&x<*tt){*tt=x;return 1;}return 0;}
/* round 8 (Dec 18 2026): compressed treelet nodes. NODEB = bytes per node slot in every cache (default 80 = CWBVH),
   QB = child-plane bits (0 = exact float boxes); child boxes rounded OUTWARD on a power-of-2 grid of the node's own box,
   as a compressed wide BVH stores them. ASTKB = Atom store KB (default 1024). NL = lanes (default 32). */
static int NODEB=80,QB=0,ASTKB=1024;
static void quant8(N8*a,int n){if(!QB)return;float lv=(float)((1<<QB)-1);for(int k=0;k<n;k++){N8*x=&a[k];V lo=x->lo[0],hi=x->hi[0];
 for(int i=1;i<x->nc;i++){lo=v(fminf(lo.x,x->lo[i].x),fminf(lo.y,x->lo[i].y),fminf(lo.z,x->lo[i].z));hi=v(fmaxf(hi.x,x->hi[i].x),fmaxf(hi.y,x->hi[i].y),fmaxf(hi.z,x->hi[i].z));}
 float e[3]={hi.x-lo.x,hi.y-lo.y,hi.z-lo.z},o[3]={lo.x,lo.y,lo.z},sc[3];for(int j=0;j<3;j++){float d=e[j]/lv;sc[j]=d>0?exp2f(ceilf(log2f(d))):1e-6f;}
 for(int i=0;i<x->nc;i++){float*L=&x->lo[i].x,*H=&x->hi[i].x;for(int j=0;j<3;j++){L[j]=o[j]+floorf((L[j]-o[j])/sc[j])*sc[j];H[j]=o[j]+ceilf((H[j]-o[j])/sc[j])*sc[j];}}}}
static int slab(V o,V id,V lo,V hi,float tmax,float*tn){float t1=(lo.x-o.x)*id.x,t2=(hi.x-o.x)*id.x;float a=fminf(t1,t2),b=fmaxf(t1,t2);t1=(lo.y-o.y)*id.y;t2=(hi.y-o.y)*id.y;a=fmaxf(a,fminf(t1,t2));b=fminf(b,fmaxf(t1,t2));t1=(lo.z-o.z)*id.z;t2=(hi.z-o.z)*id.z;a=fmaxf(a,fminf(t1,t2));b=fminf(b,fmaxf(t1,t2));*tn=a;return b>=fmaxf(a,0)&&a<tmax;}
static float TMAX0=1e30f;
static int HZCLIP=0; static int boxres(V lo,V hi);
static int trace1(S*s,V o,V d,int lane,float*th,int*hitt){V id=v(1/d.x,1/d.y,1/d.z);int st[256],sp=0;st[sp++]=0;float best=TMAX0;int bt=-1;
 while(sp){int n=st[--sp];steps++;fetch(s->keybase+n,lane);N8*x=&s->n8[n];int hs[8];float hd[8];int nh=0;
  for(int i=0;i<x->nc;i++){float tn;if(HZCLIP&&!boxres(x->lo[i],x->hi[i]))continue;if(slab(o,id,x->lo[i],x->hi[i],best,&tn)){
   if(x->leaf[i]){leaves++;fetch(s->keybase+s->nn8+x->child[i],lane);BN*b=&s->bn[x->child[i]];for(int k=b->first;k<b->first+b->cnt;k++){int ti=s->ti[k];if(PORT&&ti>=s->pstart){float tt=best;if(isect(o,d,&s->tri[ti],&tt))ptests++;continue;}if(isect(o,d,&s->tri[ti],&best))bt=ti;}}
   else{hs[nh]=x->child[i];hd[nh]=tn;nh++;}}}
  for(int a=0;a<nh;a++)for(int b=a+1;b<nh;b++)if(hd[b]>hd[a]){float t=hd[a];hd[a]=hd[b];hd[b]=t;int q=hs[a];hs[a]=hs[b];hs[b]=q;}
  for(int a=0;a<nh&&sp<256;a++)st[sp++]=hs[a];}
 *th=best;*hitt=bt;return bt>=0;}
static V rdir(){for(;;){V d=v(rnd()*2-1,rnd()*2-1,rnd()*2-1);float l=dot(d,d);if(l>0.01f&&l<1)return nrm(d);}}

/* ---- round 5: listener-out source tests. NSRC source spheres (radius SRAD) in their own small BVH8 (80 B nodes,
   leaves of <=4 spheres = 64 B), rebuilt per block; every traced segment of a listener-rooted path tests it.
   Its nodes go through the same L0 / S5 / Atom store as the scene, under their own keys. ---- */
static int NSRC=0; static float SRAD=0.5f; static int SLEAF=4; /* spheres per leaf: 4 = 16 B float spheres (64 B leaf), 16 = 4 B quantized spheres (64 B leaf) */ static V*SP; static int*sidx; static BN*sbn; static int nsbn; static N8*sn8; static int nsn8; static int SKB;
static long long ssteps,sleaves,shits;
static int sgax;static int cmps(const void*a,const void*b){float x=((float*)&SP[*(int*)a])[sgax],y=((float*)&SP[*(int*)b])[sgax];return x<y?-1:x>y;}
static int sbuild(int f,int c){int id=nsbn++;BN*n=&sbn[id];n->lo=v(1e30,1e30,1e30);n->hi=v(-1e30,-1e30,-1e30);for(int i=f;i<f+c;i++){V p=SP[sidx[i]];n->lo=v(fminf(n->lo.x,p.x-SRAD),fminf(n->lo.y,p.y-SRAD),fminf(n->lo.z,p.z-SRAD));n->hi=v(fmaxf(n->hi.x,p.x+SRAD),fmaxf(n->hi.y,p.y+SRAD),fmaxf(n->hi.z,p.z+SRAD));}
 n->first=f;n->cnt=c;n->l=n->r=-1;if(c<=SLEAF)return id;V d=sub(n->hi,n->lo);sgax=d.x>d.y?(d.x>d.z?0:2):(d.y>d.z?1:2);qsort(sidx+f,c,sizeof(int),cmps);int h=c/2;int l=sbuild(f,h),r=sbuild(f+h,c-h);sbn[id].l=l;sbn[id].r=r;sbn[id].cnt=0;return id;}
static int scollapse(int b){int id=nsn8++;int set[8],ns=0;set[ns++]=b;
 while(ns<8){int best=-1;float ba=-1;for(int i=0;i<ns;i++)if(sbn[set[i]].cnt==0){V d=sub(sbn[set[i]].hi,sbn[set[i]].lo);float a=d.x*d.y+d.y*d.z+d.z*d.x;if(a>ba){ba=a;best=i;}}if(best<0)break;int x=set[best];set[best]=sbn[x].l;set[ns++]=sbn[x].r;}
 sn8[id].nc=ns;for(int i=0;i<ns;i++){sn8[id].lo[i]=sbn[set[i]].lo;sn8[id].hi[i]=sbn[set[i]].hi;sn8[id].leaf[i]=sbn[set[i]].cnt>0;}
 for(int i=0;i<ns;i++)sn8[id].child[i]=sn8[id].leaf[i]?set[i]:scollapse(set[i]);return id;}
static void srcbuild(){nsbn=0;nsn8=0;for(int i=0;i<NSRC;i++)sidx[i]=i;sbuild(0,NSRC);scollapse(0);quant8(sn8,nsn8);}
static void srctest(V o,V d,float tmax,int lane){V id=v(1/d.x,1/d.y,1/d.z);int st[64],sp=0;st[sp++]=0;
 while(sp){int n=st[--sp];ssteps++;fetch(SKB+n,lane);N8*x=&sn8[n];
  for(int i=0;i<x->nc;i++){float tn;if(!slab(o,id,x->lo[i],x->hi[i],tmax,&tn))continue;
   if(x->leaf[i]){sleaves++;fetch(SKB+2*NSRC+x->child[i],lane);BN*b=&sbn[x->child[i]];for(int k=b->first;k<b->first+b->cnt;k++){V oc=sub(SP[sidx[k]],o);float tc=dot(oc,d);if(tc>0&&tc<tmax&&dot(oc,oc)-tc*tc<SRAD*SRAD)shits++;}}
   else if(sp<64)st[sp++]=x->child[i];}}}

/* ---- round 5: Horizon Tail measurement (Sonoral X28 Zone Streaming). Zones: rooms (scene 0), halls 20 x 14 m (1),
   city blocks 42 x 42 m (2), office bays 10 x 10 m (3), forest cells 20 x 20 m (4). Resident set = the N zones whose
   centres are nearest the listener (N = 4 and 15). A path "leaves" at the first segment whose hit point lies in a
   non-resident zone; that segment and all later ones count as outside. Energy per segment = 0.88^bounce (alpha 0.12). ---- */
static int HZ=0,HZEND=0; static long long hzended,hzsegs; static double hz_st[2][2],hz_en[2][2]; /* [N4/N15][inside/outside] */
static float ZW,ZD;
static void zgrid(){ZW=RW;ZD=RD;if(SCN==1){ZW=20;ZD=14;}if(SCN==2){ZW=42;ZD=42;}if(SCN==3){ZW=10;ZD=10;}if(SCN==4){ZW=20;ZD=20;}}
static int zoneof(V p){int zx=(int)floorf(p.x/ZW),zz=(int)floorf(p.z/ZD);return (zx+1000)*10000+(zz+1000);} /* round 13: offset so zones outside the scene bounds get unique ids */
static int resN[2][16],nres[2];
static void resset(V L){int nx=(int)(BX/ZW)+1,nz=(int)(BZ/ZD)+1;for(int k=0;k<2;k++){int N=k?15:4;nres[k]=0;
 for(int c=0;c<N;c++){float bd=1e30f;int bi=-1;for(int i=0;i<nx;i++)for(int j=0;j<nz;j++){int id=(i+1000)*10000+(j+1000),used=0;for(int q=0;q<nres[k];q++)if(resN[k][q]==id)used=1;if(used)continue;float dx=(i+0.5f)*ZW-L.x,dz=(j+0.5f)*ZD-L.z,dd=dx*dx+dz*dz;if(dd<bd){bd=dd;bi=id;}}resN[k][nres[k]++]=bi;}}}
static int boxres(V lo,V hi){int k=HZEND-1;for(int q=0;q<nres[k];q++){int zx=resN[k][q]/10000-1000,zz=resN[k][q]%10000-1000;if(hi.x>=zx*ZW&&lo.x<=(zx+1)*ZW&&hi.z>=zz*ZD&&lo.z<=(zz+1)*ZD)return 1;}return 0;}
static int isres(int k,int z){for(int q=0;q<nres[k];q++)if(resN[k][q]==z)return 1;return 0;}

/* ---- round 7: dynamic geometry. A second BLAS (DY) holds the movers: crowd agents (0.5 x 1.8 x 0.35 m boxes,
   1.4 m/s random walk) or hinged doors in the rooms scene (1 x 2.1 m panels swinging 0-90 deg, 1 s per swing).
   Each segment traces DY, then the static BLAS up to DY's hit (two-level, as V1's TLAS over instanced BLAS).
   Per block, the SBP either refits DY (same topology, new boxes), rebuilds it (SAH), or refits only when some
   vertex has moved more than DQ metres since the last update (motion quantum); between updates SoRT sees the
   last-built geometry. Every update invalidates DY nodes in the L0s (S5 and Atom store take the SBP's pushed copy). ---- */
static S DY; static int DYN=0,NDYN=0,DPOL=0; static float AGE=0,DQ=0.01f; static V*MP,*MV; static float*MA,*MW; static double t_build=0,t_refit=0; static long long n_build=0,n_refit=0,n_upd=0;
#include <time.h>
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static void dyn_tris(){S*sv=cur;cur=&DY;DY.ntri=0;int kd=DIV;DIV=1;
 for(int i=0;i<NDYN;i++){if(DYN==1){V p=MP[i];box(v(p.x-0.25f,0,p.z-0.175f),v(p.x+0.25f,1.8f,p.z+0.175f),1);}
  else{V h=MP[i];float a=MA[i];int ax=i&1;V u=ax?v(cosf(a),0,sinf(a)):v(sinf(a),0,cosf(a));quad(h,u,v(0,2.1f,0),1,1);}}
 DIV=kd;cur=sv;}
static void dyn_build(){double t=now();S*sv=cur;cur=&DY;DY.nbn=0;DY.nn8=0;for(int i=0;i<DY.ntri;i++){DY.ti[i]=i;DY.cen[i]=mul(add(add(DY.tri[i].a,DY.tri[i].b),DY.tri[i].c),1/3.f);}build(0,DY.ntri);collapse(0);cur=sv;t_build+=now()-t;n_build++;DVER++;}
static void dyn_refit(){double t=now();S*sv=cur;cur=&DY;for(int id=DY.nbn-1;id>=0;id--){BN*n=&DY.bn[id];if(n->cnt>0)bound(n->first,n->cnt,&n->lo,&n->hi);else{BN*l=&DY.bn[n->l],*r=&DY.bn[n->r];n->lo=v(fminf(l->lo.x,r->lo.x),fminf(l->lo.y,r->lo.y),fminf(l->lo.z,r->lo.z));n->hi=v(fmaxf(l->hi.x,r->hi.x),fmaxf(l->hi.y,r->hi.y),fmaxf(l->hi.z,r->hi.z));}}
 for(int k=0;k<DY.nn8;k++)for(int i=0;i<DY.n8[k].nc;i++){DY.n8[k].lo[i]=DY.bn[DY.n8[k].bid[i]].lo;DY.n8[k].hi[i]=DY.bn[DY.n8[k].bid[i]].hi;}cur=sv;t_refit+=now()-t;n_refit++;DVER++;}
static void dyn_init(){MP=malloc(NDYN*sizeof(V));MV=malloc(NDYN*sizeof(V));MA=malloc(NDYN*sizeof(float));MW=malloc(NDYN*sizeof(float));
 for(int i=0;i<NDYN;i++){if(DYN==1){float x,z;if(SCN==2){if(rnd()<.5f){x=rnd()*BX;z=floorf(rnd()*UN)*42-6+(rnd()*8-4);}else{z=rnd()*BZ;x=floorf(rnd()*UN)*42-6+(rnd()*8-4);}}else{x=rnd()*BX;z=rnd()*BZ;}MP[i]=v(x,0,z);float h=rnd()*6.283f;MV[i]=v(1.4f*cosf(h),0,1.4f*sinf(h));}
  else{int r=i>>1,rx=r/RZN,rz=r%RZN;float x0=rx*RW,z0=rz*RD;MP[i]=(i&1)?v(x0,0,z0+RD/2-0.5f):v(x0+RW/2-0.5f,0,z0);MA[i]=rnd()*1.5708f;MW[i]=(rnd()<.5f?1:-1)*1.5708f;}}
 DY.cap=NDYN*12+16;DY.tri=malloc(DY.cap*sizeof(T));DY.ti=malloc(DY.cap*sizeof(int));DY.cen=malloc(DY.cap*sizeof(V));DY.bn=malloc(2*DY.cap*sizeof(BN));DY.n8=malloc(2*DY.cap*sizeof(N8));DY.pstart=1<<30;}
static void dyn_move(float dt){for(int i=0;i<NDYN;i++){if(DYN==1){if(rnd()<dt/2){float h=rnd()*6.283f;MV[i]=v(1.4f*cosf(h),0,1.4f*sinf(h));}V p=add(MP[i],mul(MV[i],dt));if(p.x<0.3f||p.x>BX-0.3f)MV[i].x=-MV[i].x;if(p.z<0.3f||p.z>BZ-0.3f)MV[i].z=-MV[i].z;MP[i]=add(MP[i],mul(MV[i],dt));}
  else{MA[i]+=MW[i]*dt;if(MA[i]>1.5708f){MA[i]=1.5708f;MW[i]=-MW[i];}if(MA[i]<0){MA[i]=0;MW[i]=-MW[i];}}}}
static float dyn_maxmove(V*old){float m=0;for(int i=0;i<NDYN;i++){if(DYN==1){V d=sub(MP[i],old[i]);m=fmaxf(m,sqrtf(dot(d,d)));}else m=fmaxf(m,fabsf(MA[i]-old[i].x)*1.0f);}return m;}
static V*LASTP; static int TRACEDY=1;
static void dyn_block(float dt){dyn_move(dt);
 if(DPOL==2){float mm=dyn_maxmove(LASTP);if(mm<DQ)return;}
 for(int i=0;i<NDYN;i++)LASTP[i]=DYN==1?MP[i]:v(MA[i],0,0);dyn_tris();n_upd++;if(DPOL==1)dyn_build();else dyn_refit();}
static S*HITS; static long long dysteps,dyhits; static int pathdy;
static int tracedyn(S*s,V o,V d,int lane,float*th,int*ht){if(NDYN<=0){HITS=s;return trace1(s,o,d,lane,th,ht);}
 float td;int hd;TMAX0=1e30f;long long s0=steps;int a=trace1(&DY,o,d,lane,&td,&hd);dysteps+=steps-s0;TMAX0=a?td:1e30f;int b=trace1(s,o,d,lane,th,ht);TMAX0=1e30f;
 if(b){HITS=s;return 1;}if(a){HITS=&DY;*th=td;*ht=hd;pathdy=1;return 1;}return 0;}
typedef struct{V o,d;unsigned long long key;int alive;float len,E;int lis,out4,out15,probe,nzv,zv[20];}R;
/* round 13, A7 probe-driven resident set: in block 0, probe rays score every zone they have passed through by the
   listener energy they deliver before 80 ms; from block 1 the N = 15 set is the 15 highest-scoring zones. */
static int A7=0,A7COST=0,A7N=0,a7id[4096];static double a7sc[4096];
static void a7add(int z,double e){for(int q=0;q<A7N;q++)if(a7id[q]==z){a7sc[q]+=e;return;}if(A7N<4096){a7id[A7N]=z;a7sc[A7N++]=e;}}
static int ECHO=0,PROBE=64;static double EG[11][1000]; /* 5-10: probe rays (1 in PROBE listener rays): all, in4, in15, cross4, cross15 */
static int SORT;
static unsigned long long part(unsigned x){unsigned long long r=0;for(int i=0;i<10;i++)r|=((unsigned long long)((x>>i)&1))<<(3*i);return r;}
static unsigned long long keyof(V o,V d){
 if(SORT==1){int cx=(int)(o.x/RW),cz=(int)(o.z/RD);int oct=(d.x>0)|((d.y>0)<<1)|((d.z>0)<<2);int az=(int)((atan2f(d.z,d.x)+3.1416f)/6.2832f*16)&15;return ((unsigned long long)(cx*RZN+cz)<<8)|(oct<<4)|az;}
 /* SORT 2: Morton code of origin on a 0.5 m grid (high bits) + 64 direction bins (octahedral 8x8) */
 unsigned qx=(unsigned)(o.x/0.5f)&1023,qy=(unsigned)(o.y/0.5f)&1023,qz=(unsigned)(o.z/0.5f)&1023;unsigned long long m=part(qx)|(part(qy)<<1)|(part(qz)<<2);
 float s=fabsf(d.x)+fabsf(d.y)+fabsf(d.z);float px=d.x/s,pz=d.z/s;if(d.y<0){float tx=(1-fabsf(pz))*(px>=0?1:-1),tz=(1-fabsf(px))*(pz>=0?1:-1);px=tx;pz=tz;}
 int bx=(int)((px+1)*4);if(bx>7)bx=7;int bz=(int)((pz+1)*4);if(bz>7)bz=7;return (m<<6)|(bx*8+bz);}
static int cmpr(const void*a,const void*b){unsigned long long x=((R*)a)->key,y=((R*)b)->key;return x<y?-1:x>y;}
int main(int argc,char**argv){int P=atoi(argv[1]),B=atoi(argv[2]),BO=atoi(argv[3]);SORT=atoi(argv[4]);int WF=atoi(argv[5]),LODB=atoi(argv[6]);LEAFMAX=atoi(argv[7]);int L0KB=atoi(argv[8]),AL0KB=atoi(argv[9]);rs+=atoi(argv[10]);SCN=argc>11?atoi(argv[11]):0;float HLOD=argc>12?atof(argv[12]):1e-3f;SAH=argc>13?atoi(argv[13]):0;NSRC=argc>14?atoi(argv[14]):0;SLEAF=argc>15?atoi(argv[15]):4;FOLV=argc>16?atoi(argv[16]):0;HZ=argc>17?atoi(argv[17]):0;PORT=argc>18?atoi(argv[18]):0;DYN=argc>19?atoi(argv[19]):0;NDYN=argc>20?atoi(argv[20]):0;DPOL=argc>21?atoi(argv[21]):0;AGE=argc>22?atof(argv[22]):0;if(argc>23)DQ=atof(argv[23]);if(!DYN)NDYN=0;SC[0].pstart=SC[1].pstart=1<<30;zgrid();
 {char*e;if((e=getenv("NODEB")))NODEB=atoi(e);if((e=getenv("QB")))QB=atoi(e);if((e=getenv("ASTKB")))ASTKB=atoi(e);if((e=getenv("NL")))LANES=atoi(e);if((e=getenv("HZEND")))HZEND=atoi(e);if((e=getenv("HZCLIP")))HZCLIP=atoi(e);if((e=getenv("ECHO")))ECHO=atoi(e);if((e=getenv("PROBE")))PROBE=atoi(e);if((e=getenv("A7")))A7=atoi(e);if((e=getenv("A7COST")))A7COST=atoi(e); /* A7COST=1: score in block 0, then trace with the A7 set and HZCLIP/HZEND, no echogram (clean cache statistics) */}
 make(0,1);make(1,2);quant8(SC[0].n8,SC[0].nn8);quant8(SC[1].n8,SC[1].nn8);SC[0].keybase=0;SC[1].keybase=SC[0].nn8+SC[0].nbn;int NK=SC[1].keybase+SC[1].nn8+SC[1].nbn;SKB=NK;SKB0=NK;if(NDYN>0){dyn_init();DY.keybase=NK;DKB0=NK;NK+=4*DY.cap+16;SKB=NK;SKB0=NK;}if(NSRC>0){NK+=4*NSRC+8;SP=malloc(NSRC*sizeof(V));sidx=malloc(NSRC*sizeof(int));sbn=malloc(2*NSRC*sizeof(BN));sn8=malloc(2*NSRC*sizeof(N8));}
 for(int l=0;l<LANES;l++)L0[l]=mk(L0KB*1024/NODEB,NK);S5=mk(4*1048576/NODEB,NK);ATOM=mk(ASTKB*1024/NODEB,NK);for(int l=0;l<2;l++)AL0[l]=mk(AL0KB*1024/NODEB,NK);for(int l=0;l<LANES;l++)L0[l].isl0=1;AL0[0].isl0=AL0[1].isl0=1;
 if(NDYN>0){LASTP=malloc(NDYN*sizeof(V));dyn_tris();dyn_build();for(float t=0;t<AGE;t+=0.05f)dyn_move(0.05f);dyn_tris();dyn_refit();for(int i=0;i<NDYN;i++)LASTP[i]=DYN==1?MP[i]:v(MA[i],0,0);t_build=t_refit=0;n_build=n_refit=0;}
 fprintf(stderr,"fine: %d tris %d nodes (%.1f MB) | coarse: %d tris %d nodes (%.1f MB)\n",SC[0].ntri,SC[0].nn8,SC[0].nn8*80/1048576.,SC[1].ntri,SC[1].nn8,SC[1].nn8*80/1048576.);
 R*r=malloc(sizeof(R)*P);
 for(int blk=0;blk<B;blk++){V L=v(RW*(RXN/2)+0.5f+1.5f*blk*(128/48000.f),1.6f,RD*(RZN/2)+RD/2);float SPX=RW*1.5f,SPZ=RD*1.5f;
  if(SCN==1){L=v(BX/2+1+1.5f*blk*(128/48000.f),1.6f,BZ/2+0.5f);SPX=20;SPZ=14;}
  if(SCN==2){L=v(BX/2-6+1.5f*blk*(128/48000.f),1.6f,BZ/2-6);SPX=40;SPZ=40;}
  if(SCN==3){L=v(BX/2+0.3f+1.5f*blk*(128/48000.f),1.2f,BZ/2+0.4f);SPX=15;SPZ=10;}
  if(SCN==4){L=v(BX/2+1.5f*blk*(128/48000.f),1.6f,BZ/2);SPX=15;SPZ=15;}
  {char*e;if((e=getenv("LX")))L.x=atof(e)+1.5f*blk*(128/48000.f);if((e=getenv("LZ")))L.z=atof(e);if((e=getenv("LY")))L.y=atof(e);} /* round 12: listener position override */
  V src[64];for(int s=0;s<64;s++){src[s]=v(fminf(fmaxf(L.x+(rnd()*2-1)*SPX,0.3f),BX-0.3f),0.3f+rnd()*2.4f,fminf(fmaxf(L.z+(rnd()*2-1)*SPZ,0.3f),BZ-0.3f));
   if(SCN==2){if(rnd()<0.5f)src[s].x=floorf(src[s].x/42)*42-6+(rnd()*8-4);else src[s].z=floorf(src[s].z/42)*42-6+(rnd()*8-4);} /* on a street */}
  if(blk==1){for(int l=0;l<LANES;l++)L0[l].hit=L0[l].miss=0;S5.hit=S5.miss=0;ATOM.hit=ATOM.miss=0;AL0[0].hit=AL0[0].miss=AL0[1].hit=AL0[1].miss=0;steps=leaves=s5m=atm=paths=0;hzended=hzsegs=0;ptests=0;dysteps=0;dyhits=0;n_upd=0;ssteps=sleaves=shits=0;memset(cx,0,sizeof cx);}
  if(HZ||HZEND||ECHO)resset(L);
  if(A7&&blk>0){int nr[16],n=0;static int used[4096];memcpy(nr,resN[1],sizeof nr);memset(used,0,sizeof used);
   while(n<15){int b=-1;for(int q=0;q<A7N;q++)if(!used[q]&&(b<0||a7sc[q]>a7sc[b]))b=q;if(b<0||a7sc[b]<=0)break;used[b]=1;resN[1][n++]=a7id[b];}
   for(int q=0;q<15&&n<15;q++){int dup=0;for(int w=0;w<n;w++)if(resN[1][w]==nr[q])dup=1;if(!dup)resN[1][n++]=nr[q];}nres[1]=n;}
  if(NDYN>0)dyn_block(128/48000.f);
  if(NSRC>0){for(int k=0;k<NSRC;k++){V q=v(fminf(fmaxf(L.x+(rnd()*2-1)*SPX*2,0.3f),BX-0.3f),0.3f+rnd()*2.4f,fminf(fmaxf(L.z+(rnd()*2-1)*SPZ*2,0.3f),BZ-0.3f));
    if(SCN==2){if(rnd()<0.5f)q.x=floorf(q.x/42)*42-6+(rnd()*8-4);else q.z=floorf(q.z/42)*42-6+(rnd()*8-4);}SP[k]=q;}srcbuild();}
  for(int i=0;i<P;i++){r[i].o=(NSRC!=0||(i&1))?L:src[(i>>1)&63];r[i].d=rdir();r[i].alive=1;r[i].lis=(NSRC!=0||(i&1));r[i].len=0;r[i].E=1;r[i].out4=r[i].out15=0;r[i].probe=r[i].lis&&((i>>1)%PROBE==0);r[i].nzv=0;}
  if(!WF){ if(SORT){for(int i=0;i<P;i++)r[i].key=keyof(r[i].o,r[i].d);qsort(r,P,sizeof(R),cmpr);}
   for(int i=0;i<P;i++){int lane=SORT?(int)((long long)i*LANES/P):i%LANES;V o=r[i].o,d=r[i].d;
    int out[2]={0,0};double E=1;pathdy=0;
    for(int b=0;b<BO;b++){S*s=(LODB>=0&&b>=LODB)?&SC[1]:&SC[0];float th;int ht;long long s0=steps;int hit=tracedyn(s,o,d,lane,&th,&ht);
     if(HZ&&blk>0){if(hit){int z=zoneof(add(o,mul(d,th)));for(int k=0;k<2;k++)if(!isres(k,z))out[k]=1;}for(int k=0;k<2;k++){hz_st[k][out[k]]+=steps-s0;hz_en[k][out[k]]+=E;}}E*=0.88;
     if(!hit){if(NSRC>0)srctest(o,d,1e4f,lane);break;}if(NSRC>0)srctest(o,d,th,lane);T*t=&HITS->tri[ht];V n=nrm(cross(sub(t->b,t->a),sub(t->c,t->a)));if(dot(n,d)>0)n=mul(n,-1);o=add(add(o,mul(d,th)),mul(n,(LODB>0&&b+1==LODB)?HLOD:1e-3f));V rr=sub(d,mul(n,2*dot(d,n)));V q=rdir();if(dot(q,n)<0)q=mul(q,-1);d=nrm(add(mul(rr,0.7f),mul(q,0.3f)));}
    dyhits+=pathdy;paths++;}}
  else{ for(int b=0;b<BO;b++){S*s=(LODB>=0&&b>=LODB)?&SC[1]:&SC[0];
    if(SORT){for(int i=0;i<P;i++)r[i].key=r[i].alive?keyof(r[i].o,r[i].d):~0ULL;qsort(r,P,sizeof(R),cmpr);}
    int na=0;for(int i=0;i<P;i++)na+=r[i].alive;int k=0;
    for(int i=0;i<P;i++){if(!r[i].alive)continue;int lane=SORT?(int)((long long)k*LANES/na):k%LANES;k++;float th;int ht;
     if(!tracedyn(s,r[i].o,r[i].d,lane,&th,&ht)){if(NSRC>0)srctest(r[i].o,r[i].d,1e4f,lane);r[i].alive=0;continue;}if(NSRC>0)srctest(r[i].o,r[i].d,th,lane);hzsegs++;if(ECHO&&A7&&blk==0&&r[i].probe){V h=add(r[i].o,mul(r[i].d,th));r[i].len+=th;int z=zoneof(h);int seen=0;for(int q=0;q<r[i].nzv;q++)if(r[i].zv[q]==z)seen=1;if(!seen&&r[i].nzv<20)r[i].zv[r[i].nzv++]=z;
       V tl=sub(L,h);float dl=sqrtf(dot(tl,tl));V dd=mul(tl,1/dl);float ts;int hs;V h2=add(h,mul(dd,2e-3f));
       if((!tracedyn(s,h2,dd,lane,&ts,&hs)||ts>dl-0.01f)&&(r[i].len+dl)/0.343f<80){double e=r[i].E*0.88/(dl*dl+1);for(int q=0;q<r[i].nzv;q++)a7add(r[i].zv[q],e);}
       r[i].E*=0.88f;}
     if(ECHO&&!A7COST&&blk>0&&r[i].lis){V h=add(r[i].o,mul(r[i].d,th));r[i].len+=th;int z=zoneof(h);
       if(!r[i].out4&&!isres(0,z)){r[i].out4=1;int tb=(int)(r[i].len/0.343f);if(tb<1000){EG[3][tb]+=r[i].E;if(r[i].probe)EG[8][tb]+=r[i].E;}}
       if(!r[i].out15&&!isres(1,z)){r[i].out15=1;int tb=(int)(r[i].len/0.343f);if(tb<1000){EG[4][tb]+=r[i].E;if(r[i].probe)EG[9][tb]+=r[i].E;}}
       V tl=sub(L,h);float dl=sqrtf(dot(tl,tl));V dd=mul(tl,1/dl);float ts;int hs;V h2=add(h,mul(dd,2e-3f));
       if(!tracedyn(s,h2,dd,lane,&ts,&hs)||ts>dl-0.01f){double e=r[i].E*0.88/(dl*dl+1);int tb=(int)((r[i].len+dl)/0.343f);if(tb<1000){EG[0][tb]+=e;if(!r[i].out4)EG[1][tb]+=e;if(!r[i].out15)EG[2][tb]+=e;if(r[i].probe){EG[5][tb]+=e;if(!r[i].out4)EG[6][tb]+=e;if(!r[i].out15)EG[7][tb]+=e;}}}
       r[i].E*=0.88f;}
     if(HZEND&&!isres(HZEND-1,zoneof(add(r[i].o,mul(r[i].d,th))))){hzended++;r[i].alive=0;continue;}T*t=&HITS->tri[ht];V d=r[i].d;V n=nrm(cross(sub(t->b,t->a),sub(t->c,t->a)));if(dot(n,d)>0)n=mul(n,-1);r[i].o=add(add(r[i].o,mul(d,th)),mul(n,(LODB>0&&b+1==LODB)?HLOD:1e-3f));V rr=sub(d,mul(n,2*dot(d,n)));V q=rdir();if(dot(q,n)<0)q=mul(q,-1);r[i].d=nrm(add(mul(rr,0.7f),mul(q,0.3f)));}}
   paths+=P;}}
 if(ECHO){char*f=getenv("ECHOF");FILE*fo=fopen(f?f:"echo.txt","w");for(int b=0;b<1000;b++)fprintf(fo,"%d %g %g %g %g %g %g %g %g %g %g\n",b,EG[0][b],EG[1][b],EG[2][b],EG[3][b],EG[4][b],EG[5][b],EG[6][b],EG[7][b],EG[8][b],EG[9][b]);fclose(fo);}
 long long h=0,m=0;for(int l=0;l<LANES;l++){h+=L0[l].hit;m+=L0[l].miss;}double tot=h+m;long long ah=AL0[0].hit+AL0[1].hit;
 if(NDYN>0)printf("DYN=%d N=%d pol=%d age=%.1fs | dyn tris %d dyn nodes %d | dyn steps/path %.2f | paths touching a mover %.1f%% (path-at-a-time runs) | updates/block %.2f | build %.1f us refit %.1f us (this CPU, 1 thread) | ",DYN,NDYN,DPOL,AGE,DY.ntri,DY.nn8,dysteps/(double)paths,100.0*dyhits/(double)paths,n_upd/(double)(B-1),n_build?1e6*t_build/n_build:0,n_refit?1e6*t_refit/n_refit:0);
 if(PORT)printf("PORT portal crossings/path %.3f | ",ptests/(double)paths);
 if(HZ)printf("HZ N=4: steps out %.2f%% energy out %.2f%% | N=15: steps out %.2f%% energy out %.2f%% | ",100*hz_st[0][1]/(hz_st[0][0]+hz_st[0][1]),100*hz_en[0][1]/(hz_en[0][0]+hz_en[0][1]),100*hz_st[1][1]/(hz_st[1][0]+hz_st[1][1]),100*hz_en[1][1]/(hz_en[1][0]+hz_en[1][1]));
 if(NSRC!=0){double a=cx[0][0]?cx[0][0]:1,b=cx[1][0]?cx[1][0]:1;printf("NSRC=%d srcnodes/path %.2f srcleaves/path %.2f srchits/path %.3f | scene R4 %.2f/%.2f/%.3f Atom %.2f/%.2f/%.3f | src R4 %.2f/%.2f/%.3f Atom %.2f/%.2f/%.3f | ",NSRC,ssteps/(double)paths,sleaves/(double)paths,shits/(double)paths,
  100*cx[0][1]/a,100*cx[0][2]/a,100*cx[0][3]/a,100*cx[0][4]/a,100*cx[0][5]/a,100*cx[0][6]/a,100*cx[1][1]/b,100*cx[1][2]/b,100*cx[1][3]/b,100*cx[1][4]/b,100*cx[1][5]/b,100*cx[1][6]/b);}
 printf("HZCLIP=%d HZEND=%d ended %.2f%% of hit segments | NODEB=%d QB=%d ASTKB=%d NL=%d | ",HZCLIP,HZEND,hzsegs?100.0*hzended/hzsegs:0,NODEB,QB,ASTKB,LANES);printf("P=%d BO=%d sort=%d wf=%d lodb=%d leaf=%d L0=%dKB aL0=%dKB | nodes/path %.1f leaves/path %.1f | R4 L0 %.1f S5 %.1f bLLC %.2f | Atom L0 %.1f store %.1f DRAM %.2f\n",
  P,BO,SORT,WF,LODB,LEAFMAX,L0KB,AL0KB,steps/(double)paths,leaves/(double)paths,100*h/tot,100*S5.hit/tot,100*s5m/tot,100*ah/tot,100*ATOM.hit/tot,100*atm/tot);
 return 0;}
