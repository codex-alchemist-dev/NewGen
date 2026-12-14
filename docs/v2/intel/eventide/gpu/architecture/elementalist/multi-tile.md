# Elementalist V2: multi-tile (Dec 15)

V1: up to 4 tiles over FOveros 2.0, <2 ns, 3.2 TB/s bisection, single device. Gap: the kept unified ZAM pool (~20 TB/s docked, ~42 TB/s peak) is reached by every tile through the fabric, so 3.2 TB/s starves it ~13x. Real precedents: NVIDIA B200 10 TB/s across one electrical die seam; Lightmatter Passage M1000 114 Tbps (~14 TB/s) optical. <2 ns holds for short electrical (UCIe-class) hops; optical hops add a few ns of E/O conversion.

## Kept (Francis, Dec 15)
- **Fabric: all-photonic data, ~1 Pbps aggregate (Kept Dec 15, replaces the earlier hybrid pick).** Every data path optical; copper only for low-latency control paths and power (as V1 Eventide already states). Aggregate raised from V1's 448 Tbps (56 TB/s) to ~1 Pbps (125 TB/s): GPU gets ~10.5 TB/s per tile from ZAM (42 total) + ~16 TB/s GPU bisection (~58 TB/s), the rest serves CPU, Kache Kore, NPUs. ~9x Lightmatter Passage M1000 (2025); speculative.
- V1 conflict to fix: Elementalist page says 3.2 TB/s bisection, Eventide page says 448 Tbps aggregate. Also V1's "photons faster than electrons" line is shaky: copper signals also propagate near c; latency comes from E/O conversion and SerDes. Credit the ~70% latency cut to fabric design, not photon speed.
- **Read-only replication** of textures, BVH top levels and model weights in each tile's 512 MB L3; writable data single-owner with NUMA-aware placement. Grounded (MI300, Ponte Vecchio).
- **Per-frame split with load balancing:** tiles own screen regions, reassigned each frame from last frame's cost; geometry broadcast once via fabric multicast. No AFR. Grounded (SFR, multicast).
- **In-fabric multicast and reductions** (broadcast geometry/BVH/weights; all-reduce for tensor parallel and denoiser stats). Grounded (NVLink SHARP).
- (Not new: V1 Thread Director tile already orchestrates tile sleep/wake in microseconds, waking GPU tiles on demand. My card duplicated it; no V2 change.)
- **Max tiles stays 4** (ZAM is already the limit).

Open: floorplan thread estimates ZAM at 20 TB/s = 323 W (~2.0 pJ/bit) vs this thread's ~1.2 pJ/bit (~150-190 W); sent to coordinator to reconcile.
- **Fabric DVFS ladder (Kept Dec 15, Francis picked the high option):** photonic links scale like a clock via lit wavelengths, symbol rate and burst (PWM-style) mode. Battery ~100 Tbps (~8 W); docked ~1 Pbps (~80 W); Unleashed ~8 Pbps (~640 W at V1's 0.08 pJ/bit, about a third of the 2,000 W dock budget). Very speculative. With only the LP Island + 2DKR awake, nearly all links go dark (lasers off, rings parked), a few low-rate lanes stay lit (well under 1 W); wake requests ride V1's copper control paths.
  - Physics note (coordinator, Dec 15): 8 Pbps (1 PB/s) far exceeds what any on-package client can source or sink (ZAM peaks ~42 TB/s, GPU wants ~58 TB/s, Kache Kore SRAM is the only other big source). So the Unleashed tier is **demand-scaled headroom**: lanes light only as traffic needs them, and the ~640 W figure is the ceiling at full lighting, not a standing cost.
