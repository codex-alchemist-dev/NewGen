# Tile-tech overnight research: index of PROPOSALS

Every item below is **proposed**. Nothing here is kept or decided; Francis decides.
Columns:
- **V1 coverage:** "New" means V1 has nothing like it. "Extends V1" names the V1 item it builds on. Items V1 already covers were not proposed, and are listed at the bottom so nobody re-proposes them.
- **G/S:** grounded or speculative.
- **Check:** points to sims/CHECKS.md.

## TOP 10 for the morning (all PROPOSED; ranked by impact × evidence)
1. **R4-5 Bus-to-Die IVR** (C20, C21–C21c, HotSpot on locked B6c). 2 kW is impractical without on-package regulation (board path: 2,667 A, ~356 W loss). A single on-package stage at ≥88% peaks at 103.4 °C; 92% (GaN/DrGaN) 100.3 °C; 95% 98.1 °C; 85% fails at 106 °C.
2. **R4-4 Supersaver floor route** (C18). V1's 0.5 W floor and the decided 2 TB never-gated ZAM both hold only if 06E-M retains ≥10× JEDEC at ≤45 °C, plus Still Kache and a root-only HWTD. Requirement for Francis.
3. **R2-ZAM-1 Cool Bank Steering + Thermal Fence** (C11, Ramulator2). Refresh loss is 10/20/40/82% by temperature band. B6c ZAM runs 88.8 °C at the 42 TB/s peak (C34), so ~20% loss at JEDEC retention and ~2% with 06E-M at 10× (C29). Hold ZAM ≤95 °C.
4. **F1 Wavelength Follow + Still Rings** (C5). Ring heaters would cost 60–210 fJ/bit against the decided 10 fJ/bit budget. Comb-follow + athermal + non-volatile trim brings it to 0.2–1.6 fJ/bit.
5. **A1 V8 Redline** (C6, C14, FV sim). Sub-ms firing cuts burst overshoot from +39 K (8 ms) to +6.7 K (1 ms), confirmed with the grid model. R2-CPU-1 Crossplane Power gives the firing order a power-delivery job.
6. **N2/R2-NPU-1 Draft & Verify by default + GEMV lane** (C12, SCALE-Sim). Verifying 8 tokens costs 1.02× one decode step; batch-1 decode uses 0.2% of the array.
7. **T2/R5-2 Dispatch Ledger fast path** (C23). Decided director cores keep V1's <100 ns to ~100k events/s/core at ≤60 ns service. Storms need the Ledger.
8. **S1/R3-4 Wave Lane + R2-AUD-1 Schroeder crossover** (C4, C7). Answers V1's own Sonoral design debts at ~4–41 mW. V1's 180 Hz is exactly a living room's Schroeder frequency.
9. **R5-1 Event Overlay** (C22). Keeps V1's "≤ native" true for game events too, with ~4 ms click-to-feedback on the decided overlay planes.
10. **R2-IPU-1 eSRAM reading** (C1, CACTI). 1.25 GB of true SRAM is ~150–310 mm². Reading "1 GB eSRAM" as stacked IGZO gain-cell tiers fits V1's wording and the 8.7 mm² footprint. Francis decides.

**Round 6 boldest versions** (dossiers/R6-round6.md): 97% resonant/hybrid-SC IVR → B6c 96.7 °C (C28); 06E-M 10× retention → refresh loss 1/2/4/8% (C29); zero-fJ rings, 0.06 fJ/bit servo only (C30); Wave Lane to 500 Hz via ARD ~28 mW (C31); tree verify width 64 at 1.16× (C32); Ledger keeps <100 ns at 10× storms (C33).

**Round 7 interactions** (dossiers/R7-round7.md): compounding = 97% IVR + 06E-M 10× retention (42 TB/s at 101 °C, ~2% refresh loss), Redline + rings, tree verify cutting ZAM decode traffic ~5×. Conflicts = 88% IVR + ZAM peak overruns Tj (107.7 °C), so the floor rises to ≥92% for X9 Unleashed; per-cylinder regulators cost 8× conduction loss, so use one octet regulator with power gates (C34–C38).

Runners-up with checks: K6 two-level Kache compression (C15), Whisper NTV (C17), Glass Unit inline (C9), VDC-6P codec (C8), per-tile PQC attestation with HW ML-DSA (C24), display-direct decode (C25), rTWT gaming slot (C26).

## Full list

| ID | Tile | Proposal (one line) | V1 coverage | G/S | Check |
|---|---|---|---|---|---|
| A1 | Solar Eclipse | V8 Redline: sub-ms firing cycle (1 ms adds +6.8 K vs +39 K at 8 ms) | Extends V1 V8 HyperBOOST (8–40 ms) | S | C6, C14 + round-1 FV sim |
| A2 | Solar Eclipse | Hot-State Handoff: a thread hops cores each slot with warm state | Extends V1 V8 HyperBOOST | S | — |
| A3 | Solar Eclipse | Razor Edge timing-error guardband reclaim | New | G/S | — |
| R2-CPU-1 | Solar Eclipse | Crossplane Power: firing order alternates banks across power phases | Extends V1 Mustang firing pattern | G/S | C6 |
| B1 | Sunset Cove | P-SMT Shadow Threads | Extends V1 dual disjoint-port SMT | S | — |
| B2 | big cores | Constable load elimination (+5.1%, +8.8% SMT) | New | G | — |
| B3 | big cores | Continual Flow ROB | New (Intel lineage) | G | — |
| C1 / R3-1 | Venusmont | Hardware Task Rings (40–100× finer task grain) | New | S | analytic |
| C2 | Venusmont | Loop Lock | New | S | — |
| D1 | Lunar Eclipse | ISA-uniform UHE (AVX-512 over 256-bit) | **Touches V1 spec line (AVX-512 struck on UHE)**: Francis only | S | — |
| D2 | LP Island | Per-core LDO rails | New | G | — |
| E1 | Darkmont | Whisper NTV mode (~2–5× energy/op) | New | G | C17 |
| T1 | HWTD | Two-Speed Foresight (LPNPU trains, director predicts) | Extends V1 HWTD + decided director cores | S | — |
| T2 / R5-2 | HWTD | Dispatch Ledger fast path (keeps <100 ns p99 in storms; ≤60 ns director service) | Extends V1 HWTD + decided director cores | G/S | C23 |
| T3 | HWTD | Context Vault | New | S | — |
| T4 / R2-HWTD-1 / R3-2 | HWTD | Thermal Twin, one per director core | New | S | C10 |
| A1' | AFFINITY | Jank Ledger (measured smoothness) | Extends V1 "smoothness first" | S | — |
| A2' | AFFINITY | Lane Dimmer (photonic lane power) | Extends V1 "dark fiber leaks nothing" | S | real ring costs |
| A3' | AFFINITY | Ember Link (copper always-on path) | Extends V1 copper fallback | S | — |
| L1 / L2 | LP Island | Island retention SRAM; Island Mailbox | New | S | — |
| K1 | Kache | Sector Tags + Tag Lens (22 MB tags) | New | S | C3, C16 |
| K2 | Kache | Kache Lanes (per-client quotas) | New | S | — |
| K3 | Kache | Belady-trained replacement | New | G | — |
| K4 | Kache | Still Kache (IGZO retention in Supersaver) | Extends decided IGZO tiers | S | — |
| K5 / K6 | Kache | Compute lanes; two-level compressed residency (~1.5× hot, ~2.8× cold) | Extends V1 "cache-latency DRAM" | S | C15 |
| Z1 | ZAM | IGZO "Cool Stack" (alternative to decided 06E-M) | Alternative to a decided item: Francis only | S | — |
| R4-4 | ZAM/AFFINITY | Supersaver floor route: 06E-M ≥10× retention + TCSR + Still Kache + root-only HWTD | Keeps V1 0.5 W floor + decided 2 TB | S | C18 |
| R4-5 | Package power | Bus-to-Die IVR: single-stage on-package regulation from 12–20 V bus, ≥88% (B6c 103.4 °C at 2 kW; 85% = 106 °C, over) | Fills layer between V1 PowerVia and V1 power-delivery dock | G/S | C20, C21, C21b, C21c (92% → 100.3 °C, 95% → 98.1 °C) |
| Z2 / R2-ZAM-1 | ZAM | Cool Bank Steering + Thermal Fence (≤95 °C) | New | G | **C11 Ramulator2** |
| Z3 | ZAM | ZAM Decode Engines | Extends V1 "compute logic with DRAM stacks" | S | — |
| Z4 / Z5 / Z6 / Z7 | ZAM | Bulk-move/zero; HW tiering; inline compression; QoS classes | Extends V1 MC / per-tile priority | G/S | — |
| R3-3 | ZAM | Stack cores in each base die (8/6/4/2 ladder) | Extends decided base-die logic | S | — |
| ZAM-256 | ZAM | "8-high, 4-tier ZAM" route to 256 GB/stack | Route to decided 2 TB | S | analytic |
| E1 | Elementalist | Live GPU Handoff E1080→Druid at a frame boundary | New | S | — |
| E2 | Elementalist | Gaze-Stage Render Map (CRT-VR stages) | New | S | — |
| E3 | Elementalist | Frame-deadline DVFS from the Jank Ledger | Extends decided HWTD clocks | S | — |
| D1'–D4 | Druid | Tile Memory mode; shared BVH8 (**touches V1 "BVH2"**); Ember state; ReSTIR-lite | Extends V1 Druid | G/S | C13 (V1 consistent) |
| K1'–K6' | 2DKR | Glass Unit (inline), vector scanline, SDF corners, damage-only, linear FP16, Fluid Layer | Extends V1 2DKR | S | C9 |
| R5-1 | XeSS/Display | Event Overlay: event sprites on overlay plane at display rate (~4 ms click-to-feedback) | Extends V1 XeLL Pro+; uses decided overlay planes + HID path | S | C22 |
| X1–X5 | XeSS | Refresh-locked gen; input-warped gen; Ray Regeneration; linear 6-primary; foveation-aware | Extends V1 XeSS 5 / XeLL | S | analytic |
| N1 | LPNPU | CIM Weight Banks (the mechanism behind V1's 63 TOPS/W) | Explains V1 number | G/S | C27 |
| N2 / R2-NPU-1 / R3-6 | HNPU/LPNPU | Draft & Verify as default + bandwidth-sized GEMV lane | New | S | **C12 SCALE-Sim** |
| N3 | HNPU/ZAM | Prefill on HNPU, decode in ZAM | New | S | — |
| N4 | HNPU | MX / ternary formats (match XMX5) | Extends V1 precisions | G | — |
| N5 | LPNPU | Loihi Lane (neuromorphic always-on) | New (Intel lineage) | S | — |
| N6 | SONAR | 802.11bf sensing | Extends V1 SONAR | G/S | — |
| N7 / N8 | GNA 5.0 | Analog feature front-end; anti-spoof voice ID | Extends V1 GNA | S | — |
| I1–I4 | IPU | PCIe tether; event lane; sensor-side AI cam; neural ISP | Extends V1 IPU 8.2 | G/S | — |
| R2-IPU-1 | IPU | Read "1 GB eSRAM" as stacked IGZO gain-cell tiers | Reading of V1 wording: Francis only | S | **C1 CACTI** |
| B1'–B3' | BionzXR | JPEG AI lane; CRT-VR foveated VRV; multi-cam genlock | Extends V1 BionzXR | S | — |
| M1 / M2 | MFX | Display-direct decode (~22–38 mW at 4K60); AV2 film grain + HDR metadata | Extends V1 AV2 | G | C25 |
| DS1 | Display | Puretone Mapper (per pipe) | Extends V1 96-bit / Puretone | S | — |
| DS2 / DS3 | Display | Foveated transport; VRV2 display profile | Extends V1 VRV2 | S | — |
| R2-DISP-1 | Display | VDC-6P six-primary stream codec (~6:1, pure-tone escape) | New | S | C8 |
| DS4 / IO2 | Display/I/O | iDP-O optical link; Dock Light Port | New | S | — |
| IO1 / IO3 / IO4 / IO5 | I/O | PCIe 7.0; CXL dock memory; storage→ZAM direct; fabric-wide QoS | Extends V1 I/O | G/S | — |
| W1–W4 | Killer S1 | Wi-Fi 8; NTN Sky Link; trusted proximity; deterministic slot (rTWT/MAPC, ≤1 ms jitter) | Extends V1 S1 | G/S | C26 |
| P1–P5 / R3-9 | PSM | PQC EGP; Caliptra; RoT core per tile (HW ML-DSA, MAC on wake); PUF keys; Kache side-channel fence | Extends V1 Pluton 2.1 + EGP | G/S | C24 |
| S1 / R3-4 | Klangkerne | Wave Lane, one per SoRT cluster (~4–41 mW) | Answers V1 Sonoral design debts 01/02 | S | C4 |
| S2 | Klangkerne | Live Proxy re-decimation | Answers V1 debt 02 | S | — |
| S3 | Klangkerne | Motion Cue (front/back) | Complements V1 photogrammetry HRTF (debt 03) | G/S | — |
| S4 / S5 | Klangkerne | Room Fit; Sweet Spot Follow (crosstalk cancellation) | New | G | — |
| R2-AUD-1 | Klangkerne | Schroeder-adaptive crossover per zone | Extends V1 180 Hz Tiefton | G | C7 (V1 180 Hz confirmed) |
| F1 | FOveros 2.0 | Wavelength Follow + Still Rings (tuning 0.2–1.6 fJ/bit) | Enables decided ~10 fJ/bit | S | C5 |
| F2–F4 / R3-5 | FOveros 2.0 | Topology Profiles; Comb Clock; Spare Colours; ring banks as cores | Extends V1 / decided fabric | S | — |
| F5 | FOveros 2.0 | Comb standby seed (touches 0.5 W battery floor) | Question for Francis | S | — |

## Already covered by V1 or decided V2 work: NOT proposed (do not re-propose)
- Using the idle iGPU's RTU for audio. V1 Sonoral rejected it on the record.
- Tile sleep/wake through HWTD (V1). Media/background/always-on sensing (V1). Model weights cached in the bLLC (V1 Kache "AI model inference").
- Photogrammetry HRTF personalisation (V1 debt 03 mitigation).
- Everything on the Elementalist V2 kept list.
- Clustered decode, load-value prediction, ahead branch prediction, memory renaming (V2 CPU notes).
- HWTD director cores; Kache SRAM + IGZO tiers; ZAM 2 TB / 8 stacks / 06E-M; display as its own tile; the attojoule photonic stack; fabric multicast and DVFS ladder.
- Photonic tensor cores in the HNPU (rejected: Lightmatter's Nature 2025 chip is 0.84 TOPS/W).

## Questions for Francis surfaced by the research
0. C18: 06E-M retention ≥10× JEDEC at ≤45 °C, so the 2 TB never-gated ZAM fits V1’s 0.5 W Supersaver floor.
1. D1: AVX-512 on UHE? This touches a V1 spec line.
2. D2': shared BVH8 for Druid? This touches V1's "BVH2".
3. R2-IPU-1: read "1 GB eSRAM" as stacked IGZO tiers?
4. Display: "96-bit" (6 × 16) vs the 5-channel figure shown on the page.
5. R2-ZAM-1: hold ZAM at ≤95 °C at the 42 TB/s peak (floorplan).
6. F5: comb standby power within the 0.5 W floor.
