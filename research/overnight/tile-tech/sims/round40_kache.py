# Round 40: Kache Kore residency capacity + bandwidth across SKUs (proposed, research only). Sizes marked (A) are assumptions.
GB=1e9
def asks(px, refs_px, bvh, docked16k=False, gaming=True):
    d={}
    d["V1 BVH residency (A: static world BVH)"]=bvh if gaming else 0
    d["V1 acoustic BLAS (14-60 MB)"]=0.06*GB if gaming else 0.014*GB
    d["R34-1 2D layers (16 x 25% cover, 4 B, 2.5x comp)"]=16*px*4*0.25/2.5
    d["R36-2 docked 16K scan-out (double-buffered, 6:1)"]=0.8*GB if docked16k else 0
    d["R37-1 encoder refs (4 refs, 1.875 B/px, 2x comp)"]=4*refs_px*1.875/2
    d["R38-2 XeSS overflow"]=0.016*GB if gaming else 0
    return d
cases=[("X9 4 GB, docked game+stream+16K", 4, 33.2e6, 33.2e6, 1.0*GB, True, True),
       ("X9 4 GB, laptop game+stream (8K panel)", 4, 33.2e6, 8.3e6, 1.0*GB, False, True),
       ("C5/I3 1 GB, laptop game+stream 4K", 1, 8.3e6, 8.3e6, 0.3*GB, False, True),
       ("C3 0.5 GB, 1440p office + video call", 0.5, 3.7e6, 0.9e6, 0, False, False),
       ("C3 0.5 GB, 1440p light game", 0.5, 3.7e6, 0.9e6, 0.15*GB, False, True)]
for n,cap,px,rpx,bvh,dk,gm in cases:
    a=asks(px,rpx,bvh,dk,gm); tot=sum(a.values())
    print(f"{n:42s} pinned {tot/GB:5.2f} GB = {100*tot/(cap*GB):4.0f}% of V1 {cap} GB; with V2 IGZO tiers (~3-4x) {100*tot/(cap*3.5*GB):4.0f}%")
bw={"2D layers":29,"16K scan-out (6:1)":375,"encoder refs 8K240":119,"XeSS overflow":4,"Wave Lane state":25}
print(f"\nPeak residency bandwidth (docked X9): {sum(bw.values())} GB/s = {sum(bw.values())/10e3*100:.1f}% of ~10 TB/s Kache (fp.py scenario value)")
