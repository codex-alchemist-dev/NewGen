# Elementalist V2: final sweep (Dec 15)

Francis: "Anything else in Xe5? RTU5? XMX5? Elementalist as a whole? Let's pin it down."

## Status
- **Xe5 / XVE:** complete (xve.md, ipc.md, shader-performance.md, grf.md, clocks.md).
- **RTU5:** complete (rtu5.md + Rubin pass: ray/hit sorting, 8 tri/clk, NRC, DGF decode).
- **XMX5:** complete (xmx5.md, ai-pf-target.md: ~187 PF FP4 dense on four tiles).
- **Memory, fabric, compression, clocks, headlines:** complete.

## Two whole-GPU gaps found (checked against V1 Elementalist + Eventide: not present for the GPU)
1. **GPU confidential computing** (grounded: NVIDIA Hopper/Blackwell/Rubin CC). Inline AES-XTS encryption on every ZAM and FOveros path leaving the tile, per-context keys, measured GPU firmware attested through the Eventide security tile (V1 already has silicon RoT, key vault and attestation there). Protects local AI models and user data in a shared pool. Cost: ~1% tile area, ~1-3% bandwidth overhead. Node lock support (Dec 16, zero cost): fault-injection sensors with back-gate re-centring after a glitch, per-island regulators hiding per-island current, and FOveros receiver power/BER monitors flagging optical taps to the security tile.
2. **Hardware GPU partitioning** (grounded: NVIDIA MIG, Intel SR-IOV). Hard partitions at tile and Xe5-cluster granularity, each with its own L3 slice, ZAM bandwidth share and fault isolation, so a workstation can run several VMs, users or AI-serving jobs with QoS. Cost: <1% area (mostly control).

## Area delta for the floorplan (E1080 tile baseline 359 mm2, coordinator Dec 15)
| Item | Delta | Tag |
|---|---|---|
| XMX5 doubled FP4/FP6 depth | +3-5% (+11-18 mm2) | speculative |
| RTU5 8 tri/clk (+20-30% per RTU) | +2-3% (+7-11 mm2) | speculative |
| RTU5 ray/hit sorting unit | +0.5-1% (+2-4 mm2) | grounded (Intel TSU) |
| DGF decode (RTU5 + mesh path) | ~+0.5% (+2 mm2) | research |
| Decompression engine 1 TB/s/tile + GACL un-shuffle | +1-2% (+4-7 mm2) | speculative |
| XMX5 clock domain | ~+0.1% (+0.5 mm2) | grounded |
| Confidential computing (if kept) | ~+1% (+3-4 mm2) | grounded |
| Partitioning (if kept) | <+1% (+1-3 mm2) | grounded |
| **Total** | **+8-14% (~+30-50 mm2), ~390-410 mm2 per tile** | |

Reticle note (coordinator, Dec 15): ~410 mm2 sits within ~5% of the ~429 mm2 High-NA single-exposure field. Any further per-tile additions must be paid for by removals elsewhere or a tile split.

## DECIDED (Francis cards, Dec 15)
- GPU confidential computing: KEPT.
- MIG-style hardware partitioning: KEPT.
Both optional area items are now in: E1080 tile ~390-410 mm2. Elementalist V2 design is pinned down.
