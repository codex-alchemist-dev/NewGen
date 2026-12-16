# Tile-tech overnight research: index of PROPOSALS

Every item below is **proposed**. Nothing here is kept or decided; Francis decides.
Columns:
- **V1 coverage:** "New" means V1 has nothing like it. "Extends V1" names the V1 item it builds on. Items V1 already covers were not proposed, and are listed at the bottom so nobody re-proposes them.
- **G/S:** grounded or speculative.
- **Check:** points to sims/CHECKS.md.

## TOP 10 for the morning (all PROPOSED; refreshed after round 16; ranked by which V1 number each one makes true)
1. **R4-4 06E-M ≥10× retention** (C18, C29, C65, C75). This makes V1's 0.5 W Supersaver floor and 0.8 W reading-on-the-train true with the decided 2 TB never-gated ZAM: self-refresh 1.29 → 0.13 W. At the dock it also cuts the 42 TB/s refresh loss from ~20% to ~2%. It is a requirement on 06E-M for Francis.
2. **R15-1 Event-driven root director** (C73, C75). Taking V1's TD "~2-3W Typical" as the baseline, this brings the reading case to ~0.08 W, with wake under 2 ns, so the <100 ns claim holds. Builds on the decided director cores. Together with #1 it is 82% of the route to V1's 0.8 W.
3. **R10-1 ZAM Fast Power-Down** (C66, C70, C72). This makes V1's 5.7 W X9 Efficiency mode true. Active idle drops 0.80 → 0.155 W/stack, every stack stays powered, and exit takes ~18 ns. The Efficiency ledger lands at ~2.5-3.0 W. R11-1 and R12-1 add margin (R12-1 is flagged against the never-gate rule).
4. **R4-5 Bus-to-Die IVR + bypass under ~300 W** (C20, C21, C34, C39, C67). This makes V1's 2 kW Unleashed true: 2 kW at ZAM 42 TB/s holds 100.7 °C at 97% efficiency. The bypass keeps it from costing 5-25 W undocked (HotSpot 82.9 / 90.3 / 84.6 °C).
5. **F1 Wavelength Follow + Still Rings** (C5, C30, C40, C67). Critical on both the dock and battery. Without it, parked rings cost 106 W on battery, and at 2 kW the photonic edge becomes the hotspot at 117.8 °C.
6. **R2-ZAM-1 Cool Bank Steering + Thermal Fence** (C11, C34). Holds ZAM ≤95 °C at peak (B6c: 88.8 °C), so the refresh cliff never bites.
7. **N2/R2-NPU-1 Draft & Verify + GEMV lane** (C12, C32, C38, C41). Tree verify costs 1.16× one decode step, cuts ZAM decode traffic 10 → 2.1 TB/s, and brings energy from 38.4 to 8.1 mJ/token.
8. **T2/R5-2 Dispatch Ledger fast path** (C23, C33). Keeps V1's <100 ns HWTD claim through event storms (p99.9 69 ns at 1M/s/core).
9. **R2-IPU-1 eSRAM as IGZO tiers** (C1, C42, C75). V1's "1 GB eSRAM" fits the 8.7 mm² footprint and idles at µW instead of 1.3-12.8 W. Part of the 0.8 W route.
10. **A1 V8 Redline firing order** (C6, C14, C36). Sub-ms firing keeps V8 burst ripple to ≤0.8 K. Use one shared octet regulator (per-core regulators cost 8× conduction loss).

Runners-up: S1 Wave Lane + Schroeder crossover (C4, C7, C31); R5-1 Event Overlay (C22); R5-3 Audio Late-Latch (6.4 → 2.2 ms wired, ~5.2 ms wireless via XB6; C43, C44); R13-1 Skeleton Fabric + R13-2 near-threshold comb (fabric 1.0 → ~0.03 W at light load; C71); K3 learned replacement (C55).

**Round 6 boldest versions** (dossiers/R6-round6.md): 97% resonant/hybrid-SC IVR → B6c 96.7 °C (C28); 06E-M 10× retention → refresh loss 1/2/4/8% (C29); zero-fJ rings, 0.06 fJ/bit servo only (C30); Wave Lane to 500 Hz via ARD ~28 mW (C31); tree verify width 64 at 1.16× (C32); Ledger keeps <100 ns at 10× storms (C33).

**Round 7 interactions** (dossiers/R7-round7.md): compounding = 97% IVR + 06E-M 10× retention (42 TB/s at 101 °C, ~2% refresh loss), Redline + rings, tree verify cutting ZAM decode traffic ~5×. Conflicts = 88% IVR + ZAM peak overruns Tj (107.7 °C), so the floor rises to ≥92% for X9 Unleashed; per-cylinder regulators cost 8× conduction loss, so use one octet regulator with power gates (C34–C38).

**Round 8 off the dock** (dossiers/R8-round8.md, Case column below; 176 W, Tj 105 °C): dock-only = R4-5 IVR, R2-ZAM-1, A1 Redline. Battery = R4-4 Supersaver floor, R2-IPU-1 IGZO eSRAM. Both, battery-led = F1 rings (parked rings 106 W heaters vs 0.06 W athermal), N2 tree verify (8.1 vs 38.4 mJ/token from ZAM), R5-1 Event Overlay. New conflict: an always-in-path 88% IVR adds 23.9 W (HotSpot +7.4 K, 90.3 °C) at 176 W, so IVR bypass under ~300 W is proposed (C39–C42).

**Round 10 Supersaver ledger** (dossiers/R10-round10.md, C65): all battery-tagged proposals together come to ~248 mW, about half of V1's 0.5 W floor. ZAM self-refresh with 06E-M ≥10× retention is the biggest line (129 mW) and the one requirement the floor rests on. Efficiency mode (5.7 W): ZAM Fast Power-Down R10-1 cuts ZAM active idle 6.4 → ~1.8 W (C66).

**Round 11 dock ledger** (dossiers/R11-round11.md, C67, HotSpot): 2 kW + ZAM 42 TB/s holds 100.7 °C only with IVR 97% + F1 rings + retention. Classic ring heaters make the photonic edge the hotspot at 117.8 °C, so F1 is critical on the dock as well as battery. Worst case (IVR 88% + heaters) 122.5 °C.

**Round 12 Efficiency ledger** (dossiers/R12-round12.md, C70): V1's X9 5.7 W Efficiency mode sums to ~4.6 W with the ZAM power-down proposals (R10-1/R11-1/R12-1) and ~9.7 W without them. The fabric battery rung (1.0 W) is the next biggest line.

**Round 13 fabric below the rung** (dossiers/R13-round13.md, C71): at light load the fabric is all static. The comb pump (~0.3 W, A) is the hidden floor. Skeleton Fabric + near-threshold comb take the fabric 1.0 → ~0.03 W and Efficiency mode 4.61 → ~3.64 W.

**Round 14 CPU line** (dossiers/R14-round14.md, C72, McPAT-scaled): 2 light-load Darkmont cores draw ~0.1-0.3 W (V1's 0.18 W/core is consistent), so the Efficiency ledger is ~3.0 W against V1's 5.7 W. ZAM is ~44% of it.

**Round 15 HWTD + Druid** (dossiers/R15-round15.md, C73-C74): from V1's TD baseline of ~2-3 W, an event-driven root director gets to 31-50 mW (60-100 mW with one tile director). The Efficiency ledger is ~2.5 W, or ~5.4 W if the hub's 3 W Druid floor holds (question 9).

**Round 16, the route to V1's 0.8 W reading-on-the-train** (dossiers/R16-round16.md, C75): R15-1 TD + R4-4 retention + LPNPU/IPU retention bring it to ~0.41 W, which makes V1's 0.8 W true with ~0.4 W to spare, provided Druid is power-cut as the TD page says. The line-by-line sum of the individual V1 tile figures is ~4.6 W.

**Round 18 second pass + cross-check** (dossiers/R18-round18.md, C76-C77): new item R18-1 GNA VAD-gated mics (R18-2 withdrawn: V1 already has cache pre-warming); R18-3 Druid Snapshot Resume is context for question 9 only. Checked against missing-tiles r36-49: R5-3/A2, R15-1/A2, C7/L1/K4, the Q15/Q16/Q18 links and all merges are consistent.

**Round 19 Balanced 55 W** (dossiers/R19-round19.md, C78, HotSpot): peak 51.7 °C, so Balanced is power-limited. IVR bypass, R10-1 and Lane Dimmer together free ~10.7 W (19%) for compute.

**Round 20 cross-mode table** (dossiers/R20-round20.md, C79): one route per V1 X9 power figure. 0.8 W: R4-4 + R15-1 + IPU/LPNPU. 5.7 W: R10-1 + R13. 55 W: bypass + R10-1. 2 kW: IVR + F1 + retention. F1 and the IVR-with-bypass are needed at both ends.

**Round 21 director standby** (dossiers/R21-round21.md, C80): R15-1 as sized (31-50 mW) is 3-5× a phone's whole 10 mW Connected Standby. R21-1 director deep sleep (NV flops + µW wake controller) brings it to ~33 µW.

**Round 22 sensitivity** (dossiers/R22-round22.md, C81): both battery routes rest on just two requirements. 06E-M retention needs ≥5.9× for 0.5 W (≥2.5× for 0.8 W; 10× keeps margin), and R10-1 alone is enough for 5.7 W. Every other line has ≥2× slack.

**Round 23 dock sensitivity** (dossiers/R23-round23.md, C82, HotSpot): the IVR holds down to 92% (103.9 °C at ZAM 42 TB/s). The dock's worst corner is the load-bearing factor: 116.2 °C, so the HWTD governs to ~1.83 kW sustained there (an existing decision, not a new item).

**Round 25 per family** (dossiers/R25-round25.md, C83; same basis as missing-tiles r70-r76): the X9 sets the retention spec (≥5.9×). U9-594H, not X9, is the tightest Efficiency case: ZAM is 53% of its 2.5 W even with R10-1, so R11-1/R12-1 (power-down states inside powered stacks, never gating; Q7 is Francis's call) matter most there. R10-1 is needed on every ZAM SKU. R4-5, R2-ZAM-1 and A1 apply to X9/X7/Xeon only.

**Round 26 Xeon** (dossiers/R26-round26.md, C84): the HWTD checks hold at V1's 376 cores. R26-1 is how a 1S-8S Xeon keeps V1's "<100ns Decision Latency": every decision stays socket-local, and cross-socket balancing runs at a 0.1-1 ms grain (an addition).

**Round 27 IGZO refresh** (dossiers/R27-round27.md, C85; shared basis with missing-tiles r82: 0.2 s, 0.01-0.3 pJ/bit): Kache IGZO refresh is 1.7-155 mW, not ~0.02 mW. The 0.8 W route still holds (≤0.56 W). For the 0.5 W floor, keep only ≤1 GB of IGZO live in Supersaver (missing-tiles r63 rule); retention then stays at ≥6× rather than ~19×.

Runners-up with checks: K6 two-level Kache compression (C15), Whisper NTV (C17), Glass Unit inline (C9), VDC-6P codec (C8), per-tile PQC attestation with HW ML-DSA (C24), display-direct decode (C25), rTWT gaming slot (C26).

**Round 29 comb-laser floor** (dossiers/R29-round29.md, C87; real QD comb >30% PCE, Kerr microcomb 5.6% all-in): the laser takes ~2/3 of the decided 10 fJ/bit at every rung (battery 0.66 W, docked 6.6 W, Unleashed 53 W at 6 dB). It is reached with a QD-class comb at >=30%, <=6 dB link loss and near-zero-power ring trim; (contrast: today's 5.6% Kerr microcombs would need 35 fJ/bit). Dark-link mode covers dark states; any lit state costs >=~0.3 W (one comb), confirming R13.

**Round 30 ring trim** (dossiers/R30-round30.md, C88): the decided EO rings reach their share with F1; for contrast, plain heaters would cost ~45 fJ/bit (357 W at Unleashed). Existing F1 (athermal + NV trim) sizes at 0.02-1.1 fJ/bit, so with R29's laser share F1 becomes load-bearing for the decided 10 fJ/bit at every rung (sizing, no new item).

**Round 31 link loss** (dossiers/R31-round31.md, C89): the decided 10 fJ/bit is reached through five path requirements (<=5.5 dB; contrast: an unoptimised 9.2 dB path would need ~14 fJ/bit for the laser): comb on the sending tile, <=8 rings per bus, ~0.3 dB FOveros 2.0 couplers, 0.05 dB/cm SiN, tighter margin. The coupler is the load-bearing package requirement. Under wide-slow lanes F1's NV trim is even more required.

**Round 32 fabric ledger** (dossiers/R32-round32.md, C90): the decided ~10 fJ/bit is reached at 9.1 fJ/bit (112G lanes) or 8.3 (32G wide-slow): laser 5.9, modulator 1.25, ser/des 0.4-1.0, clock 0.3-0.5, receiverless 0.4, trim ~0.05. Rungs: battery 0.83 W, docked 8.3 W, Unleashed 67 W. The laser path (R29+R31) is the only line without 2x slack.

**Round 33 fabric heat** (dossiers/R33-round33.md, C91, HotSpot): 67 W of Unleashed fabric adds +1.7 C (103.6-103.7 C, under 105) whether combs sit on tiles or in the edge zone; on-tile keeps the edge 16 C cooler. Open requirement: the QD comb must hold ~30% WPE near 90-100 C, or sit at its tile's cool edge.

**Round 34 2DKR loop** (dossiers/R34-round34.md, C92): the limit is data movement. V1's ~0.8 W at 16 layers 8K HDR is reached by R34-1 Kanvas Residency (layers pinned in Kache Kore, like V1's BVH residency; 0.22 W vs 2.6 W from ZAM), plus R34-2 lossless UI compression and R34-3 a 4 MB glass window buffer. K4 damage-only is the biggest lever (~20x).

**Round 35 Killer S1 + PSM** (dossiers/R35-round35.md, C93): Killer's limit is the transmit PA. V1's 0.8-1.2 W at full 8x8 is reached during 5 Gbps uploads (3.4 W with a plain PA) by R35-1 Array-gain power mode (spend V1's two-chip array gain on lower per-chain power, 0.80 W) and R35-2 Doherty+DPD PA (0.55 W); R35-3 RX chain shedding is a policy. PSM checks (PQC boot, attestation rate, PUF, masking) all hold with no new hardware.

**Round 36 Display + I/O** (dossiers/R36-round36.md, C94): only V1's 16K@1200Hz (docked) is hard: 18.1 Tbps raw. Reached with 6:1 VRV2 + DS4 optical (4.5 W vs 15 W copper) + R36-1 compressed-domain scan-out (GPU writes VRV2 slices; ZAM read 21.7 -> 3.6 W, no display-tile encoder; warped slices still decode/re-encode) + R36-2 scan-out from Kache (0.3 W). Laptop panels are <0.3 W.

**Round 37 IPU/BionzXR/MFX** (dossiers/R37-round37.md, C95): all V1 media figures hold on pJ/px. Tightest: MFX 0.6 W at 8K120 (best real decoders); R37-2 decodes straight into R36-1's compressed scan-out format to keep it. R37-1 puts BionzXR reference frames in Kache, compressed (1.15 -> 0.1 W). Wording flag: V1's IPU-BionzXR "direct copper" link is FOveros 2.0 under the kept all-photonic rule.

**Round 38 NPUs** (dossiers/R38-round38.md, C96): TOPS/W figures hold (LPNPU 63 within published CIM). The limit is V1's 13B "full context" on a 6-8 W HNPU: KV traffic at 128k is ~22 W with full-head FP16 KV, 2.3 W with GQA + INT4 KV. R38-1 shares XMX5's kept KV page format with the HNPU; R38-2 pins XeSS weights over the 32 MB scratchpad in Kache (V1 says 32-48 MB). Kache residency asks from R34-R38 total ~1-1.5 GB docked.

**Round 39 audio** (dossiers/R39-round39.md, C97): V1's 96M ray-steps/s is 256k per 2.67 ms block; with 50-100 ms response accumulation, 64 sources stay under ~5% energy noise. S5 laptop crosstalk cancellation holds (~6 dB regularized boost near 1.9 kHz; 1.4 cm head tolerance vs 0.6 cm tracking error). R39-1 audible-first ray allocation is a small firmware-level item.

**Round 40 Kache residency** (dossiers/R40-round40.md, C98): with every residency ask (V1 BVH + BLAS, R34-R38) at once, bandwidth is ~5.5% of Kache, but capacity is tight on V1 sizes: 33-55% pinned on X9, ~50% on 0.5-1 GB SKUs; under ~16% with the decided V2 tiers. R40-1 residency governor (HWTD cap + priority, partial BVH pinning). New Q10: do V2 Kache tiers apply to every SKU?

**Round 41 frame generation** (dossiers/R41-round41.md, C99): at 16K@1200 Hz frame gen is memory-bound (4.7 TB/s, ~45% of a tile's ZAM share), not compute-bound. R41-1 fused multi-output frame gen reads the sources once per render interval and writes compressed slices (~8x less, ~0.6 TB/s); the kept late-warp keeps each frame current. Morning brief refreshed with rounds 33-40.

**Round 42 CPU hotspots** (dossiers/R42-round42.md, C100): at 04A density a Solar Eclipse core is ~0.84 mm2 and ~10-12 W/mm2 at 6.0-6.5 GHz (~25 W/mm2 at the 10 GHz V8 burst), so spreading out of the core is the limit. V1's 8-40 ms rotating bursts match the ~12 ms hotspot time constant. R42-1 diamond carrier under the decided backside power cuts the spreading rise ~12x (51 -> 4 K at 6.5 GHz).

## Full list

| ID | Tile | Proposal (one line) | V1 coverage | G/S | Check | Case |
|---|---|---|---|---|---|---|
| A1 | Solar Eclipse | V8 Redline: sub-ms firing cycle (1 ms adds +6.8 K vs +39 K at 8 ms) | Extends V1 V8 HyperBOOST (8–40 ms) | S | C6, C14 + round-1 FV sim | dock |
| A2 | Solar Eclipse | Hot-State Handoff: a thread hops cores each slot with warm state | Extends V1 V8 HyperBOOST | S | C56 | dock |
| A3 | Solar Eclipse | Razor Edge timing-error guardband reclaim | New | G/S | C48 | both |
| R2-CPU-1 | Solar Eclipse | Crossplane Power: firing order alternates banks across power phases | Extends V1 Mustang firing pattern | G/S | C6 | dock |
| B1 | Sunset Cove | P-SMT Shadow Threads | Extends V1 dual disjoint-port SMT | S | C56 | both |
| B2 | big cores | Constable load elimination (+5.1%, +8.8% SMT) | New | G | C56 | both |
| B3 | big cores | Continual Flow ROB | New (Intel lineage) | G | C56 | both |
| C1 / R3-1 | Venusmont | Hardware Task Rings (40–100× finer task grain) | New | S | analytic | both |
| C2 | Venusmont | Loop Lock | New | S | C56 | both |
| D1 | Lunar Eclipse | ISA-uniform UHE (AVX-512 over 256-bit) | **Touches V1 spec line (AVX-512 struck on UHE)**: Francis only | S | C56 | both |
| D2 | LP Island | Per-core LDO rails | New | G | C47 | battery |
| E1 | Darkmont | Whisper NTV mode (~2–5× energy/op) | New | G | C17 | both |
| T1 | HWTD | Two-Speed Foresight (LPNPU trains, director predicts) | Extends V1 HWTD + decided director cores | S | C57 | both |
| T2 / R5-2 | HWTD | Dispatch Ledger fast path (keeps <100 ns p99 in storms; ≤60 ns director service) | Extends V1 HWTD + decided director cores | G/S | C23 | both |
| T3 | HWTD | Context Vault | New | S | C57 | battery |
| T4 / R2-HWTD-1 / R3-2 | HWTD | Thermal Twin, one per director core | New | S | C10 | both |
| A1' | AFFINITY | Jank Ledger (measured smoothness) | Extends V1 "smoothness first" | S | C60 | both |
| A2' | AFFINITY | Lane Dimmer (photonic lane power) | Extends V1 "dark fiber leaks nothing" | S | real ring costs | battery |
| A3' | AFFINITY | Ember Link (copper always-on path) | Extends V1 copper fallback | S | C52 | battery |
| L1 / L2 | LP Island | Island retention SRAM; Island Mailbox | New | S | C57 | battery |
| K1 | Kache | Sector Tags + Tag Lens (22 MB tags) | New | S | C3, C16 | both |
| K2 | Kache | Kache Lanes (per-client quotas) | New | S | C58 | both |
| K3 | Kache | Belady-trained replacement | New | G | C55 | both |
| K4 | Kache | Still Kache (IGZO retention in Supersaver) | Extends decided IGZO tiers | S | C45 | battery |
| K5 / K6 | Kache | Compute lanes; two-level compressed residency (~1.5× hot, ~2.8× cold) | Extends V1 "cache-latency DRAM" | S | C15 | both |
| Z1 | ZAM | IGZO "Cool Stack" (alternative to decided 06E-M) | Alternative to a decided item: Francis only | S | C58 | both |
| R4-4 | ZAM/AFFINITY | Supersaver floor route: 06E-M ≥10× retention + TCSR + Still Kache + root-only HWTD | Keeps V1 0.5 W floor + decided 2 TB | S | C18 | battery |
| R4-5 | Package power | Bus-to-Die IVR: single-stage on-package regulation from 12–20 V bus, ≥88% (B6c 103.4 °C at 2 kW; 85% = 106 °C, over) | Fills layer between V1 PowerVia and V1 power-delivery dock | G/S | C20, C21, C21b, C21c (92% → 100.3 °C, 95% → 98.1 °C) | dock |
| Z2 / R2-ZAM-1 | ZAM | Cool Bank Steering + Thermal Fence (≤95 °C) | New | G | **C11 Ramulator2** | dock |
| Z3 | ZAM | ZAM Decode Engines | Extends V1 "compute logic with DRAM stacks" | S | C58 | both |
| Z4 / Z5 / Z6 / Z7 | ZAM | Bulk-move/zero; HW tiering; inline compression; QoS classes | Extends V1 MC / per-tile priority | G/S | C58 | both |
| R3-3 | ZAM | Stack cores in each base die (8/6/4/2 ladder) | Extends decided base-die logic | S | C58 | both |
| ZAM-256 | ZAM | "8-high, 4-tier ZAM" route to 256 GB/stack | Route to decided 2 TB | S | analytic | both |
| E1 | Elementalist | Live GPU Handoff E1080→Druid at a frame boundary | New | S | C46 | both |
| E2 | Elementalist | Gaze-Stage Render Map (CRT-VR stages) | New | S | C59 | both |
| E3 | Elementalist | Frame-deadline DVFS from the Jank Ledger | Extends decided HWTD clocks | S | C60 | battery |
| D1'–D4 | Druid | Tile Memory mode; shared BVH8 (**touches V1 "BVH2"**); Ember state; ReSTIR-lite | Extends V1 Druid | G/S | C13 (V1 consistent) | battery |
| K1'–K6' | 2DKR | Glass Unit (inline), vector scanline, SDF corners, damage-only, linear FP16, Fluid Layer | Extends V1 2DKR | S | C9 | battery |
| R5-1 | XeSS/Display | Event Overlay: event sprites on overlay plane at display rate (~4 ms click-to-feedback) | Extends V1 XeLL Pro+; uses decided overlay planes + HID path | S | C22 | both |
| R5-3 | Klangkerne/SoRT | Audio Late-Latch: keep 128-smp IR updates, apply head-pose rotation + binaural decode in 32-smp sub-blocks with a 2 kHz IMU; motion-to-ear 6.4 → ~2.2 ms (~0.4 GMAC/s, ~0.4 mW) | Extends V1 Sonoral 6.4 ms (V1 has no sub-block pose path); wireless via XB6 pose back-channel ~5.2 ms with rotation on the SoC | G | C43, C44 | both |
| R10-1 | ZAM | ZAM Fast Power-Down: precharge-style power-down with PHY lock kept, all stacks powered; 0.80 → 0.155 W/stack, exit ~18 ns (inside HWTD <100 ns); Efficiency-mode ZAM 6.4 → ~1.8 W | Not in V1 (no power-down or self-refresh text on the ZAM tile or hub pages); floorplan idle 0.80 W/stack | G | C66, C78 | battery + Balanced 55 W |
| R11-1 | ZAM | Per-channel PHY sleep inside fast power-down (lane drivers off, stack clock kept): PHY 45 → 17 mW/stack, exit ~20-50 ns; Efficiency ZAM 1.76 → 1.55 W | Not in V1 | G/S | C68 | battery |
| R12-1 | ZAM | Base-die domain idling inside a powered stack (controller + refresh always on; datapath/engines in retention idle): base die 50 → 18 mW/stack; Efficiency ZAM 1.55 → 1.32 W. FLAGGED: Francis to rule vs never-gate | Not in V1 | G/S | C69 | battery |
| R13-1 | FOveros 2.0 | Skeleton Fabric: below the battery rung, light only a spanning tree through the Kache hub (38 λ vs 80 Lane Dimmer floor); +1-2 ns multi-hop | Between decided battery rung and dark LP-only mode (both decided, not re-proposed); builds on A2 | G/S | C71 | battery |
| R13-2 | FOveros 2.0 | Near-threshold comb: pump held just above Kerr threshold while skeleton lines carry traffic; fabric ~0.31 → ~0.03 W | Differs from F5 (seed only, no traffic) | S | C71 | battery |
| R15-1 | HWTD | Event-driven root director: directors clock-gated between events (0.6% busy at light load), others in retention; V1 2-3 W -> root 31-50 mW, root + tile director 60-100 mW; wake <2 ns | Builds on decided director cores; V1 TD '~2-3W Typical' is the baseline | G/S | C73 | battery |
| R18-1 | GNA 5.0 | VAD-gated mic array: 1 low-power mic + analog VAD, others wake in ms with 200 ms pre-roll; 2.4 → 0.26 mW | Extends V1 GNA (V1 has no mic-array power policy) | G | C76 | battery |
| R21-1 | HWTD | Director deep sleep: when nothing is runnable, director state in 06E FE NV flops, core off, µW wake controller (RTC + IRQ) wakes it in ~1-10 µs; ~33 µW avg (0.3% of phone PH1 10 mW); X9 lid-closed root 31-50 → ~0.03 mW | Policy on decided director cores; below R15-1 | G/S | C80 | battery |
| R26-1 | HWTD (Xeon) | Socket-local <100 ns decisions; root directors swap load summaries over UPI every ~0.1-1 ms and migrate across sockets only at that grain (~80 MB/s, <0.1% of a link) | V1 Xeon 1S-8S; builds on decided directors | G | C84 | Xeon |
| (R18-3) | Druid | CONTEXT ONLY, not a proposal (Druid design is Francis's): Snapshot Resume to weigh under question 9. Power-cut with context in Kache IGZO, resume 0.07-0.27 ms; refresh while cut 0.05-0.64 mW at 1/s (IGZO holds ~s) | Context for hub '3W floor' vs TD 'power-cut' | S | C76 | battery |
| X1–X5 | XeSS | Refresh-locked gen; input-warped gen; Ray Regeneration; linear 6-primary; foveation-aware | Extends V1 XeSS 5 / XeLL | S | analytic | both |
| N1 | LPNPU | CIM Weight Banks (the mechanism behind V1's 63 TOPS/W) | Explains V1 number | G/S | C27 | battery |
| N2 / R2-NPU-1 / R3-6 | HNPU/LPNPU | Draft & Verify as default + bandwidth-sized GEMV lane | New | S | **C12 SCALE-Sim** | both |
| N3 | HNPU/ZAM | Prefill on HNPU, decode in ZAM | New | S | C50 | both |
| N4 | HNPU | MX / ternary formats (match XMX5) | Extends V1 precisions | G | C61 | both |
| N5 | LPNPU | Loihi Lane (neuromorphic always-on) | New (Intel lineage) | S | C61 | battery |
| N6 | SONAR | 802.11bf sensing | Extends V1 SONAR | G/S | C61 | battery |
| N7 / N8 | GNA 5.0 | Analog feature front-end; anti-spoof voice ID | Extends V1 GNA | S | C61 | battery |
| I1–I4 | IPU | PCIe tether; event lane; sensor-side AI cam; neural ISP | Extends V1 IPU 8.2 | G/S | C62 | both |
| R2-IPU-1 | IPU | Read "1 GB eSRAM" as stacked IGZO gain-cell tiers | Reading of V1 wording: Francis only | S | **C1 CACTI** | battery |
| B1'–B3' | BionzXR | JPEG AI lane; CRT-VR foveated VRV; multi-cam genlock | Extends V1 BionzXR | S | C62 | both |
| M1 / M2 | MFX | Display-direct decode (~22–38 mW at 4K60); AV2 film grain + HDR metadata | Extends V1 AV2 | G | C25 | battery |
| DS1 | Display | Puretone Mapper (per pipe) | Extends V1 96-bit / Puretone | S | C63 | both |
| DS2 / DS3 | Display | Foveated transport; VRV2 display profile | Extends V1 VRV2 | S | C59 | both |
| R2-DISP-1 | Display | VDC-6P six-primary stream codec (~6:1, pure-tone escape) | New | S | C8 | both |
| DS4 / IO2 | Display/I/O | iDP-O optical link; Dock Light Port | New | S | C54 | dock |
| IO1 / IO3 / IO4 / IO5 | I/O | PCIe 7.0; CXL dock memory; storage→ZAM direct; fabric-wide QoS | Extends V1 I/O | G/S | C49 | both |
| W1–W4 | Killer S1 | Wi-Fi 8; NTN Sky Link; trusted proximity; deterministic slot (rTWT/MAPC, ≤1 ms jitter) | Extends V1 S1 | G/S | C26 | battery |
| P1–P5 / R3-9 | PSM | PQC EGP; Caliptra; RoT core per tile (HW ML-DSA, MAC on wake); PUF keys; Kache side-channel fence | Extends V1 Pluton 2.1 + EGP | G/S | C24 | both |
| S1 / R3-4 | Klangkerne | Wave Lane, one per SoRT cluster (~4–41 mW) | Answers V1 Sonoral design debts 01/02 | S | C4 | both |
| S2 | Klangkerne | Live Proxy re-decimation | Answers V1 debt 02 | S | C64 | both |
| S3 | Klangkerne | Motion Cue (front/back) | Complements V1 photogrammetry HRTF (debt 03) | G/S | C64 | both |
| S4 / S5 | Klangkerne | Room Fit; Sweet Spot Follow (crosstalk cancellation) | New | G | C51 | battery |
| R2-AUD-1 | Klangkerne | Schroeder-adaptive crossover per zone | Extends V1 180 Hz Tiefton | G | C7 (V1 180 Hz confirmed) | both |
| F1 | FOveros 2.0 | Wavelength Follow + Still Rings (tuning 0.2–1.6 fJ/bit) | Enables decided ~10 fJ/bit | S | C5 | both (critical on both: battery C40, dock C67) |
| F2–F4 / R3-5 | FOveros 2.0 | Topology Profiles; Comb Clock; Spare Colours; ring banks as cores | Extends V1 / decided fabric | S | C53 | both |
| F5 | FOveros 2.0 | Comb standby seed (touches 0.5 W battery floor) | Question for Francis | S | C64 | battery |

## Already covered by V1 or decided V2 work: NOT proposed (do not re-propose)
- R18-2 "Schedule-Ahead Warmup" (withdrawn): V1 TD page already has "proactive core preparation : frequency scaling, voltage adjustment, and cache pre-warming before threads become runnable". C76's numbers (51-205 µs cold stall vs 1-4 µs warmed) only size V1's feature for Kache.
- Using the idle iGPU's RTU for audio. V1 Sonoral rejected it on the record.
- Tile sleep/wake through HWTD (V1). Media/background/always-on sensing (V1). Model weights cached in the bLLC (V1 Kache "AI model inference").
- Photogrammetry HRTF personalisation (V1 debt 03 mitigation).
- Everything on the Elementalist V2 kept list.
- Clustered decode, load-value prediction, ahead branch prediction, memory renaming (V2 CPU notes).
- HWTD director cores; Kache SRAM + IGZO tiers; ZAM 2 TB / 8 stacks / 06E-M; display as its own tile; the attojoule photonic stack; fabric multicast and DVFS ladder.
- Photonic tensor cores in the HNPU (rejected: Lightmatter's Nature 2025 chip is 0.84 TOPS/W).

## Questions for Francis surfaced by the research
0. C18: 06E-M retention ≥10× JEDEC at ≤45 °C, so the 2 TB never-gated ZAM fits V1’s 0.5 W Supersaver floor. (C81/C85: ≥5.9× is the true floor for 0.5 W if Kache keeps ≤1 GB IGZO live in Supersaver, ~19× if a 12 GB room stays live at 0.3 pJ/bit; ≥2.5× for the 0.8 W reading case; 10× is the comfortable target.)
1. D1: AVX-512 on UHE? This touches a V1 spec line.
2. D2': shared BVH8 for Druid? This touches V1's "BVH2".
3. R2-IPU-1: read "1 GB eSRAM" as stacked IGZO tiers?
4. Display: "96-bit" (6 × 16) vs the 5-channel figure shown on the page.
5. R2-ZAM-1: hold ZAM at ≤95 °C at the 42 TB/s peak (floorplan).
6. F5: comb standby power within the 0.5 W floor.
7. R12-1 (matters most on U9-594H, C83): does idling clock/power domains inside a powered ZAM base die (refresh, contents and capacity untouched) sit within "stacks are never gated"?
8. E2 (C59): on CRT-VR, shade fresh content every scan pass (flat ~69 Gpx/s/eye, best motion clarity) or render at ~240 Hz with late warp (5-26 Gpx/s/eye)?
9. Druid in Efficiency/Supersaver: hub "3W floor, no shutdown" vs TD page "Druid all power-cut". The Efficiency ledger is 2.48 W one way and 5.43 W the other (C74). Context (not a proposal): R18-3 Snapshot Resume would allow a power-cut with <1-frame resume at ~0.05-0.64 mW of IGZO refresh while cut. V1 also says D390 is "GPU-switch Safe (instant on/off)" (v1-cpu-gpu-sku INCONSISTENCIES L20, C86).
10. (Q10, R40) Do the decided Kache SRAM + IGZO tiers apply to every SKU's Kache (V1 0.5-4 GB), or X9 only?
