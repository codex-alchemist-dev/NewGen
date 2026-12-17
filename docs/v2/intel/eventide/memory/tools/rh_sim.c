// Victim-centric (restore-aware) disturb counters on one ZAM bank.
// D[v] in quarter units: +4 from a +-1 neighbour activation, +1 from +-2.
// Activation of row r: D[r]=0 (restored). D[v]>=T*4 -> victim refresh, D[v]=0.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define R 524288
static unsigned short D[R]; static unsigned char swept[R];
static unsigned long long s=88172645463325252ULL;
static inline unsigned long long xr(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static double ur(){return (xr()>>11)*(1.0/9007199254740992.0);}
static long vref; static int T4;
static inline void hit(int v,int w){ if(v<0||v>=R)return; unsigned x=D[v]+w; if(x>=(unsigned)T4){vref++;D[v]=0;} else D[v]=x; }
static inline void act(int r,int count){ D[r]=0; if(!count) return; hit(r-1,4);hit(r+1,4);hit(r-2,1);hit(r+2,1); }
static int *perm; static double *cdf; static int NZ;
static int zipf(){ double u=ur(); int lo=0,hi=NZ-1; while(lo<hi){int m=(lo+hi)/2; if(cdf[m]<u) lo=m+1; else hi=m;} return perm[lo]; }
int main(int argc,char**argv){
  int wl=atoi(argv[1]); long N=atol(argv[2]); int T=atoi(argv[3]); T4=T*4; double a=argc>4?atof(argv[4]):0.99; int skipk=argc>5?atoi(argv[5]):0;
  memset(D,0,sizeof D); vref=0;
  if(wl==2){ NZ=R; perm=malloc(sizeof(int)*R); cdf=malloc(sizeof(double)*R);
    for(int i=0;i<R;i++)perm[i]=i; for(int i=R-1;i>0;i--){int j=xr()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
    double z=0; for(int i=0;i<R;i++){ double p=(i<skipk)?0:1.0/pow(i+1,a); z+=p; cdf[i]=z;} for(int i=0;i<R;i++)cdf[i]/=z; }
  int base=1000, len=R*35/100, pos=0;
  for(long n=0;n<N;n++){
    int r;
    switch(wl){
      case 1: r=xr()%R; act(r,1); break;                       // random CPU misses (GUPS-like)
      case 2: r=zipf(); act(r,1); break;                       // skewed CPU/graph misses, hot rows next to cold
      case 3: r=base+pos; pos=(pos+1)%len; act(r,1); break;    // LLM weight sweep, counters ON (no Sweep Pass)
      case 4: r=(n&1)?5000:5002; act(r,1); break;              // double-sided hammer
      case 5: { int k=(n%16); r=20000+4*k; act(r,1);} break;   // 16-sided many-row hammer
      case 6: { if(n%8==7){ r=5000; } else { r=base+pos; pos=(pos+1)%len; } act(r,1);} break; // hammer hidden in a stream
    }
  }
  printf("wl=%d T=%d acts=%ld victim_refreshes=%ld bank_time=%.4f%%\n",wl,T,N,vref,100.0*vref/N);
  return 0;
}
