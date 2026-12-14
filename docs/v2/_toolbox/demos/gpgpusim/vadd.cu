#include <cstdio>
__global__ void vadd(const float* a, const float* b, float* c, int n){ int i = blockIdx.x*blockDim.x + threadIdx.x; if (i < n) c[i] = a[i] + b[i]; }
int main(){ const int n = 1<<14; size_t s = n*sizeof(float); float *a,*b,*c,*da,*db,*dc;
  a=(float*)malloc(s); b=(float*)malloc(s); c=(float*)malloc(s); for(int i=0;i<n;i++){a[i]=i;b[i]=2*i;}
  cudaMalloc(&da,s); cudaMalloc(&db,s); cudaMalloc(&dc,s); cudaMemcpy(da,a,s,cudaMemcpyHostToDevice); cudaMemcpy(db,b,s,cudaMemcpyHostToDevice);
  vadd<<<(n+255)/256,256>>>(da,db,dc,n); cudaMemcpy(c,dc,s,cudaMemcpyDeviceToHost);
  int bad=0; for(int i=0;i<n;i++) if(c[i]!=3.0f*i) bad++; printf("vadd n=%d mismatches=%d\n", n, bad); return bad!=0; }
