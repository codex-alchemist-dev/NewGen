// Proxy kernels shaped like GPU shading work, for lane-idle tracing in GPGPU-Sim.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cuda_runtime.h>

__device__ __forceinline__ unsigned hash(unsigned x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}

// 1. Pixel-shader proxy: each block = one draw covering N pixels (packed), tail lanes empty.
//    Material branch on a per-pixel hash (moderate divergence), texture-like gathers.
__global__ void pixel_proxy(const float* tex, int texN, const int* drawPix, float* out){
  int n = drawPix[blockIdx.x];
  int t = threadIdx.x;
  if (t >= n) return;                       // tail lanes of the draw's last wave
  unsigned h = hash(blockIdx.x*1024u + t);
  float c = 0.f;
  for (int k = 0; k < 8; ++k) c += tex[(h + k*131u) % texN] * 0.125f;
  if ((h & 7u) == 0) {                      // ~1/8 pixels take an expensive material path
    for (int k = 0; k < 24; ++k) c = c*0.97f + __sinf(c + k);
  } else {
    c = c*1.1f + 0.2f;
  }
  out[blockIdx.x*256 + t] = c;
}

// 2. BVH-traversal proxy: per-thread variable trip count (incoherent rays).
__global__ void bvh_proxy(const float* nodes, int nN, float* out, int rays){
  int i = blockIdx.x*blockDim.x + threadIdx.x;
  if (i >= rays) return;
  unsigned h = hash(i);
  int steps = 8 + (h % 40);                 // 8..47 node visits
  float acc = 0.f; unsigned p = h;
  for (int s = 0; s < steps; ++s) { p = hash(p); acc += nodes[p % nN]; if (acc > 1e9f) break; }
  out[i] = acc;
}

// 3. Post-process proxy: full-screen, fully packed, uniform.
__global__ void post_proxy(const float* in, float* out, int w, int h){
  int x = blockIdx.x*blockDim.x + threadIdx.x, y = blockIdx.y;
  if (x >= w) return;
  float s = 0.f;
  for (int d = -3; d <= 3; ++d){ int xx = min(max(x+d,0),w-1); s += in[y*w+xx]; }
  out[y*w+x] = s/7.f;
}

// 4. Reduction proxy: shrinking active set (tail waves inside a block).
__global__ void reduce_proxy(const float* in, float* out, int n){
  __shared__ float sm[256];
  int t = threadIdx.x, i = blockIdx.x*256 + t;
  sm[t] = (i < n) ? in[i] : 0.f; __syncthreads();
  for (int s = 128; s > 0; s >>= 1){ if (t < s) sm[t] += sm[t+s]; __syncthreads(); }
  if (t == 0) out[blockIdx.x] = sm[0];
}

int main(int argc, char** argv){
  const char* which = argc > 1 ? argv[1] : "pixel";
  int texN = 1<<16;
  float *tex, *out; cudaMalloc(&tex, texN*sizeof(float)); cudaMalloc(&out, (1<<20)*sizeof(float));
  cudaMemset(tex, 0, texN*sizeof(float));
  if (!strcmp(which,"pixel")){
    int draws = 512; int* hp = (int*)malloc(draws*sizeof(int));
    srand(1); for (int d=0; d<draws; ++d){ int r = rand()%100; hp[d] = r<60 ? 16+rand()%112 : (r<90 ? 128+rand()%128 : 256); }
    int* dp; cudaMalloc(&dp, draws*sizeof(int)); cudaMemcpy(dp,hp,draws*sizeof(int),cudaMemcpyHostToDevice);
    pixel_proxy<<<draws,256>>>(tex,texN,dp,out);
  } else if (!strcmp(which,"bvh")){
    int rays = 1<<16; bvh_proxy<<<(rays+255)/256,256>>>(tex,texN,out,rays);
  } else if (!strcmp(which,"post")){
    int w=1024,h=64; post_proxy<<<dim3((w+255)/256,h),256>>>(tex,out,w,h);
  } else {
    int n = 1<<17; reduce_proxy<<<(n+255)/256,256>>>(tex,out,n);
  }
  cudaDeviceSynchronize(); printf("done %s\n", which); return 0;
}
