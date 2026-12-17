#include <cstdio>
#include <cuda_runtime.h>
// Composition-like kernel: blend 2 RGBA8 layers with per-layer constants (opacity, colour matrix).
__constant__ float cm[64];
__global__ void compose(const uchar4* a, const uchar4* b, uchar4* o, int n){
  int i = blockIdx.x*blockDim.x + threadIdx.x; if(i>=n) return;
  uchar4 x=a[i], y=b[i]; float al=y.w/255.f*cm[0];
  float r=x.x*(1-al)+y.x*al, g=x.y*(1-al)+y.y*al, bl=x.z*(1-al)+y.z*al;
  float R=cm[1]*r+cm[2]*g+cm[3]*bl, G=cm[4]*r+cm[5]*g+cm[6]*bl, B=cm[7]*r+cm[8]*g+cm[9]*bl;
  o[i]=make_uchar4(min(R,255.f),min(G,255.f),min(B,255.f),255);
}
int main(){
  const int n=80*256; size_t s=n*sizeof(uchar4);
  uchar4 *a,*b,*o; cudaMalloc(&a,s); cudaMalloc(&b,s); cudaMalloc(&o,s);
  float h[64]; for(int i=0;i<64;i++) h[i]=(i%4==1)?1.f:0.5f; cudaMemcpyToSymbol(cm,h,sizeof(h));
  cudaMemset(a,100,s); cudaMemset(b,200,s);
  for(int k=0;k<3;k++){ compose<<<80,256>>>(a,b,o,n); cudaDeviceSynchronize(); }
  printf("done\n"); return 0;
}
