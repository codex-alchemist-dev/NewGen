# DBG1 sensitivity: per-core PT rate "hundreds of MB/s per core" (perf-intel-pt man page)
MB=1e6; FPS=120; PRE=0.75
print("Check r69 unit: 64 MB / 0.8 GB/s =", 64e6/0.8e9*1e3, "ms (r69 printed 78.1 = MiB/GiB mix; ~2-7 % diff, no verdict change)")
for rate in (100,200,300,500):
    bw=8*rate*MB
    for ring,lab in ((64,"64 MB Kache ring"),(192,"192 MB")):
        d=ring*MB/bw
        print(f"{rate:>3} MB/s/core x8  {lab:<16} depth {d*1e3:6.1f} ms  pre-trigger {d*PRE*FPS:5.1f} frames")
    for comp in (1,2):
        need=7/FPS/PRE*bw/comp
        print(f"     ring for 7 pre-trigger frames, comp x{comp}: {need/MB:6.0f} MB  ({need/4e9*100:.1f} % of a 4 GB Kache)")
# ZAM spill write power at 1.2 pJ/bit (kept) for 8 cores x 500 MB/s
bw=8*500*MB; print("ZAM spill 4 GB/s write power:", bw*8*1.2e-12*1e3, "mW; 16 GB holds", 16e9/bw, "s")
