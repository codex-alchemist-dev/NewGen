# Kache Kore bandwidth: real references and V1-implied demand (reference only)

This is overnight research, not V2. V1 gives no Kache Kore bandwidth anywhere (this is [OPEN-QUESTIONS](OPEN-QUESTIONS.md) #17), and [FABRIC-LOAD](FABRIC-LOAD.md) found ~355 Tbps of fabric headroom with no stated owner. This file gives real big-LLC references and an order-of-magnitude demand from V1's own unit counts. **It is not a proposed number**: the figure is Francis's call.

## 1. Real large last-level caches (web-checked)

| Cache | Capacity | Peak bandwidth | Source |
|---|---|---|---|
| AMD 3D V-Cache, gen 1 (Zen 3) | +64 MB per CCD | 2 TB/s | [Tom's Hardware](https://www.tomshardware.com/news/amd-shares-new-second-gen-3d-v-cache-chiplet-details-up-to-25-tbs) |
| AMD 3D V-Cache, gen 2 (Zen 4) | 96 MB L3 per 8-core CCD | **2.5 TB/s** | same |
| AMD MI300 Infinity Cache | 256 MB | **17 TB/s**, sized to match the XCDs' peak demand | [HotHardware](https://hothardware.com/reviews/amd-instinct-mi300-family-architecture-advancing-ai-and-hpc) |
| MI300X HBM3, for ratio | 8 stacks | 5.3 TB/s | [ROCm docs](https://rocm.docs.amd.com/en/docs-7.2.4/conceptual/gpu-arch/mi300.html) |

Two ratios come out of this:
- **About 0.31 TB/s of LLC bandwidth per big core** (2.5 TB/s ÷ 8 Zen 4 cores).
- **LLC = about 3.2× DRAM bandwidth** on a GPU-class part (17 ÷ 5.3).

## 2. What V1's own counts would pull (supply matched to real ratios)
Assumptions are stated, not V1's: real-chip ratios applied to V1's X9 unit counts.

| Client | V1 count | Rule applied | TB/s | Tbps |
|---|---|---|---|---|
| Big cores (UHP + DP) | 32 + 24 = 56 | 0.31 TB/s per core (V-Cache gen 2) | 17.5 | 140 |
| Smaller cores (SPE, UHE, LPE) | 376 − 56 = 320 | ¼ of a big core (assumption) | 25 | 200 |
| 4× E1080 | V1 ZAM 5–6 TB/s | LLC = 3.2× DRAM (MI300 ratio) | 16–19 | 128–154 |
| **Big cores + GPUs** | | | 34–37 | **≈268–294** |
| **Everything** | | | 59–62 | **≈468–494** |

## Findings (reference only)
1. **Big cores plus GPUs at real-chip ratios (~270–295 Tbps) fit inside V1's ~355 Tbps of unassigned fabric headroom.** So V1's 448 Tbps can carry a V-Cache-class and MI300-class Kache for those clients.
2. **Adding all 320 smaller cores at even a quarter of a big core's rate overflows 448 Tbps** (~470–495 Tbps, plus the ~71–93 Tbps of other flows). V1's numbers hold only if the small cores mostly hit in their own L2/L3 (V1 gives them 388 MB of L2 across the X9), or if Kache traffic is gated by profile.
3. **V2's ~1 Pbps fabric (10 fJ/bit) carries all of it with room to spare.** At ~0.5 Pbps of Kache traffic, the energy is about 5 W.
4. For scale: ~35 TB/s (big cores + GPUs) is about **2× MI300's 17 TB/s Infinity Cache**, from a cache **16× larger** (4 GB vs 256 MB). Any figure Francis picks between roughly 17 and 60 TB/s has a clear real-world anchor on each side.

Caveats: these are supply-matched estimates from two real designs, not workload simulations. The ¼ small-core weight is my assumption. V1 states no miss rates.
