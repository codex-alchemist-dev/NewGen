"""Round 10 storage estimates. A = my assumption, G = public/V1 figure. Proposed only."""
print("== ST1 inline decompression in the storage DMA path ==")
for name,bw in (("Atom UFS 5.0 (V1 ~7 GB/s)",7),("NVMe 3.0 x4 (V1 IO page ~24 GB/s)",24),("2x NVMe 3.0 (V1: 2 ports)",48)):
    out=bw*2.0  # A: 2:1 average asset ratio (GDeflate/Zstd class)
    ff=out*1e9*8e-12; gpu=out*1e9*80e-12  # A: 8 pJ/B fixed-function vs 80 pJ/B GPU compute shader
    print(f"{name}: {bw} GB/s in -> {out:.0f} GB/s out; fixed-function {ff:.2f} W vs GPU shader {gpu:.1f} W")
print("Area (A): ~0.4 mm2 per 10 GB/s output decoder core on 06E -> X9 2 ports (96 GB/s) ~10 cores ~4 mm2; Atom 1-2 cores ~0.6 mm2")
print()
print("== ST2 near-storage filter ==")
bw=24; sel=0.10
print(f"scan {bw} GB/s with {sel:.0%} selectivity: DDR6 staging writes {bw*sel:.1f} GB/s instead of {bw} GB/s ({(1-sel):.0%} less)")
print()
print("== ST3 battery-backed persistence domain ==")
cases=[("Atom: flush 48 GB LPDDR6X dirty worst case to UFS 5.0",48,7,3),
       ("X9: flush 4 GB Kache dirty to NVMe",4,24,40),
       ("X9: flush 64 GB bounded dirty ZAM budget to 2x NVMe",64,48,60),
       ("X9: flush full 2 TB ZAM+DDR6 to 2x NVMe",2048,48,60)]
for n,gb,bw,w in cases:
    t=gb/bw; e=t*w
    print(f"{n}: {t:.1f} s, {e:.0f} J = {e/3600:.3f} Wh")
print("Reserve (A): hold back 1 Wh of battery below the user-visible 0% -> covers every case above, incl. full 2 TB (0.71 Wh), but that needs >=2 TB free SSD and ~43 s")
print()
print("== ST4 inline storage crypto (AES-XTS-256) + crypto-erase ==")
for bw in (7,48):
    p=bw*8e9*1e-12  # A: 1 pJ/bit AES-XTS
    print(f"{bw} GB/s: {p:.2f} W at 1 pJ/b; engines at 32 GB/s each: {max(1,-(-bw//32))}")
print("Crypto-erase: PSM destroys the media key -> whole drive unreadable in <1 ms (NIST SP 800-88 'Purge' via crypto erase, G)")
