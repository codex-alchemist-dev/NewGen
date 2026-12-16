# Round 73: B1 tag cache for the Atom carve-out route (P9-599HF, 28 GB LPDDR6X, 9 cores).
# Anchors (arXiv 2601.11786, "ARM MTE Performance in Practice"): Pixel 8 stores tags in reserved RAM "roughly 3 %"
#  and on a miss makes two independent reads (more bandwidth); AmpereOne keeps tags in ECC bits, 66 B lines, no miss penalty.
#  Pixel 8 SPEC2006 geomean ASYNC 1.08-1.18x, SYNC 1.14-1.56x; AmpereOne SYNC 1.03-1.10x; Apple M5 SYNC 1.02x.
# Model (A): one 64 B tag line covers 32 data lines (2 KB). Traffic mix: streaming share s hits 31/32;
#  random share hits = min(1, coverage / working set). LPDDR6X 5 pJ/bit (A).
E_line=64*8*5e-12
wh=18.5
def hit(kb, ws_mb, s=0.6):
    cov=kb*32/1024  # MB of data covered
    return s*31/32+(1-s)*min(1.0,cov/ws_mb)
day=[("screen-on 4 h at 2 GB/s miss traffic (A)",4*3600,2e9),("rest 20 h at 0.05 GB/s (A)",20*3600,0.05e9)]
for ws in (256,1024):
  for kb in (0,16,64,256):
    h=hit(kb,ws) if kb else 0.0
    extra_reads=1-h
    e=sum(t*bw/64*extra_reads*E_line for _,t,bw in day)/3600
    print(f"WS {ws:4d} MB, tag cache {kb:3d} KB: hit {h:5.1%}, extra DRAM reads {extra_reads:5.1%} of misses, {e:.3f} Wh/day = {e/wh*100:.2f} % of pack")
print(f"tag-cache SRAM: 64 KB ~ {64*1024*8*0.1/1e6:.3f} mm2 at ~0.1 um2/bit incl. periphery (A, 04A-class)")
print("metadata route (AmpereOne-style): 0 extra reads, 0 Wh, 0 capacity -> needs >=8 host bits per 32 B in LPDDR6 metadata")
