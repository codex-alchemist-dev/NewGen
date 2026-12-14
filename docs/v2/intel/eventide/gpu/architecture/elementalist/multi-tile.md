# Elementalist V2: multi-tile (Dec 15)

V1: up to 4 tiles over FOveros 2.0, <2 ns, 3.2 TB/s bisection, single device. Gap: the kept unified ZAM pool (~20 TB/s docked, ~42 TB/s peak) is reached by every tile through the fabric, so 3.2 TB/s starves it ~13x. Real precedents: NVIDIA B200 10 TB/s across one electrical die seam; Lightmatter Passage M1000 114 Tbps (~14 TB/s) optical. <2 ns holds for short electrical (UCIe-class) hops; optical hops add a few ns of E/O conversion.

## Kept (Francis, Dec 15)
- **Fabric: hybrid ~42 + 16 TB/s.** ~10.5 TB/s per GPU tile from the ZAM/memory controller (42 TB/s total) plus ~16 TB/s GPU-to-GPU bisection. Hybrid-bonded electrical for neighbours, Lightmatter photonics for long reach. Speculative scale.
- **Read-only replication** of textures, BVH top levels and model weights in each tile's 512 MB L3; writable data single-owner with NUMA-aware placement. Grounded (MI300, Ponte Vecchio).
- **Per-frame split with load balancing:** tiles own screen regions, reassigned each frame from last frame's cost; geometry broadcast once via fabric multicast. No AFR. Grounded (SFR, multicast).
- **In-fabric multicast and reductions** (broadcast geometry/BVH/weights; all-reduce for tensor parallel and denoiser stats). Grounded (NVLink SHARP).
- (Not new: V1 Thread Director tile already orchestrates tile sleep/wake in microseconds, waking GPU tiles on demand. My card duplicated it; no V2 change.)
- **Max tiles stays 4** (ZAM is already the limit).

Open: floorplan thread estimates ZAM at 20 TB/s = 323 W (~2.0 pJ/bit) vs this thread's ~1.2 pJ/bit (~150-190 W); sent to coordinator to reconcile.
