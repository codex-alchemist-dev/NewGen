/* SoRT V2 locality trace (Dec 17 2026). Synthetic multi-room acoustic proxy scene,
   BVH8 (80 B nodes), listener- and source-rooted acoustic ray paths, LRU node caches.
   Measures node-fetch hit rates for: per-lane L0 (32 KB) x 32 lanes, shared S5 (4 MB),
   Atom 1 MB store; unsorted vs coherence-sorted rays.
   Build: cc -O2 -o trace trace.c -lm      Run: ./trace <paths_per_block> <blocks> <bounces> <seed> */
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
typedef struct{V a,b,c;}T;
static T*tri;static int ntri,captri;
static unsigned long long rs=88172645463325252ULL;
static double rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
static void addtri(V a,V b,V c){if(ntri==captri){captri=captri?captri*2:65536;tri=realloc(tri,captri*sizeof(T));}tri[ntri].a=a;tri[ntri].b=b;tri[ntri].c=c;ntri++;}
/* quad subdivided into n x m cells, 2 tris each */
static void quad(V o,V u,V w,int n,int m){for(int i=0;i<n;i++)for(int j=0;j<m;j++){V p=add(o,add(mul(u,(float)i/n),mul(w,(float)j/m)));V du=mul(u,1.f/n),dw=mul(w,1.f/m);addtri(p,add(p,du),add(add(p,du),dw));addtri(p,add(add(p,du),dw),add(p,dw));}}
static void box(V lo,V hi,int s){V d=sub(hi,lo);
 quad(lo,v(d.x,0,0),v(0,d.y,0),s,s);quad(v(lo.x,lo.y,hi.z),v(d.x,0,0),v(0,d.y,0),s,s);
 quad(lo,v(d.x,0,0),v(0,0,d.z),s,s);quad(v(lo.x,hi.y,lo.z),v(d.x,0,0),v(0,0,d.z),s,s);
 quad(lo,v(0,d.y,0),v(0,0,d.z),s,s);quad(v(hi.x,lo.y,lo.z),v(0,d.y,0),v(0,0,d.z),s,s);}
static int RX=6,RZ=5,L0KB=32;
#define RW 6.f
#define RD 5.f
#define RH 3.f
static void scene(){ /* RX x RZ rooms; walls tessellated, doorways, furniture; ~8,400 tris/room */
 for(int i=0;i<RX;i++)for(int k=0;k<RZ;k++){float x0=i*RW,z0=k*RD;
  quad(v(x0,0,z0),v(RW,0,0),v(0,0,RD),24,20); quad(v(x0,RH,z0),v(RW,0,0),v(0,0,RD),24,20); /* floor, ceiling 1,920 */
  /* wall along x at z0 with doorway 1 m wide, 2.1 m high, centred */
  float dx=x0+RW/2-0.5f;
  quad(v(x0,0,z0),v(dx-x0,0,0),v(0,RH,0),20,12); quad(v(dx+1,0,z0),v(x0+RW-dx-1,0,0),v(0,RH,0),20,12); quad(v(dx,2.1f,z0),v(1,0,0),v(0,RH-2.1f,0),4,4);
  float dz=z0+RD/2-0.5f;
  quad(v(x0,0,z0),v(0,0,dz-z0),v(0,RH,0),18,12); quad(v(x0,0,dz+1),v(0,0,z0+RD-dz-1),v(0,RH,0),18,12); quad(v(x0,2.1f,dz),v(0,0,1),v(0,RH-2.1f,0),4,4);
  for(int f=0;f<10;f++){float fx=x0+0.5f+rnd()*(RW-2),fz=z0+0.5f+rnd()*(RD-2),w=0.4f+rnd()*1.0f,h=0.4f+rnd()*1.4f,d=0.4f+rnd()*1.0f;box(v(fx,0,fz),v(fx+w,h,fz+d),8);} }
 /* outer walls */
 quad(v(RX*RW,0,0),v(0,0,RZ*RD),v(0,RH,0),RZ*18,12); quad(v(0,0,RZ*RD),v(RX*RW,0,0),v(0,RH,0),RX*20,12);
}
/* ---- binary BVH (median split), then collapse to 8-wide ---- */
typedef struct{V lo,hi;int l,r,first,cnt;}BN; static BN*bn;static int nbn; static int*ti; static V*cen;
static void bound(int f,int c,V*lo,V*hi){*lo=v(1e30,1e30,1e30);*hi=v(-1e30,-1e30,-1e30);for(int i=f;i<f+c;i++){T*t=&tri[ti[i]];V p[3]={t->a,t->b,t->c};for(int j=0;j<3;j++){lo->x=fminf(lo->x,p[j].x);lo->y=fminf(lo->y,p[j].y);lo->z=fminf(lo->z,p[j].z);hi->x=fmaxf(hi->x,p[j].x);hi->y=fmaxf(hi->y,p[j].y);hi->z=fmaxf(hi->z,p[j].z);}}}
static int gax;static int cmpc(const void*a,const void*b){float x=((float*)&cen[*(int*)a])[gax],y=((float*)&cen[*(int*)b])[gax];return x<y?-1:x>y;}
static int build(int f,int c){int id=nbn++;BN*n=&bn[id];bound(f,c,&n->lo,&n->hi);n->first=f;n->cnt=c;n->l=n->r=-1;
 if(c<=4)return id; V d=sub(n->hi,n->lo);gax=d.x>d.y?(d.x>d.z?0:2):(d.y>d.z?1:2);qsort(ti+f,c,sizeof(int),cmpc);int h=c/2;
 int l=build(f,h);int r=build(f+h,c-h);bn[id].l=l;bn[id].r=r;bn[id].cnt=0;return id;}
typedef struct{V lo[8],hi[8];int child[8];int nc;int leaf[8];}N8; /* leaf[k]: child k is a tri leaf (binary node id) */
static N8*n8;static int nn8;
static float area(BN*b){V d=sub(b->hi,b->lo);return d.x*d.y+d.y*d.z+d.z*d.x;}
static int collapse(int b){int id=nn8++;int set[8],ns=0;set[ns++]=b;
 while(ns<8){int best=-1;float ba=-1;for(int i=0;i<ns;i++)if(bn[set[i]].cnt==0){float a=area(&bn[set[i]]);if(a>ba){ba=a;best=i;}}if(best<0)break;int x=set[best];set[best]=bn[x].l;set[ns++]=bn[x].r;}
 N8 tmp;tmp.nc=ns;int kids[8];for(int i=0;i<ns;i++){tmp.lo[i]=bn[set[i]].lo;tmp.hi[i]=bn[set[i]].hi;tmp.leaf[i]=bn[set[i]].cnt>0;kids[i]=set[i];}
 n8[id]=tmp; for(int i=0;i<ns;i++){ if(!tmp.leaf[i]){int c=collapse(kids[i]);n8[id].child[i]=c;} else n8[id].child[i]=kids[i]; }
 return id;}
/* ---- LRU cache keyed by node id (one 80 B node per entry) ---- */
typedef struct{int cap,n;int*key;long long*stamp;int*slot_of;long long clk;long long hit,miss;int*heapdummy;}C;
/* simple: slot_of[node] -> slot or -1; eviction by scanning is too slow; use clock (second-chance) approximation of LRU */
typedef struct{int cap;int*keys;unsigned char*ref;int hand;int*where;long long hit,miss;}CL;
static CL mk(int cap,int nn){CL c;c.cap=cap;c.keys=malloc(cap*sizeof(int));for(int i=0;i<cap;i++)c.keys[i]=-1;c.ref=calloc(cap,1);c.hand=0;c.where=malloc(nn*sizeof(int));for(int i=0;i<nn;i++)c.where[i]=-1;c.hit=c.miss=0;return c;}
static int acc(CL*c,int k){int s=c->where[k];if(s>=0){c->ref[s]=1;c->hit++;return 1;}c->miss++;
 for(;;){int h=c->hand;c->hand=(h+1)%c->cap;if(c->keys[h]<0||!c->ref[h]){if(c->keys[h]>=0)c->where[c->keys[h]]=-1;c->keys[h]=k;c->where[k]=h;c->ref[h]=1;return 0;}c->ref[h]=0;}}
/* ---- traversal ---- */
static int isect(V o,V d,T*t,float*tt){V e1=sub(t->b,t->a),e2=sub(t->c,t->a),p=cross(d,e2);float det=dot(e1,p);if(fabsf(det)<1e-9f)return 0;float inv=1/det;V s=sub(o,t->a);float u=dot(s,p)*inv;if(u<0||u>1)return 0;V q=cross(s,e1);float w=dot(d,q)*inv;if(w<0||u+w>1)return 0;float x=dot(e2,q)*inv;if(x>1e-4f&&x<*tt){*tt=x;return 1;}return 0;}
static int slab(V o,V id,V lo,V hi,float tmax,float*tn){float t1=(lo.x-o.x)*id.x,t2=(hi.x-o.x)*id.x;float a=fminf(t1,t2),b=fmaxf(t1,t2);t1=(lo.y-o.y)*id.y;t2=(hi.y-o.y)*id.y;a=fmaxf(a,fminf(t1,t2));b=fminf(b,fmaxf(t1,t2));t1=(lo.z-o.z)*id.z;t2=(hi.z-o.z)*id.z;a=fmaxf(a,fminf(t1,t2));b=fminf(b,fmaxf(t1,t2));*tn=a;return b>=fmaxf(a,0)&&a<tmax;}
#define LANES 32
static CL L0[LANES],S5,ATOM,ATOML0[2];
static long long s5nm,atnm,steps,leaffetch,l0lm,s5lm,atlm;
static int trace1(V o,V d,int lane,float*th,int*hitt){V id=v(1/d.x,1/d.y,1/d.z);int st[256],sp=0;st[sp++]=0;float best=1e30;int bt=-1;
 while(sp){int n=st[--sp];steps++;
  if(!acc(&L0[lane],n)){if(!acc(&S5,n))s5nm++;} if(!acc(&ATOML0[lane&1],n)){if(!acc(&ATOM,n))atnm++;}
  N8*x=&n8[n];int hs[8];float hd[8];int nh=0;
  for(int i=0;i<x->nc;i++){float tn;if(slab(o,id,x->lo[i],x->hi[i],best,&tn)){
    if(x->leaf[i]){int lk=nn8+x->child[i];leaffetch++;if(!acc(&L0[lane],lk)){l0lm++;if(!acc(&S5,lk))s5lm++;} if(!acc(&ATOML0[lane&1],lk)){if(!acc(&ATOM,lk))atlm++;} BN*b=&bn[x->child[i]];for(int k=b->first;k<b->first+b->cnt;k++)if(isect(o,d,&tri[ti[k]],&best))bt=ti[k];}
    else{hs[nh]=x->child[i];hd[nh]=tn;nh++;}}}
  for(int a=0;a<nh;a++)for(int b=a+1;b<nh;b++)if(hd[b]>hd[a]){float t=hd[a];hd[a]=hd[b];hd[b]=t;int q=hs[a];hs[a]=hs[b];hs[b]=q;}
  for(int a=0;a<nh&&sp<256;a++)st[sp++]=hs[a];}
 *th=best;*hitt=bt;return bt>=0;}
static V rdir(){for(;;){V d=v(rnd()*2-1,rnd()*2-1,rnd()*2-1);float l=dot(d,d);if(l>0.01f&&l<1)return nrm(d);}}
typedef struct{V o,d;int key;}R;
static int cmpr(const void*a,const void*b){int x=((R*)a)->key,y=((R*)b)->key;return x<y?-1:x>y;}
int main(int argc,char**argv){int P=argc>1?atoi(argv[1]):6144,B=argc>2?atoi(argv[2]):12,BO=argc>3?atoi(argv[3]):3,sorted=argc>5?atoi(argv[5]):0;rs+=argc>4?atoi(argv[4]):1;
 RX=argc>6?atoi(argv[6]):6;L0KB=argc>10?atoi(argv[10]):32;RZ=argc>7?atoi(argv[7]):5;float speed=argc>8?atof(argv[8]):1.5f;int warm=argc>9?atoi(argv[9]):1;
 scene();ti=malloc(ntri*sizeof(int));cen=malloc(ntri*sizeof(V));for(int i=0;i<ntri;i++){ti[i]=i;cen[i]=mul(add(add(tri[i].a,tri[i].b),tri[i].c),1/3.f);}
 bn=malloc(2*ntri*sizeof(BN));build(0,ntri);n8=malloc(nbn*sizeof(N8));collapse(0);
 for(int l=0;l<LANES;l++)L0[l]=mk(L0KB*1024/80,nn8+nbn);S5=mk(4*1048576/80,nn8+nbn);ATOM=mk(1048576/80,nn8+nbn);for(int l=0;l<2;l++)ATOML0[l]=mk(32768/80,nn8+nbn);
 fprintf(stderr,"tris %d (%.0f per room)  BVH8 nodes %d (%.1f MB at 80 B)\n",ntri,(double)ntri/(RX*RZ),nn8,nn8*80/1048576.0);
 R*rays=malloc(sizeof(R)*P);long long paths=0;
 /* listener walks along x through the middle row; 64 sources within +-1 room */
 for(int blk=0;blk<B;blk++){V L=v(fminf(RW*(RX/2)+0.5f+speed*blk*(128/48000.f),RX*RW-0.3f),1.6f,RD*(RZ/2)+RD/2);
  V src[64];for(int s=0;s<64;s++)src[s]=v(fminf(fmaxf(L.x+(rnd()*2-1)*RW*1.5f,0.3f),RX*RW-0.3f),0.3f+rnd()*2.4f,fminf(fmaxf(L.z+(rnd()*2-1)*RD*1.5f,0.3f),RZ*RD-0.3f));
  for(int i=0;i<P;i++){V o=(i&1)?L:src[(i>>1)&63];V d=rdir();rays[i].o=o;rays[i].d=d;
   int cx=(int)(o.x/RW),cz=(int)(o.z/RD);int oct=(d.x>0)|((d.y>0)<<1)|((d.z>0)<<2);int az=(int)((atan2f(d.z,d.x)+3.1416f)/6.2832f*16)&15;rays[i].key=((cx*RZ+cz)<<8)|(oct<<4)|az;}
  if(blk==warm){for(int l=0;l<LANES;l++)L0[l].hit=L0[l].miss=0;S5.hit=S5.miss=0;ATOM.hit=ATOM.miss=0;ATOML0[0].hit=ATOML0[0].miss=ATOML0[1].hit=ATOML0[1].miss=0;steps=0;paths=0;leaffetch=l0lm=s5lm=atlm=s5nm=atnm=0;}
  if(sorted)qsort(rays,P,sizeof(R),cmpr);
  for(int i=0;i<P;i++){int lane=sorted? (int)((long long)i*LANES/P) : i%LANES;V o=rays[i].o,d=rays[i].d;
   for(int b=0;b<BO;b++){float th;int ht;if(!trace1(o,d,lane,&th,&ht))break;T*t=&tri[ht];V n=nrm(cross(sub(t->b,t->a),sub(t->c,t->a)));if(dot(n,d)>0)n=mul(n,-1);
    o=add(add(o,mul(d,th)),mul(n,1e-3f)); V r=sub(d,mul(n,2*dot(d,n))); V q=rdir(); if(dot(q,n)<0)q=mul(q,-1); float sc=0.3f; d=nrm(add(mul(r,1-sc),mul(q,sc)));}
   paths++;}}
 long long l0h=0,l0m=0;for(int l=0;l<LANES;l++){l0h+=L0[l].hit;l0m+=L0[l].miss;}
 double tot=l0h+l0m;
 printf("[nodes+leaf blocks] fetches/path %.1f (leaf %.1f) | S5-miss nodes %.2f%% leaves %.2f%% | Atom-miss nodes %.2f%% leaves %.2f%%\n",(steps+leaffetch)/(double)paths,leaffetch/(double)paths,100.0*s5nm/steps,100.0*s5lm/(leaffetch?leaffetch:1),100.0*atnm/steps,100.0*atlm/(leaffetch?leaffetch:1));
 printf("rooms %d speed %.1f warm %d | paths/block %d blocks %d bounces %d sorted %d | steps/path %.1f | R4: L0 %.1f%%  S5 %.1f%%  bLLC %.2f%% | Atom(1MB store, 2 lanes L0): L0 %.1f%% store %.1f%% DRAM %.2f%%\n",
  RX*RZ,speed,warm,P,B,BO,sorted,steps/(double)paths,100*l0h/tot,100*S5.hit/tot,100*S5.miss/tot,
  100*(ATOML0[0].hit+ATOML0[1].hit)/tot,100*ATOM.hit/tot,100*ATOM.miss/tot);
 return 0;}
