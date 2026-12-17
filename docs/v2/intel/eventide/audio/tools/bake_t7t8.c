/* bake_t7t8.c - Sonoral round 15: bake-time cost of SoRT T7 (binned-SAH acoustic BLAS)
 * and T8 (foliage baked as scattering volumes). Reuses SoRT's own builder and scenes
 * (../sort/tools/locality/trace3.c, main() renamed) so the trees timed are the trees SoRT traced.
 * Build: cc -O2 -o bake_t7t8 bake_t7t8.c -lm     Run: ./bake_t7t8
 * Times one core, wall clock; scene generation is excluded where possible (timed separately). */
#define main trace3_main
#include "../sort/tools/locality/trace3.c"
#undef main
#include <time.h>
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static void reset(S*s){free(s->tri);free(s->ti);free(s->cen);free(s->bn);free(s->n8);memset(s,0,sizeof(*s));}
int main(void){
  const char*names[]={"rooms","museum","urban","office","forest"};
  LEAFMAX=4;
  printf("scene   folv sah | tris      gen_s  build_s  collapse_s | BVH8 nodes  MB    Mtris/s(build)\n");
  for(int sc=0;sc<5;sc++)for(int folv=0;folv<=(sc==4);folv++)for(int sah=0;sah<=1;sah++){
    SCN=sc;FOLV=folv;SAH=sah;zgrid();
    S*s=&SC[0];reset(s);cur=s;DIV=1;
    double t0=now();scene(12345);double t1=now();
    s->ti=malloc(s->ntri*sizeof(int));s->cen=malloc(s->ntri*sizeof(V));
    for(int i=0;i<s->ntri;i++){s->ti[i]=i;s->cen[i]=mul(add(add(s->tri[i].a,s->tri[i].b),s->tri[i].c),1/3.f);}
    s->bn=malloc(2*s->ntri*sizeof(BN));
    double t2=now();build(0,s->ntri);double t3=now();
    s->n8=malloc(s->nbn*sizeof(N8));collapse(0);double t4=now();
    printf("%-7s %d    %d   | %9d %6.2f  %7.3f  %9.3f  | %9d %6.1f  %6.2f\n",names[sc],folv,sah,s->ntri,t1-t0,t3-t2,t4-t3,s->nn8,s->nn8*80/1048576.,s->ntri/(t3-t2)/1e6);
    fflush(stdout);
  }
  return 0;
}
