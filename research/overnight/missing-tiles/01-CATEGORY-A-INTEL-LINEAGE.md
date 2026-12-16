# Category A: blocks earlier Intel generations had that Eventide V1 lacks

> **Correction (round 8 pre-pass):** V1 GNA already does "continuous, microwatt-class signal classification — telemetry, audio events, sensor streams" (Thread Director page) and V1 has Connected Standby (Darkmont page). A2 is re-scoped to sensor I/O, batching and fusion *feeding GNA*; it adds no new NPU. H5 DCIM is an implementation option for GNA/LPNPU, an addition, not a fix.

Research notes for the coordinator. Not V2, not a page plan. Labels: **G** = grounded (shipped real precedent), **S** = speculative (NewGen push). Sizes are order-of-magnitude estimates, scaled from public die shots or IP figures, and marked as such. "Touches" = V1 tiles it connects to.


> **CORRECTION (after reading all 107 SKU pages, not just hub + tile pages):** V1's Xeon 500 SKU pages (X7/X9) already list **QAT, DSA, IAA, DLB, RDT, TDX, SGX, UPI (1S-8S), Run Sure, Speed Select and AMX**, and **every** SKU family lists **TME-MK** (full-memory AES-XTS across ZAM and DDR6). So A1, A5, A6 and A10 are NOT missing technologies. What V1 lacks for A1/A5 is a *home*: no tile in the 12-domain mosaic houses QAT/DSA/IAA/DLB, and they exist only on Xeon 500 while ENQCMD ships on every UHP/DP core. A6 and A10 are fully covered and withdrawn. A8 is narrowed: UPI already does socket-to-socket scale-out.

V1 baseline is in 00-V1-BASELINE.md. The rule from coordinator-mistakes.md applies: these are ADDITIONS, none of them implies a V1 decision was wrong.

---

## A1. Home tile for V1's Xeon accelerators (QAT + DSA + IAA + DLB) [reframed] — RANK 6 overall
**What:** a shared, OS-visible accelerator for moving and transforming data: memory copy/fill/compare/CRC/dedupe (DSA), Deflate/Zstd/LZ4 compression + decompression and filter/scan (IAA), bulk crypto AES-GCM/XTS, SHA-2/3, RSA/ECC, and on Eventide also ML-KEM/ML-DSA (QAT class).
**Precedent (G):** Xeon 4th-6th gen ship DSA, IAA, QAT, DLB on die. Diamond Rapids (Hot Chips 2026 keynote) puts two QAT+DSA+IAA complexes in each of its two Fabric Hubs. Linux uses IAA for zswap compression and DSA for page migration today.
**V1 status:** QAT, DSA, IAA and DLB are named on the X7/X9 SKU pages as technologies, with no tile, node or size anywhere. **Proposal is therefore:** give them a tile in the mosaic, size it, and decide whether a cut-down complex reaches Core Ultra / Core 500 / Atom.
**Strongest V1-internal hook:** Solar Eclipse and Sunset Cove already list **ENQCMD** in their ISA. ENQCMD exists to submit work to a shared work queue on a DSA/IAA-class device. On non-Xeon SKUs V1 has the instruction but no device to receive it; on Xeon the device is named but has no home.
**Why Eventide wants it:**
- ZAM page says DirectStorage 2.0 has "zero CPU staging" and data "migrates automatically through the tiers" (Kache, ZAM, DDR6, NVMe). Something has to do those copies and tier migrations; today the page only names the scheduler and prefetch. A DSA-class engine is the hardware that makes "zero CPU" true for non-GPU consumers (CPU, HNPU, BionzXR, Klangkerne).
- Memory compression (zswap / Windows memory compression / Apple-style compressed memory) raises effective ZAM+DDR6 capacity 1.5-3× for cold pages at near-zero core cost.
- NVMe 3.0 at ~24 GB/s plus TB6 storage: transparent compression and encryption at line rate.
**Fit:** one complex per ZAM controller (2-3 on X9) or one per I/O hub. Node 14A-E (throughput-bound, not clock-bound, same reasoning V1 gives for the ZAM controller). Estimate 6-12 mm² per complex at 14A-E. Touches ZAM controller, I/O, Kache Kore, PSM (keys), Thread Director (queue QoS).
**Overlap:** Elementalist V2 already KEPT a GPU-side GDeflate/Zstd/GACL/DGF decompressor (game-compression.md). That one serves the GPU sampler path only. A1 is the platform-wide engine for everything else; the two should share formats (GDeflate, Zstd, LZ4) so a page compressed by A1 can be filled by the GPU engine.
**What must come true:** ~100-200 GB/s per complex for compression (IAA on Sapphire Rapids is ~tens of GB/s per instance; 2-4× uplift on 14A-E plus more lanes is plausible, G-leaning).

## A2. Integrated Sensor Hub (ISH) — RANK 5 overall (RANK 1 for Atom)
**What:** a tiny always-on MCU + DSP that owns the physical sensors: IMU (accel/gyro), magnetometer, lid/hinge angle, ambient light + colour, proximity, barometer, fold state; runs sensor fusion, step/activity, orientation, lift-to-wake.
**Precedent (G):** Intel ISH (Cherry Trail onward, Ice Lake, Tiger Lake, Meteor Lake). Apple Always-On Processor in A/M series. Qualcomm Sensing Hub.
**Why:** V1 covers audio sensing (GNA), WiFi presence (SONAR on LPNPU) and camera (IPU), but no block owns the IMU and ambient sensors. Darkmont's page says LPE handles "ambient sensor processing", which means waking a CPU core for every sensor sample. A 50-200 µW hub lets even the LPE cluster sleep. For **Atom 500 phones and the foldable HF / P7 SKUs** this is not optional: hinge angle, orientation, step counting and raise-to-wake run 24/7.
**Fit:** inside the LP Island on 06E, or a sliver next to GNA on 14A-E. Estimate 0.5-1.5 mm². Touches LPNPU (fusion models), GNA, Thread Director (wake vetoes), Display (auto-brightness, 0 Hz refresh), AFFINITY Supersaver.
**Overlap:** LPNPU/GNA do inference; ISH does the raw sampling, batching and fusion below them. Complementary.

## A3. Silicon Lifecycle Monitor [V1 X-SKUs have Run Sure RAS (MCA recovery, mirroring, sparing) and per-core thermal sensors; in-field scan + aging/margin monitors are still new] (SLM / In-Field Scan / on-die telemetry) — RANK 7 overall
**What:** a distributed web of on-die monitors (critical-path margin, aging, droop, temperature, leakage) in every tile, plus a controller that runs in-field scan tests on idle cores and keeps a lifetime health log.
**Precedent (G):** Intel In-Field Scan on Sapphire/Emerald/Granite Rapids (kernel `ifs` driver), Intel Platform Monitoring Technology, Synopsys SLM, proteanTecs margin agents used by hyperscalers against silent data corruption.
**Why:** Eventide runs 0.35 V minimum on 04A, GaNSi gates, 10 GHz V8 HyperBOOST bursts and a 2,000 W docked mode. That is exactly the regime where aging and silent data corruption show up. Also: V1 Turbo Boost Max 5.0 promises "continuous per-core voltage-frequency profiling" and the Thread Director "receives telemetry from every tile". This block is the sensor layer those promises sit on, so it is an enabler for V1 claims, not a new feature competing with them.
**Fit:** monitors inside each tile (~0.2-0.5% area); controller on 14A-E in PSM or Thread Director tile, ~1 mm². Touches every tile, TBM 5.0, V8 HyperBOOST sequencer, PSM (signed health log, attestation of chip health for Xeon 500 fleets).
**Push (S):** let the TD retire or re-bin a single aging core in the field (Venusmont has 288+, losing one is invisible) and let V8 HyperBOOST pick its 8 healthiest UHP cores per burst.

## A4. Integrated Power Delivery (FIVR / DLVR / on-package vertical power) — RANK 1 overall
**What:** voltage regulation inside or directly under the package: many-phase buck converters with integrated inductors and deep-trench capacitors in the base die/interposer, per-tile and per-cluster rails, fast DVFS (µs or ns).
**Precedent (G):** Haswell/Broadwell FIVR, Ice Lake/Tiger Lake FIVR, Raptor Lake DLVR, Lunar Lake on-package PMICs; outside Intel: Tesla Dojo training tile and Cerebras WSE-3 vertical power delivery (15-23 kW class), Empower and Vicor vertical power modules, TSMC IVR.
**Why:** the docked X9 is a 2,000 W package. At ~0.8 V that is ~2,500 A. No motherboard VRM can feed that through package balls with acceptable loss; every real chip at >1 kW (B200, MI355X, Dojo, WSE-3) uses vertical or on-package regulation. At the other end, AFFINITY Supersaver at 0.5 W needs regulators that stay efficient at milliamps. One package spanning 0.5 W → 2,000 W (4,000:1) needs a regulation stack designed for both ends. V1 has PowerVia 2.0 (backside delivery on the die) and "PMIC pre-programmed from predicted load" (TD page), but no block that actually converts power on the package.
**Fit (S-leaning):** a Power Delivery layer in the package base: GaN or Si power stages under each tile, coupled inductors in the substrate, deep-trench caps in the FOveros base. The 48 V (or 12 V) input comes from the dock; battery modes run from a separate low-current path. Touches Thread Director (it already pre-programs the PMIC, so this is its actuator), PSM PUNIT, every tile, FOveros 2.0 base.
**What must come true:** ≥90% efficiency at 2.5 kA and ≥85% at 1 mA on the same package. Two regulator families (high-current vertical + low-current LDO/switched-cap on the LP Island) is the realistic route.

## A5. Hardware Task Queue (DLB class) [V1 ALREADY LISTS DLB on Xeon 500; only the placement inside the HWTD tile is new] — RANK 19 overall
**What:** a hardware queue manager that distributes fine-grained tasks/events across many cores with ordering and atomicity, no locks.
**Precedent (G):** Intel Dynamic Load Balancer (Xeon 4th gen+), used for packet and event pipelines.
**Why:** fits Francis's core principle "scalability through cores". The HWTD places *threads* on cores in <100 ns; a DLB-class queue spreads *tasks within* a thread pool across hundreds of Venusmont cores without software locks. Thread placement (HWTD) + task fan-out (queue) together make 288+ SPE cores usable by ordinary task-graph runtimes (game job systems, compilers, oneTBB).
**Fit:** inside the Thread Director tile (14A-E) as a director-core peripheral, ~1-2 mm². Touches HWTD, Compute tiles, Kache Kore.
**Overlap:** partly HWTD's territory. Present it as an HWTD extension, not a competing tile.

## A6. Inline Memory Encryption + Confidential Compute (TME-MK / TDX class) [WITHDRAWN: V1 lists TME-MK on every SKU and TDX on Xeon 500]
**What:** AES-XTS (+ integrity) on every line leaving the package to ZAM/DDR6, with per-VM or per-app keys; plus link encryption (IDE) on TB6/PCIe 6.
**Precedent (G):** Intel TME/TME-MK and TDX (Sapphire Rapids+), Diamond Rapids "Memory Encryption Engine" for DDR or CXL, TDX Connect; AMD SME/SEV-SNP; Apple SEP memory protection.
**Why (original, now withdrawn):** the tile pages never mention DRAM encryption, but the SKU pages do (TME-MK on all families, TDX on X). Xeon 500 class with vPro + 2 TB memory is the target customer for confidential VMs. The I/O page already describes PSM ↔ I/O "dedicated, encrypted channel", so link encryption has V1 precedent internally.
**Fit:** engines inside the ZAM controller tile, keys from PSM. Sizing (S): at 6 TB/s, ~200 AES-XTS pipelines at 32 GB/s each; estimate 5-12 mm² at 14A-E. Costs a few ns latency; Kache Kore hides it (plain-text inside the package). Option: encrypt only DDR6 + off-package, keep ZAM (on photonic substrate, inside the package) in plain text to save power.
**Overlap:** PSM key vault, SGX-NG. Pure addition.

## A7. Vision & XR Processing Unit (Movidius VPU / RealSense lineage) — RANK 9 overall
**What:** classic computer vision in fixed function + vector DSP: stereo depth, feature detection/tracking, optical flow, 6DoF SLAM, hand tracking pre-processing, lens/IMU sync.
**Precedent (G):** Intel Movidius Myriad X (SHAVE vector cores, stereo depth engine, used in DJI drones, Google Clips), Intel RealSense D4 vision processor, Apple R1 (Vision Pro sensor processor), Qualcomm XR2 CV engines.
**Why:** NewGen sells CRT-VR (panel takes gaze for foveation; headset makers ShallXR and Play For Dream ship it), and BionzXR already carries VRV1/VRV2 VR video. Eventide is the obvious brain for a tethered or integrated headset, but V1 has no SLAM/tracking silicon: IPU is photography ISP, HNPU is general NN. Doing SLAM on HNPU wastes the big NPU and adds latency. A dedicated vision unit is what Apple added (R1) to hit 12 ms photon-to-photon.
**Fit:** 06E (always-on capable), next to IPU and LPNPU. Estimate 4-8 mm². Touches IPU, LPNPU/HNPU, Display Engine (late-latch reprojection), Druid, XeLL Pro+ frame warp (V1 already has input-driven frame warp; this feeds it head pose).
**Overlap:** IPU 8.2 has an optical-flow blur estimator; XeLL Pro+ does warp. A7 supplies the pose and depth those don't compute.

## A8. Infrastructure / Network Processing (Mount Evans IPU, Gaudi RoCE class) [narrowed: V1 X-SKUs have UPI 1S-8S; only high-speed Ethernet/RDMA is new] — RANK 18 overall
**What:** on-package high-speed Ethernet (100-800 GbE or optical), RDMA, packet processing cores, NVMe-oF.
**Precedent (G):** Intel IPU E2000 "Mount Evans", Gaudi 2/3 (24× 200 GbE RoCE on die), NVIDIA BlueField.
**Why:** the docked X9 is called a "mobile supercomputer" with 2 TB memory, but the fastest wired link is TB6 and 2.5GbE. V1 X-SKUs do list UPI (24 GT/s, up to 4 links, 1S-8S) for multi-socket Xeon 500, so socket clustering exists; what is missing is fast network/storage-over-network (only 2.5GbE). Pairs naturally with C-category photonic external I/O (FOveros light leaving the package).
**Fit:** dock-class SKUs only; 14A-E; 10-20 mm². Touches I/O, PSM (crypto offload with A1), ZAM.
**Overlap:** none in V1; partial with Killer S1 (wireless only).

## A9. Camera Privacy Engine (Intel Partner Security Engine class) — RANK 21 overall
**What:** a secure enclave on the camera path so raw frames never reach the OS unless allowed; hardware privacy indicator; on-sensor/face-attention processing stays inside.
**Precedent (G):** Lunar Lake Partner Security Engine (camera/ISP security), Apple's camera-indicator path through the Secure Enclave.
**Fit:** small (<1 mm²) block on IPU or PSM, 14A-E. Touches IPU 8.2, PSM, LPNPU. Natural as a PSM/IPU addition, not its own tile.

## A10. Cache & Bandwidth QoS for Kache Kore (RDT class) [WITHDRAWN: V1 lists Intel RDT on Xeon 500 SKUs]
**What:** per-tile / per-process cache allocation, bandwidth monitoring and throttling (CAT, CMT, MBA).
**Precedent (G):** Intel Resource Director Technology on Xeon.
**Why:** Kache Kore is one 4 GB pool shared by CPU, 4 GPU tiles and NPUs. Without partitioning, a GPU streaming pass can evict a game's CPU working set. V1 says HWTD "dynamically routes hot data"; RDT-class hardware is how that is enforced. A feature of Kache Kore + HWTD, not a tile.

---

## Category A ranking (within category; the overall order is in 04-RANKED-SHORTLIST.md)
1. A4 Integrated Power Delivery (needed for both 2,000 W dock and 0.5 W Supersaver)
2. A1 Data Streaming & Compression Engine (V1 already ships ENQCMD with nothing to talk to)
3. A3 Silicon Lifecycle Monitor (sensor layer under TBM 5.0 + HWTD telemetry)
4. A7 Vision & XR Processing Unit (CRT-VR synergy)
5. A2 Integrated Sensor Hub (#1 for Atom phones/foldables)
6. A6 Inline Memory Encryption
7-12. A5 Task Queue, A8 Network/IPU, A9 Camera Privacy, A10 Kache QoS (A5/A9/A10 are extensions of existing tiles).

Sources: Diamond Rapids Hot Chips 2026 keynote (cdrdv2-public.intel.com/926846), ServeTheHome Panther Lake launch, Intel In-Field Scan docs (docs.kernel.org/arch/x86/ifs), Intel accelerator engine briefs (DSA/IAA/QAT/DLB).

> **Update (round 108):** The PSE "camera/ISP security" claim is not confirmed; sources describe PSE only as an isolated engine on Core Ultra Series 2. The precedent is now Apple MacBook Neo secure camera indicator + Windows Hello ESS isolated camera path (both G). Adds a dependency: a PSM-owned indicator overlay plane. See round108/113.
