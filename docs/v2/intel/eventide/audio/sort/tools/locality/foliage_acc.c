/* SoRT V2 round 6: T8 accuracy check. Forest echogram with leaf cards (reference) vs canopy volumes (T8).
   Scene: 60 x 40 m ground (alpha 0.2), 40 trees (trunk r 0.18 m, 900 leaf cards 0.12 m in a 2.5 x 2.0 x 2.5 m
   ellipsoid canopy), 120 bushes (60 cards in 0.7 x 0.42 x 0.7 m), open sky. Leaves: alpha 0.1, 30% diffuse.
   T8 volume: the canopy is a scattering medium with extinction sigma = n * A / 2 / V (random leaf orientation:
   mean projected area of a flat leaf is half its area). A collision reflects off a random leaf normal sampled with
   pdf ~ |n . d| (projected-area weighting), with the same alpha and diffuse share as a card.
   Build: cc -O2 -o foliage_acc foliage_acc.c -lm
   Usage: foliage_acc N mode(0 cards, 1 volumes) seed [forest seed offset] [sigma scale] > echogram (1 ms bins); stderr: escapes, collisions */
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
static int NSEG=64; static int CIRC=0; /* 1: coarse curved surfaces circumscribe the fine ones (no leaks on LOD switch) */
static void cyl_band(float cx,float cz,float r,float y0,float y1,int nseg){if(CIRC&&DIV>1)r/=cosf(3.1416f/nseg);for(int i=0;i<nseg;i++){float a0=6.2832f*i/nseg,a1=6.2832f*(i+1)/nseg;V p0=v(cx+r*cosf(a0),y0,cz+r*sinf(a0)),p1=v(cx+r*cosf(a1),y0,cz+r*sinf(a1));quad(p0,sub(p1,p0),v(0,y1-y0,0),1,6*DIV);}}
static void hall(){ /* 10 x 8 m floor, 4 m walls, barrel vault (radius 5 m, along z) on top, 4 round columns, furniture */
 float W=10,D=8,H=4;quad(v(0,0,0),v(W,0,0),v(0,0,D),40,32);
 quad(v(0,0,0),v(W,0,0),v(0,H,0),40,16);quad(v(0,0,D),v(W,0,0),v(0,H,0),40,16);quad(v(0,0,0),v(0,0,D),v(0,H,0),32,16);quad(v(W,0,0),v(0,0,D),v(0,H,0),32,16);
 int ns=NSEG/2; float k=(CIRC&&DIV>1)?1/cosf(3.1416f/(2*ns)):1; for(int i=0;i<ns;i++){float a0=3.1416f*i/ns,a1=3.1416f*(i+1)/ns;V p0=v(5-5*k*cosf(a0),H+5*k*sinf(a0)*0.6f,0),p1=v(5-5*k*cosf(a1),H+5*k*sinf(a1)*0.6f,0);quad(p0,sub(p1,p0),v(0,0,D),1,32/DIV);}
 /* vault end walls (gable fans) */
 for(int e=0;e<2;e++){float z=e?D:0;for(int i=0;i<ns;i++){float a0=3.1416f*i/ns,a1=3.1416f*(i+1)/ns;V c=v(5,H,z),p0=v(5-5*k*cosf(a0),H+5*k*sinf(a0)*0.6f,z),p1=v(5-5*k*cosf(a1),H+5*k*sinf(a1)*0.6f,z);addtri(c,p0,p1);}}
 float cols[4][2]={{2.5f,2},{7.5f,2},{2.5f,6},{7.5f,6}};for(int c=0;c<4;c++)cyl_band(cols[c][0],cols[c][1],0.35f,0,H,NSEG/4);
 unsigned long long keep=rs;rs=777;for(int f=0;f<8;f++){float fx=1+rnd()*7,fz=1+rnd()*5,w=0.5f+rnd(),h=0.4f+rnd()*1.2f,d=0.5f+rnd();box(v(fx,0,fz),v(fx+w,h,fz+d),8);}rs=keep;}
static void scene(unsigned long long seed){unsigned long long keep=rs;rs=seed;
 for(int i=0;i<RXN;i++)for(int k=0;k<RZN;k++){float x0=i*RW,z0=k*RD;
  quad(v(x0,0,z0),v(RW,0,0),v(0,0,RD),24,20);quad(v(x0,RH,z0),v(RW,0,0),v(0,0,RD),24,20);
  float dx=x0+RW/2-0.5f;quad(v(x0,0,z0),v(dx-x0,0,0),v(0,RH,0),20,12);quad(v(dx+1,0,z0),v(x0+RW-dx-1,0,0),v(0,RH,0),20,12);quad(v(dx,2.1f,z0),v(1,0,0),v(0,RH-2.1f,0),4,4);
  float dz=z0+RD/2-0.5f;quad(v(x0,0,z0),v(0,0,dz-z0),v(0,RH,0),18,12);quad(v(x0,0,dz+1),v(0,0,z0+RD-dz-1),v(0,RH,0),18,12);quad(v(x0,2.1f,dz),v(0,0,1),v(0,RH-2.1f,0),4,4);
  for(int f=0;f<10;f++){float fx=x0+0.5f+rnd()*(RW-2),fz=z0+0.5f+rnd()*(RD-2),w=0.4f+rnd()*1.0f,h=0.4f+rnd()*1.4f,d=0.4f+rnd()*1.0f;box(v(fx,0,fz),v(fx+w,h,fz+d),8);}}
 quad(v(RXN*RW,0,0),v(0,0,RZN*RD),v(0,RH,0),RZN*18,12);quad(v(0,0,RZN*RD),v(RXN*RW,0,0),v(0,RH,0),RXN*20,12);rs=keep;}
static void bound(int f,int c,V*lo,V*hi){S*s=cur;*lo=v(1e30,1e30,1e30);*hi=v(-1e30,-1e30,-1e30);for(int i=f;i<f+c;i++){T*t=&s->tri[s->ti[i]];V p[3]={t->a,t->b,t->c};for(int j=0;j<3;j++){lo->x=fminf(lo->x,p[j].x);lo->y=fminf(lo->y,p[j].y);lo->z=fminf(lo->z,p[j].z);hi->x=fmaxf(hi->x,p[j].x);hi->y=fmaxf(hi->y,p[j].y);hi->z=fmaxf(hi->z,p[j].z);}}}
static int gax;static int cmpc(const void*a,const void*b){float x=((float*)&cur->cen[*(int*)a])[gax],y=((float*)&cur->cen[*(int*)b])[gax];return x<y?-1:x>y;}
static int build(int f,int c){S*s=cur;int id=s->nbn++;BN*n=&s->bn[id];bound(f,c,&n->lo,&n->hi);n->first=f;n->cnt=c;n->l=n->r=-1;if(c<=LEAFMAX)return id;V d=sub(n->hi,n->lo);gax=d.x>d.y?(d.x>d.z?0:2):(d.y>d.z?1:2);qsort(s->ti+f,c,sizeof(int),cmpc);int h=c/2;int l=build(f,h);int r=build(f+h,c-h);s->bn[id].l=l;s->bn[id].r=r;s->bn[id].cnt=0;return id;}
static float area(BN*b){V d=sub(b->hi,b->lo);return d.x*d.y+d.y*d.z+d.z*d.x;}
static int collapse(int b){S*s=cur;int id=s->nn8++;int set[8],ns=0;set[ns++]=b;
 while(ns<8){int best=-1;float ba=-1;for(int i=0;i<ns;i++)if(s->bn[set[i]].cnt==0){float a=area(&s->bn[set[i]]);if(a>ba){ba=a;best=i;}}if(best<0)break;int x=set[best];set[best]=s->bn[x].l;set[ns++]=s->bn[x].r;}
 s->n8[id].nc=ns;int kids[8];for(int i=0;i<ns;i++){s->n8[id].lo[i]=s->bn[set[i]].lo;s->n8[id].hi[i]=s->bn[set[i]].hi;s->n8[id].leaf[i]=s->bn[set[i]].cnt>0;kids[i]=set[i];}
 for(int i=0;i<ns;i++){if(!s->n8[id].leaf[i]){int c=collapse(kids[i]);s->n8[id].child[i]=c;}else s->n8[id].child[i]=kids[i];}return id;}
static int GMODE=0;static float SIGK=1;static unsigned long long FSEED=4242;static void forestA(int cards);static void make(int lod,int div){cur=&SC[lod];DIV=div;NSEG=64/div/div;forestA(!GMODE);S*s=cur;s->ti=malloc(s->ntri*sizeof(int));s->cen=malloc(s->ntri*sizeof(V));for(int i=0;i<s->ntri;i++){s->ti[i]=i;s->cen[i]=mul(add(add(s->tri[i].a,s->tri[i].b),s->tri[i].c),1/3.f);}
 s->bn=malloc(2*s->ntri*sizeof(BN));build(0,s->ntri);s->n8=malloc(s->nbn*sizeof(N8));collapse(0);}
static int isect(V o,V d,T*t,float*tt){V e1=sub(t->b,t->a),e2=sub(t->c,t->a),p=cross(d,e2);float det=dot(e1,p);if(fabsf(det)<1e-9f)return 0;float inv=1/det;V s=sub(o,t->a);float u=dot(s,p)*inv;if(u<0||u>1)return 0;V q=cross(s,e1);float w=dot(d,q)*inv;if(w<0||u+w>1)return 0;float x=dot(e2,q)*inv;if(x>1e-4f&&x<*tt){*tt=x;return 1;}return 0;}
static int slab(V o,V id,V lo,V hi,float tmax,float*tn){float t1=(lo.x-o.x)*id.x,t2=(hi.x-o.x)*id.x;float a=fminf(t1,t2),b=fmaxf(t1,t2);t1=(lo.y-o.y)*id.y;t2=(hi.y-o.y)*id.y;a=fmaxf(a,fminf(t1,t2));b=fminf(b,fmaxf(t1,t2));t1=(lo.z-o.z)*id.z;t2=(hi.z-o.z)*id.z;a=fmaxf(a,fminf(t1,t2));b=fminf(b,fmaxf(t1,t2));*tn=a;return b>=fmaxf(a,0)&&a<tmax;}

static int trace1(S*s,V o,V d,float*th,int*hitt){V id=v(1/d.x,1/d.y,1/d.z);int st[256],sp=0;st[sp++]=0;float best=1e30;int bt=-1;
 while(sp){int n=st[--sp];N8*x=&s->n8[n];int hs[8];float hd[8];int nh=0;
  for(int i=0;i<x->nc;i++){float tn;if(slab(o,id,x->lo[i],x->hi[i],best,&tn)){
   if(x->leaf[i]){BN*b=&s->bn[x->child[i]];for(int k=b->first;k<b->first+b->cnt;k++)if(isect(o,d,&s->tri[s->ti[k]],&best))bt=s->ti[k];}
   else{hs[nh]=x->child[i];hd[nh]=tn;nh++;}}}
  for(int a=0;a<nh&&sp<256;a++)st[sp++]=hs[a];}
 *th=best;*hitt=bt;return bt>=0;}
static V rdir(){for(;;){V d=v(rnd()*2-1,rnd()*2-1,rnd()*2-1);float l=dot(d,d);if(l>0.01f&&l<1)return nrm(d);}}

#define NT 40
#define NBU 120
typedef struct{V c,r;float sig;}EL; static EL el[NT+NBU]; static int nel=0;
static void forestA(int cards){unsigned long long keep=rs;rs=FSEED;nel=0;
 quad(v(0,0,0),v(60,0,0),v(0,0,40),60,40);
 for(int t=0;t<NT;t++){float x,z;do{x=3+rnd()*54;z=3+rnd()*34;}while((fabsf(x-12)<2&&fabsf(z-20)<2)||(fabsf(x-42)<2&&fabsf(z-20)<2));float h=6+rnd()*8;
  for(int i=0;i<24;i++){float a0=6.2832f*i/24,a1=6.2832f*(i+1)/24;V p0=v(x+0.18f*cosf(a0),0,z+0.18f*sinf(a0)),p1=v(x+0.18f*cosf(a1),0,z+0.18f*sinf(a1));quad(p0,sub(p1,p0),v(0,h,0),1,8);}
  V c=v(x,h*0.75f,z);el[nel].c=c;el[nel].r=v(2.5f,2.0f,2.5f);el[nel].sig=900*0.0144f/2/(4.18879f*2.5f*2.0f*2.5f);nel++;
  for(int f=0;f<900;f++){V q=rdir();float r=2.5f*cbrtf((float)rnd());V a=rdir(),b=nrm(cross(a,rdir()));if(cards){V u=mul(nrm(cross(a,b)),0.12f),w=mul(b,0.12f);V p=v(x+q.x*r,h*0.75f+q.y*r*0.8f,z+q.z*r);quad(sub(p,mul(add(u,w),0.5f)),u,w,1,1);}}}
 for(int b=0;b<NBU;b++){float x=rnd()*60,z=rnd()*40;if((fabsf(x-12)<1.5f&&fabsf(z-20)<1.5f)||(fabsf(x-42)<1.5f&&fabsf(z-20)<1.5f))x+=3;
  el[nel].c=v(x,0.6f,z);el[nel].r=v(0.7f,0.42f,0.7f);el[nel].sig=60*0.0144f/2/(4.18879f*0.7f*0.42f*0.7f);nel++;
  for(int f=0;f<60;f++){V q=rdir();float r=0.7f*cbrtf((float)rnd());V a=rdir(),bb=nrm(cross(a,rdir()));if(cards){V u=mul(nrm(cross(a,bb)),0.12f),w=mul(bb,0.12f);V p=v(x+q.x*r,0.6f+q.y*r*0.6f,z+q.z*r);quad(sub(p,mul(add(u,w),0.5f)),u,w,1,1);}}}
 rs=keep;}
/* ray-ellipsoid interval */
static int elint(EL*e,V o,V d,float*t0,float*t1){V oc=v((o.x-e->c.x)/e->r.x,(o.y-e->c.y)/e->r.y,(o.z-e->c.z)/e->r.z),dd=v(d.x/e->r.x,d.y/e->r.y,d.z/e->r.z);
 float A=dot(dd,dd),B=2*dot(oc,dd),C=dot(oc,oc)-1,D=B*B-4*A*C;if(D<0)return 0;float s=sqrtf(D);*t0=(-B-s)/(2*A);*t1=(-B+s)/(2*A);if(*t1<=1e-4f)return 0;if(*t0<0)*t0=0;return 1;}
#define NB 1500
int main(int argc,char**argv){int N=atoi(argv[1]),MODE=atoi(argv[2]);GMODE=MODE;if(argc>4)FSEED=4242+atoi(argv[4]);if(argc>5)SIGK=atof(argv[5]);rs+=atoi(argv[3]);int BO=60;float aleaf=0.1f,aground=0.2f,atrunk=0.1f,scat=0.3f,rr=0.5f;long long esc=0,coll=0;
 make(0,1);S*s=&SC[0];fprintf(stderr,"%s: %d tris, %d volumes\n",MODE?"volumes":"cards",s->ntri,nel);
 V S0=v(12,1.5f,20),R0=v(42,1.5f,20);static double eg[NB];
 for(int i=0;i<N;i++){V o=S0,d=rdir();double E=1,dist=0;
  for(int b=0;b<BO&&E>1e-6;b++){float th;int ht;int hit=trace1(s,o,d,&th,&ht);if(!hit)th=1e4f;
   float tc_=1e30f;if(MODE){for(int k=0;k<nel;k++){float t0,t1;if(!elint(&el[k],o,d,&t0,&t1))continue;if(t0>=th||t0>=tc_)continue;float sd=-logf(1-(float)rnd())/(el[k].sig*SIGK);float tcol=t0+sd;if(tcol<fminf(t1,th)&&tcol<tc_)tc_=tcol;}}
   int vol=tc_<th;float seg=vol?tc_:th;if(!vol&&!hit){esc++;
    V oc=sub(R0,o);float tc=dot(oc,d);if(tc>0){float d2=dot(oc,oc)-tc*tc;if(d2<rr*rr){double t=(dist+tc)/343.0;int bin=(int)(t*1000);if(bin<NB)eg[bin]+=E*2*sqrtf(rr*rr-d2);}}break;}
   V oc=sub(R0,o);float tc=dot(oc,d);if(tc>0&&tc<seg){float d2=dot(oc,oc)-tc*tc;if(d2<rr*rr){double t=(dist+tc)/343.0;int bin=(int)(t*1000);if(bin<NB)eg[bin]+=E*2*sqrtf(rr*rr-d2);}}
   dist+=seg;V p=add(o,mul(d,seg));V n;float al;
   if(vol){coll++;for(;;){n=rdir();if(rnd()<fabsf(dot(n,d)))break;}al=aleaf;}
   else{T*t=&s->tri[ht];if(!MODE&&p.y>1e-3f){for(int k=0;k<nel;k++){V q=v((p.x-el[k].c.x)/el[k].r.x,(p.y-el[k].c.y)/el[k].r.y,(p.z-el[k].c.z)/el[k].r.z);if(dot(q,q)<=1.05f){coll++;break;}}}n=nrm(cross(sub(t->b,t->a),sub(t->c,t->a)));al=(p.y<1e-3f)?aground:aleaf;}
   if(dot(n,d)>0)n=mul(n,-1);o=add(p,mul(n,1e-3f));E*=(1-al);
   V r=sub(d,mul(n,2*dot(d,n)));if(rnd()<scat){V q=rdir();if(dot(q,n)<0)q=mul(q,-1);d=q;}else d=r;}}
 fprintf(stderr,"paths ending in the sky: %lld of %d, leaf collisions (cards: hits inside a canopy) %lld\n",esc,N,coll);for(int b=0;b<NB;b++)printf("%g\n",eg[b]/N);return 0;}
