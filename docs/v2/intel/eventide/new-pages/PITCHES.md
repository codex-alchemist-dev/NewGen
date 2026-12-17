# Eventide V2 new-page pitches (PROPOSED, round 1)

Each entry is content only. Status tags: **KEPT** = Francis decision or kept V2 item. **PROPOSED** = awaiting Francis. **V1** = already in V1 Eventide, cited, not new.

---

## 1. Xe-sync: advanced variable refresh (Intel gaming)

**What it is.** The next step past VRR. V1 has full VRR with no upper refresh cap on every display (Display tile). Xe-sync is the frame-to-scanout timing that makes VRR honest in games: the display tile paces each frame to the panel's next refresh slot, measures the result, and feeds the timing back to the game.

**Why its own page.** VRR is a V1 display feature. The game-side timing that uses it has no V1 home, and it is the part gamers feel (frame pacing, input-to-photon delay).

**V2 technologies featured**
- KEPT: hardware flip metering on the display tile (Elementalist V2 `api-feature-audit.md` §7). Precedent: NVIDIA Blackwell, EXT_present_timing.
- KEPT: hardware XeLL frame scheduling (sleep and VSync alignment moved into hardware on the display tile).
- KEPT: direct-scanout overlay planes, so games skip the compositor (Grounded: MPO).
- PROPOSED: end-to-end latency timestamps, stamped by hardware from input to scan-out.

**New technologies, with figures**
- Refresh slot timing: a 1200 Hz iDP panel has a refresh period of 0.833 ms. The V1 I/O tile guarantees refresh-cycle latency under 100 µs. Xe-sync must hit the slot inside that budget.
- Frame timing error: to size.
- Name: Xe-sync is proposed here, not in V1 or any V2 note. Francis to confirm.

**Sources.** Elementalist V2 `api-feature-audit.md` §7 and §7b; Display tile V1 (VRR, iDP 1200 Hz); I/O tile V1 (<100 µs refresh latency). Precedent: Nvidia Reflex, Intel XeLL (both named in the audit).

**Trade-off up front.** Pacing to a slot can add delay on fast frames. The page must show the input-to-photon numbers, not only the smoothness.

---

## 2. Intel gaming features: V2 additions

**What it is.** A page on what the Elementalist and display tiles add for games beyond V1. V1 already features XeSS 5.0, XeFG 3.0, Xe-MFG 2.0 and XeLL Pro+ on the Elementalist page. This pitch covers only what V2 adds on top of them.

**Why its own page.** Each addition needs a driver and API story, and most are features games can use directly.

**V2 technologies featured (KEPT unless marked)**
- Gaussian splat engine: Gaussian mode in the raster processing elements, reusing the triangle datapath. Mixes captured splat scenes with meshes at full rate. Kept (Dec 15).
- Hardware shading cache in the GPU-side cache (V1 Elementalist page: the E1080 uses the Kache Kore 4 GB bLLC as its cache): shaded results reused across frames until lighting or view terms change. Kept (Dec 15).
- Late-warp engine and beam-raced slice warp on the display tile. Kept (Dec 15).
- Direct input path to the display tile's warp unit. Kept (Dec 15).
- Instant clock ramp and scan-order sliced rendering. PROPOSED.

**New technologies, with figures**
- Splat rasteriser: about 23× faster splat raster and about 24× energy efficiency, precedent GauRast (2025), for about 0.2% of SoC area. The Elementalist tile cost of the splat engine plus the shading cache is about +0.5 to 0.7% of tile area.
- Shading cache: about 1.5 to 3× shading throughput on temporally coherent scenes. Scene-dependent, to size on real content. Capacity: V1 gives the GPU-side cache as Kache Kore's 4 GB. The 512 MB figure in `gaming-extras.md` is not in V1 and is to reconcile before any copy.
- Reprojection precedent: Reflex 2 frame warp, 56 ms to 14 ms in THE FINALS (precedent, from the Elementalist audit).

**Sources.** Elementalist V2 `gaming-extras.md` (decided Dec 15: both kept); `api-feature-audit.md` §2, §7, §7b. Driver needs: splat primitive type and shading-cache invalidation hints (driver V2 notes).

**Open question.** GPU cache capacity: V1 says 4 GB (Kache Kore). `gaming-extras.md` says 512 MB. See README, question 1.

---

## 3. Efficiency: phone battery life in a laptop

**What it is.** The story page for Eventide's efficiency. Headline direction (Francis): even the strongest laptops get phone-class battery life when browsing, watching video, or in meetings. Standard laptop envelope is a dynamic 0.5 to 15 W curve, heavily weighted toward 0.5 W. Power and clocks adapt to the environment through AFFINITY and HWTD; every chip idles below 1 W (Francis, Dec 16).

**Why its own page.** V1 says the battery story in pieces: Lunar's 1.2 to 8 W TDP range (V1), Darkmont's 1 to 5 W system draw (V1), Supersaver at 0.5 to 5 W (V1 Thread Director). It never puts the whole chain on one page, and V2 adds the energy items that make it possible.

**V2 technologies featured**
- 06E node: 2.96× perf/W against the 14A baseline, the recomputed figure (V1 said +54%). −35% power against 04A. Node factor 1.92× over V1's 1.54×. KEPT (Dec 16).
- Umbra/Penumbra execution in the Lunar cores: −25 to −35% energy per instruction at equal performance. KEPT (Francis, Dec 17).
- Both-Edge Clocking on top of the resonant mesh: −8 to −12% core dynamic power. DECIDED.
- Ahead branch prediction: +4.4% IPC at about 1.5× energy per prediction (ISCA 2025). KEPT (V1-era decision).
- Memory renaming, way prediction, and Eclipse Syzygy state migration. KEPT or DECIDED per the Lunar ledger.
- Refresh on demand (pitch 4) and the dynamic envelope.

**New technologies, with figures**
- Lunar ledger, V1 parity point to the 5 W platform goal: 2.8 to 4.3× perf/W on the ledger (PPW ledger PR 398). The low end is still short; levers F, G, H, I and K are unsized.
- Platform goal (design): at 5 W total platform power, all office work at last-generation P-core speed. Display, memory and the rest take about 2 to 2.5 W (coordinator estimate).
- Standby: every chip idles below 1 W; standby leakage is a separate static term.

**Sources.** Lunar Eclipse `ppw-ledger.md`; 06E node notes; Thread Director V1 (AFFINITY, 0.5 to 2,000 W contexts); Darkmont V1 (1 to 5 W, sub-µW idle per cluster); Lunar V1 (1.2 to 8 W TDP).

**Trade-off up front.** The 5 W platform goal is not yet met at the low end. The page needs the ledger gap stated, not only the best case.

---

## 4. Display: refresh on demand

**What it is.** The page for the display pipeline that drops to 0 Hz when nothing changes. V1 mentions this as one feature on the Thread Director page ("the panel simply does not refresh until content changes"). It has no page of its own.

**Why its own page.** It is the most direct battery story on the platform, and V2 adds the mechanism that makes it safe to use everywhere: the refresh governor and the display-tile scheduler.

**V2 technologies featured**
- Display-tile XeLL scheduler and frame pacing. KEPT (Elementalist V2 §7b).
- Power-side refresh governor per region and plane. PROPOSED (research item D1, reconciled list rank 14).
- Tickless idle with the GNA standing watch (V1). Cited.

**New technologies, with figures**
- Refresh rate: 0 Hz on static content. V1 says the pipeline drops below the 1 Hz floor to zero.
- Wake latency on input: to size. V1 gives <100 µs for any refresh cycle on the iDP path.
- Display power at idle: to size on the panel model (panel watts per SKU are the missing V1 input).

**Sources.** Thread Director V1 (Refresh On Demand, System Quiescence); Display tile V1 (VRR, iDP 1200 Hz); I/O tile V1 (<100 µs). Coordinates with the Display tile V2 thread.

---

## 5. Accelerator tile: QAT, DSA, IAA, DLB

**What it is.** A tile page for the accelerators V1 already names on the SKU pages: QAT, DSA, IAA and DLB. These are V1 technologies, not new ones. V1 lists them on Xeon SKUs, and no tile page holds them. ENQCMD ships on every UHP and DP core with no device to talk to on non-Xeon SKUs.

**Why its own page.** It gives V1's accelerators a tile page. DSA was decided for every SKU (Francis, PR 396, Dec 17), so the tile serves all families, not only Xeon.

**V2 technologies featured**
- DSA on every SKU. KEPT (Francis, PR 396, Dec 17; Venusmont V2 P6).
- DLB placed in the Thread Director tile (research item A5). PROPOSED.
- Shares GDeflate, Zstd and LZ4 with the Elementalist V2 decompressor. KEPT.

**New technologies, with figures**
- Tile size: 6 to 12 mm² per complex (research estimate, to size). Core Ultra gets a cut-down complex.
- Placement: next to the ZAM controller and I/O tile, on 14A-E (proposed).

**Sources.** V1 Xeon 500 SKU pages (QAT, DSA, IAA, DLB, RDT, TDX); V1 Thread Director; research `04-RANKED-SHORTLIST.md` item 6.

---

## 6. Platform sensor hub (LP Island)

**What it is.** An always-on sensor hub in the LP Island: hinge, accelerometer, ambient light and the other platform sensors, with its own micro-NPU and SRAM, so the LPE cores and LPNPU can sleep while sensing continues.

**Why its own page.** V1 has no sensor hub. V1's LPNPU runs wake-on-voice and SONAR but has no platform-sensor path, and sensor work currently wakes the LPE cores.

**V2 technologies featured**
- Island Sense Mesh (die sensors). KEPT.
- Ageing monitors and idle self-healing (30-year rule). KEPT.
- GNA batching for sensor data. PROPOSED.

**New technologies, with figures**
- Area: 0.5 to 1.5 mm² on 06E (research estimate, to size).
- Power: always-on, to size. The LPNPU's always-on figure is under 1.4 W at peak (V1); the sensor hub's share is to size.
- Priority: the main gap for Atom phones and foldables (research ranking).

**Sources.** V1 LPNPU, GNA 5.0 and PSM tile pages; research `04-RANKED-SHORTLIST.md` item 5; reconciled list ranks 9 and 12.

---

## 7. Hardware memory tagging

**What it is.** Data-memory safety in hardware: each allocation carries a tag, and every load and store is checked against it. V1 has CET for control-flow integrity and TME-MK for memory encryption, but nothing for data-memory safety.

**Why its own page.** It is a feature of all five core classes, on every SKU. Eventide's security story is otherwise V1 (TME-MK, CET, Boot Guard).

**V2 technologies featured**
- Kept ECC and scrub on memories: tags share the ECC budget. KEPT (soft-error decision).
- Memory-controller tag check for every engine. PROPOSED.

**New technologies, with figures**
- Tag storage, shown both ways (round 1 ruling: ECC-shared tag option):
  - Separate carve-out: about 62.5 GB of tags at 2 TB unified memory (3.1%), research item B1.
  - Tags sharing the kept ECC bits: about 10% of capacity, research item Q17.
  - The page states the shared figure as the default, with the carve-out as the alternative.
- Precedent: x86 ChkTag announced October 2025 (Intel and AMD); Apple MIE ships on M5 (precedent, from research, not re-checked here).
- Both figures are kept in the doc. Reconcile on the ECC-shared layout before any copy.

**Sources.** V1 CET, TME-MK, Boot Guard; V1 ZAM controller (ECC, inline on Xeon 500); research B1 and Q17.

---

## 8. LLM context engine (Kache Kore peripheral)

**What it is.** A peripheral on the Kache Kore tile that holds the KV cache for LLM inference in the IGZO gain-cell tiers, so long contexts stop evicting to ZAM. V1 names the Kache Kore as a 4 GB bLLC and does not say what runs in it for AI.

**Why its own page.** It puts AI memory on the central cache, which V1 does not describe.

**V2 technologies featured**
- Kache Kore tiers: SRAM hot tier on 04A, IGZO gain-cell capacity tiers on 06E. KEPT (Francis, Dec 16).
- Kache stays central. KEPT (Dec 15).
- XMX5 paged FP4 KV path on Elementalist. KEPT (api and XMX5 audits).

**New technologies, with figures (corrected in round 1)**
- Against the kept XMX5 paged FP4 KV path: 2.05× (8B model at 128k context, 732 to 1,500 tok/s). This replaces the earlier 289 to 1,240 tok/s figure, which compared against an unpaged baseline.
- Trade-off: putting all KV in Kache loses to the paged path unless Kache bandwidth reaches about 24 TB/s. V1 gives no Kache bandwidth. Kache bandwidth is an open figure.
- Area: 1 to 3 mm² (research estimate, to size).

**Sources.** V1 Kache Kore (hub); V1 Elementalist XMX5; research C1 and round 18 (41a47de).

---

## 9. Vision and XR processing tile

**What it is.** A tile for head tracking, dense optical flow and XR pose. It feeds head pose to the late-warp engine on the display tile, so a headset or XR window reprojects with the newest pose.

**Why its own page.** V1's IPU handles camera ISP and the display tile handles VR video, but no V1 tile handles pose or optical flow. Eventide's VR story (stereo BVH caching, VRV1/VRV2) needs a pose source.

**V2 technologies featured**
- Late-warp engine on the display tile (Elementalist §7b). KEPT.
- Beam-raced slice warp. KEPT.
- Direct input path to the warp unit. KEPT.

**New technologies, with figures**
- Area: 4 to 8 mm² on 06E, next to the IPU and LPNPU (research estimate, to size).
- Precedent: Apple R1 and Movidius (from research, not re-checked here).
- Synergy: the CRT-VR page (Sony lineage) uses the same pose path.

**Sources.** V1 IPU, Display tile (VR), Elementalist V2 §7b; research A7.

---

## 10. Post-quantum crypto engine

**What it is.** A hardware engine for post-quantum signatures and key exchange, in the PSM block, with a bulk lane for the data path.

**Why its own page.** V1's PSM tile uses P-256 ECC master keys in non-volatile memory. V1 sells Xeon 500 as "government deployable", so a post-quantum path is part of the same claim.

**V2 technologies featured**
- TPM 2.0 v1.85 with PQC on 14A-E. KEPT (approved).
- Boot Guard and Secure Boot (V1). Cited.

**New technologies, with figures**
- Area: 0.3 to 0.8 mm² in PSM (research estimate, to size).
- Signature size: ML-DSA-87 signatures are about 40× larger than ECDSA. Flag for the EGP storage budget.
- Deadline: CNSA 2.0 requires post-quantum firmware signing from 2030 (research, not re-checked here).

**Sources.** V1 PSM tile (ECC P-256 master keys); V1 Xeon 500 ("government deployable"); research C2; approved 14A-E TPM 2.0 v1.85 PQC decision.

---

## Not pitched here

- Integrated power delivery (research A4): the 06E on-package regulators are KEPT. A wider on-package VR network would extend that decision and is left to the power workstream.
- Gaming items that V1 already names (XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+).
- Druid, 2D Kanvas, Klangkerne and SoRT pages: see open PRs 469, 474, 475, 476.
