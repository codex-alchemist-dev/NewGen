// Hammer Shield model v2: victim refreshes and bin refreshes ARE activations
// (reset own count, disturb neighbours). One bank, 524,288 rows, saturated.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define R 524288
static unsigned short D[R];
static unsigned long long s=88172645463325252ULL;
static inline unsigned long long xr(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static long vref,maxD; static int T4; static int q[1<<16]; static int qh,qt;
static inline void bump(int v,int w){ if(v<0||v>=R)return; unsigned x=D[v]+w; if(x>maxD)maxD=x; if(x>=(unsigned)T4){D[v]=0;q[qt++&0xffff]=v;vref++;} else D[v]=x; }
static void act(int r){ q[qt++&0xffff]=r; while(qh!=qt){int v=q[qh++&0xffff]; D[v]=0; bump(v-1,4);bump(v+1,4);bump(v-2,1);bump(v+2,1);} }
int main(int argc,char**argv){
  int wl=atoi(argv[1]); long N=atol(argv[2]); int T=atoi(argv[3]); T4=T*4;
  int binper=217; // one bin refresh per 217 activations ~ all rows every 5.12 s at 22.2M act/s
  long binrow=0, bins=0; int len=R*35/100,pos=0;
  for(long n=0;n<N;n++){
    int r=0;
    switch(wl){
      case 1: r=xr()%R; break;                                  // random misses
      case 3: r=1000+pos; pos=(pos+1)%len; break;               // LLM sweep
      case 4: r=(n&1)?5000:5002; break;                         // double-sided
      case 5: r=20000+4*(n%16); break;                          // 16-sided
      case 6: r=30000+2*(n%64); break;                          // 64-sided, dense (every other row)
      case 7: r=40000; break;                                   // half-double: single far aggressor, victim 40002 via mitigation of 40001
      case 8: r=(n%10<9)?50000:50001; break;                    // half-double variant: far aggressor + rare near touches
      case 9: r=60000+((xr()%3)==0? 2: 0) ; break;              // feinting mix
    }
    act(r);
    if(n%binper==0){ act((int)(binrow%R)); binrow+=1; bins++; } // bin refresh = activation
  }
  printf("wl=%d T=%d acts=%ld bin_refreshes=%ld victim_refreshes=%ld victim_bank_time=%.4f%% max_count=%.1f (thr %d)\n",wl,T,N,bins,vref,100.0*vref/N,maxD/4.0,T);
}
