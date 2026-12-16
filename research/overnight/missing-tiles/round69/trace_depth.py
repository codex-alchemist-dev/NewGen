# Round 69: DBG1 trace depth. Anchors: Intel PT is already packetised/compressed, "<1 byte per instruction",
# "at least 100 MB/s of encoded data" (easyperf). No published gzip ratio on PT found -> extra compression 1.5-3x (A).
MB=2**20; GB=2**30
frame=1/120
cases=[("full-system 8 GB/s",8.0),("8 cores x 100 MB/s",0.8),("1 core",0.1)]
stores=[("X9 Kache ring 64 MB",64*MB,0.0),("X9 ZAM spill 16 GB (0.8 % of 2 TB)",16*GB,1.2),
        ("Atom LPDDR6X carve-out 256 MB",256*MB,5.0),("Atom SRAM 4 MB (A)",4*MB,0.0)]
for sname,cap,pj in stores:
    for cname,bw in cases:
        if sname.startswith("Atom") and bw>1.0: continue   # (A) Atom trace budget <=1 GB/s
        for cr in (1.0,2.0):
            depth=cap*cr/(bw*GB); pre=0.75*depth
            print(f"{sname:36s} {cname:20s} comp x{cr:.0f}: depth {depth*1e3:9.1f} ms, pre-trigger {pre/frame:8.1f} frames @120 Hz"
                  + (f", write power {bw*GB*8*pj*1e-12*1e3:.0f} mW" if pj and cr==1.0 else ""))
print(f"X9 ZAM share at 8 GB/s: {8/42e3*100:.3f} % of 42 TB/s")
print("Atom: 1 GB/s on LPDDR6X (assumed ~100-150 GB/s peak) = 0.7-1 %; 8 GB/s would be 5-8 % -> cap at 1 GB/s")
