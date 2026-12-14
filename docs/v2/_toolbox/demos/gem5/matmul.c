/* tiny workload for gem5 SE mode: 64x64 int matmul */
#include <stdio.h>
#define N 64
static int A[N][N], B[N][N], C[N][N];
int main(void){ for(int i=0;i<N;i++) for(int j=0;j<N;j++){A[i][j]=i+j;B[i][j]=i-j;}
  for(int i=0;i<N;i++) for(int k=0;k<N;k++) for(int j=0;j<N;j++) C[i][j]+=A[i][k]*B[k][j];
  long s=0; for(int i=0;i<N;i++) for(int j=0;j<N;j++) s+=C[i][j]; printf("checksum %ld\n", s); return 0; }
