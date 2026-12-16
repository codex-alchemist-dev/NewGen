# Elementalist V2 across every Arc E- SKU (draft, Dec 16)

Francis (Dec 16): "We always discussed elementalist in the context of the E1080 ... FOUR E1080s. So we should probably consider and analyze elementalist in the context of all of the arc E- SKUs."
Draft for the coordinator. **Est.** marks are my arithmetic, not checked yet. fp.py was not run (floorplan on hold).

## 0. Basis
- **V1 sources:** the overview lineup (Intel/Eventide/index.html, "Arc E-Series"), the SKU generator (scripts/eventide-sku-model.js), and AFFINITY profiles (overview). Overnight research: /mnt/project-files/research-overnight/v1-cpu-gpu-sku/ (MASTER-SKU-TABLE, INCONSISTENCIES, gpu/00-arc-lineup).
- **V/f and power:** the same model as ai-pf-target.md. That is 04A Ieff (Vt 0.15 V, α 1.3), f ∝ Ieff/V anchored at 0.70 V ≈ 3.3 GHz, and P ∝ f·V². The E1080 anchor is 300–375 W per tile at 2.5 GHz, which is 1.36–1.70 W per core at about 0.49 V. Dynamic power only.

| Clock | 1.0 | 1.77 | 2.0 | 2.5 | 2.65 | 2.8 | 3.0 | 3.1 | 3.2 | 3.3 GHz |
|---|---|---|---|---|---|---|---|---|---|---|
| Voltage (est.) | 0.25 | 0.35 | 0.39 | 0.49 | 0.52 | 0.56 | 0.61 | 0.64 | 0.67 | 0.70 V |
| W per Xe5 core (est.) | 0.15–0.19 | 0.50–0.63 | 0.70–0.87 | 1.36–1.70 | 1.66–2.07 | 2.0–2.5 | 2.6–3.2 | 2.9–3.7 | 3.3–4.1 | 3.8–4.7 |

- **AI FP4 dense per core:**
  - Each core has 16 XMX5 at 7,706 FP4 ops/clk each (V1's 3,853 × doubled K-depth) = 123.3 TOPS/GHz.
  - The XMX5 runs wide-and-slow at the 2.65 GHz AI point. XeAVX adds packed FP4 at 8.19 TOPS/GHz at the SKU base clock.
  - Sparse doubles only the XMX5 part.

## 1. The two V1 lineups
**RULING (coordinator, on Francis's delegation, Dec 16 23:33 PH): both lineups are real parts.** The overview names stay on the dedicated small dies (E770 48, E750 22, E580 18, E560 12, E390 10, E380 8, E310 6). The generator's cut-down E1080 tiles are renamed so nothing clashes: **E880** = 150 cores (was generator "E580"), **E960** = 176 cores (was generator "E770"), **E980** = 200 cores (kept). Every SKU page keeps its V1 core counts; only the clashing GPU names change. Francis's words: "Youre much smarter than my past AIs, so ill give you a bit of steering wheel here." **Names later set by Francis (card, Dec 17 ~00:08 PH): E1070 = 176 cores, E1060 = 150 cores; E880/E960 retired.**

**CORRECTION (coordinator, Dec 17, after Francis: "they ship with the core ultras. Check all the SKUs again."): the V1 SKU pages' GPU names are right and their 150 / 176 / 200 core counts were generator errors.** Hosts are now: U3-535HX = E580 (18-core lineup die), U5-555HX = E770 (48), U7-575HX = E1070 (176-core E1080 cut), U9-595HX = E1080; X7/X9 unchanged. Checked against every V1 SKU page on main: only these four Core Ultra HX parts and the six X7/X9 parts carry an Elementalist; every other SKU has Druid only. Hosts for the rest were set in §6 (Dec 17). This supersedes the earlier U7 = full E1080 ruling.

V1 record (before the ruling):
| Model | Overview lineup cores / boost | SKU generator cores (host SKU) | Note |
|---|---|---|---|
| E1080 | 220 per tile, 2.5 GHz, x4 | 220; U9-595HX x1, X7-577HX x2, X7-578HK x1, X7-579HKX x2, X9-597HX x4, X9-598HK x2, X9-599HKX x4 | SKU boost 2.31–2.46 GHz (1.9 + 0.045n) |
| E980 | not in lineup | 200 (U7-575HX) | no "900" Arc tier (dropped; U7 now E1070, correction §1) |
| E770 | 48, 3.3 GHz, "rivals RTX 5090" | 176 (U5-555HX) | 3.7x core mismatch |
| E750 | 22, 3.2, "RTX 5080 tier" | none | |
| E580 | 18, 3.1, "RTX 5070Ti tier" | 150 (U3-535HX) | 8.3x core mismatch |
| E560 | 12, 3.0, "RTX 5070 tier" | none (GPU_CLASS 128, unused) | |
| E390 | 10, 2.9, "RTX 5060Ti tier" | none (GPU_CLASS lists it twice: 88 and 96) | |
| E380 | 8, 2.8, "RTX 5060 tier" | none | |
| E310 | 6, 2.7, "RTX 5050 tier" | none (GPU_CLASS 64, unused) | |

Other V1 conflicts that touch the GPU:
- Every Elementalist SKU in Core Ultra is HX, locked at 35–53 W. No Core Ultra HK (300 W Unleashed) carries an Elementalist (PW-1).
- X9-597HX ships 4x E1080 but has no Unleashed/dock figure. Its Performance-profile TDP is 146 W, and AFFINITY instructs HWTD to use "1–2 tiles" in Performance and "All 4 tiles" only in Unleashed (DK-1).
- The SKU generator's ZAM bandwidth is about 3.6–5.5 TB/s and set by suffix, not stack count (RM-1). V2 has 8 stacks at about 42 TB/s.
- The V2 ZAM ladder lists I9 with 6 stacks, but V1 Core i500 has no ZAM (DDR6 ≤256 GB only).
- V1 TOPS uses a flat ~9.63 per XMX5 unit on every model, whatever the clock.

## 2. Per-SKU table (V2, est.)
| SKU (cores) | Host (V1) | Tiles | Base (sheet) | FP4 dense / sparse | GPU W at base | AI-mode W | W at 1.77 GHz (0.35 V) | ZAM stacks (ladder) / peak | Bytes per 1k FP4 ops |
|---|---|---|---|---|---|---|---|---|---|
| E1080 x4 (880) | X9-597HX, X9-599HKX | 4 | 2.5 | 306 / 593 PF | 1,200–1,500 | 1,460–1,820 | 440–550 | 8 / ~42 TB/s | 0.14 |
| E1080 x2 (440) | X9-598HK, X7-577HX/579HKX | 2 | 2.5 | 153 / 297 PF | 600–750 | 730–910 | 220–280 | 8 (X9) or 6 (X7) | 0.27 (X9) / 0.21 (X7) |
| E1080 x1 (220) | U9-595HX, X7-578HK | 1 | 2.5 | 76 / 148 PF | 300–375 | 360–460 | 110–140 | 6 / ~31 TB/s | 0.41 |
| E1070 (176, cut E1080 tile; replaces generator "E980" 200) | U7-575HX | 1 (cut) | 3.3 (lineup) | 62 / 120 PF | 660–825 at 3.3 | 290–360 | 90–110 | 4 / ~21 TB/s | 0.34 |
| E1060 (150, cut E1080 tile) | none yet | 1 (cut) | 3.1 (lineup) | 53 / 102 PF | 440–550 at 3.1 | 250–310 | 75–95 | 2 (low-U) / ~10.5 TB/s | 0.20 |
| E770 (48) | U5-555HX | own die | 3.3 | 17 / 33 PF | 180–225 | 80–100 | 24–30 | host-dependent | 4 stacks: 1.24 |
| E750 (22) | none | own die | 3.2 | 7.8 / 15 PF | 73–91 | 36–46 | 11–14 | | 4 stacks: 2.7 |
| E580 (18) | U3-535HX | own die | 3.1 | 6.3 / 12 PF | 53–66 | 30–37 | 9–11 | | 2 stacks: 1.7 |
| E560 (12) | none | own die | 3.0 | 4.2 / 8.1 PF | 31–39 | 20–25 | 6–8 | | 2 stacks: 2.5 |
| E390 (10) | none | own die | 2.9 | 3.5 / 6.8 PF | 23–28 | 17–21 | 5–6 | | 2 stacks: 3.0 |
| E380 (8) | none | own die | 2.8 | 2.8 / 5.4 PF | 16–20 | 13–17 | 4–5 | | 2 stacks: 3.8 |
| E310 (6) | none | own die | 2.7 | 2.1 / 4.1 PF | 11–13 | 10–12 | 3–4 | | 2 stacks: 5.0 |

Peak ZAM bandwidth is about 5.25 TB/s per stack. The bytes/op column uses peak bandwidth against dense FP4.

## 3. Findings
1. **Small SKUs pay for their high clocks.** V1 gives the smaller parts the higher boost (3.0–3.3 GHz vs E1080's 2.5). On 04A that is 0.6–0.7 V, so each core costs 2–3x an E1080 core. For example, E770 (48 cores) at 3.3 GHz is about 180–225 W, against a 55–95 W Performance envelope (whole chip). **Laptop base clocks for E770/E750/E580 do not fit any non-docked envelope.** They fit only docked/Unleashed. The clocks.md "Base" column may need a laptop row, the way battery base already has one.
2. **SKU-generator "big" parts on Core Ultra HX (150–220 cores, locked at 35–53 W) can't run near 2.5 GHz.** At 35–53 W the whole tile sits at about 1.0 GHz (0.25 V Vmin rung, 0.15–0.19 W/core → 26–42 W for 176–220 cores). That is still a lot of GPU: 220 cores at 1 GHz ≈ 0.4x the base raster of a full tile. The 0.25 V ladder is what makes these SKUs work at all.
3. **Battery** (AFFINITY instructs HWTD: battery envelope 0.5–45 W, Efficiency = Elementalist off, Balanced = 1 tile):
   - A whole E1080 tile at the 0.25 V rung (~1 GHz) is about 33–42 W. That only fits by taking nearly the entire 45 W.
   - Every lineup small SKU (E310–E770) runs on battery at 1.77 GHz/0.35 V in 3–30 W. So battery works for all E SKUs, but E1080-class parts sit near the 1 GHz rung.
4. **16 XMX5 per core on small SKUs.**
   - Granularity is fine. The coarseness is in the 512-lane core itself (6 cores on E310), not in XMX.
   - The XMX share of a small die is larger. Est. +0.30–0.34 mm² per core, so an E310 die gains about +2 mm².
   - AI per SKU is now 2.1 PF (E310) to 17 PF (E770) dense FP4. E310 alone is about 0.6x a 5090's 3,350 sparse TOPS (4.1 PF sparse vs 3.35 PF). Fine.
5. **Bandwidth per op.** The flagship x4 is the hungriest (0.14 B per 1k ops at peak ZAM). Small SKUs on 2–4 stacks get 1.2–5 B per 1k ops, so they are compute-bound, not memory-bound. E1060 (150 cores) on 2 stacks would be the worst single-tile case at 0.20, but it has no host now.
6. **Two 04A logic tiers + 06E base + 512 MB L3** is sized for a ~375 mm² tile. For the lineup's own small dies (6–48 cores, est. 10–100 mm² of logic), a 2-tier split gives tiny tiers and an extra bond step for nothing. Proposal: small SKUs use **one 04A tier on the 06E base**, with L3 scaled per SKU (e.g. 32–128 MB; V1 L3 is 24 MB per tile). The 2-tier stack only for E1080-class tiles (≥~150 cores). This needs a decision.
7. **Frame-Time Lanes.** The front end is per die and fixed, so its ~6% lane-cell area is a bigger share of a small die (est. well under 1 mm²). The V8 caps in clocks.md (6.0 GHz small, 6.2 flagship) keep the i9 rule. No change.
8. **1 Pbps fabric.** Single-tile and small SKUs use FOveros 2.0 only for ZAM, Kache and the rest of the package; no GPU bisection. The fabric DVFS ladder covers them. No change.
9. **Per-island regulators.** Amps at base clock (est.):
   - E1080 tile: ~770 A at 0.49 V (75 mm² at 10 A/mm²).
   - E1070 (176 cores; at the generator "E770" 3.3 GHz): ~1,180 A, which is more than the flagship.
   - E770 (48 cores at 3.3 GHz): ~320 A (≈32 mm², about a third of its die).
   - High-clock small dies carry a proportionally large regulator. That is another reason to lower their laptop clocks. Open for the floorplan, as before.
10. **i9 rule check:** the clocks.md peaks hold (small SKUs' Max Turbo 3.4–3.8, TVB ≤4.0, V8 ≤6.0; E1080 4.0/4.2/6.2). E980 has no row; it needs one between E770 and E1080.

## 4. Questions (for the coordinator / Francis)
1. ~~Which lineup is canon~~ SETTLED: both (ruling in §1). E1060/E1070/E980 clocks need rows (they previously borrowed the small dies' 3.1/3.3 GHz).
2. ~~Small-SKU clocks~~ SETTLED (Francis card, Dec 16 23:34 PH): V1 clocks are the docked base, and laptop and battery rows are added (clocks.md). The E1060/E1070/E980 clocks are a coordinator ruling.
3. ~~Small-SKU stack~~ SETTLED (Francis card, Dec 16 23:34 PH): the small dedicated dies use one 04A logic tier on the 06E base with a scaled L3. The cut E1080 tiles (E1060, E1070, E980) keep the two-tier E1080 stack.
4. ~~E980~~ DROPPED (Francis, Dec 16 23:35 PH: "i chose to go for 10 instead of 9 so we have the glorious 1080"). The 200-core cut is retired. U7-575HX: E1070 (correction §1). Names SETTLED (Francis card, Dec 17): E1060 = 150 cores, E1070 = 176 cores (E880/E960 retired).
   - ~~SUPERSEDED by the §1 correction: U7-575HX gets a full 220-core E1080~~, clocked below the U9-595HX so the two split by clocks (i7 vs i9). U7 E1080: docked base 2.5 / all-core turbo ~2.75 / Max Turbo 3.9 / TVB 4.1 / V8 6.0 GHz (my fill-in under the ruling); U9 keeps the flagship peaks 4.0 / 4.2 / 6.2. Laptop envelope as the U9 single tile (25 W, ~0.8 GHz). (Superseded.)
5. Which ZAM stack count does each Elementalist host get (I9 has no ZAM in V1)?
6. ~~Hosts for E1060, E750, E560, E390, E380, E310~~ SETTLED: §6 Core Ultra mapping.
7. Power flag (see §6 table for every part): E770 (48 cores) and E580 (18) now sit in Core Ultra HX (35–53 W chip). The 35 W laptop envelope in clocks.md leaves almost nothing for the CPU at the 35 W HX point; HWTD/AFFINITY must share it (E770 laptop ~1.95 GHz assumes 35 W GPU).

## 5. Leakage on the added XMX5 area (coordinator add-on, Dec 16): CLOSED
- Basis: 04A HVT flavour (Vt ≈0.24 V, 1 pA/µm at 25 °C, SS 40 mV/dec; ELECTRICAL.md), XMX domain at 0.52 V.
- Assumptions (mine): SS scales with T, Vt falls ~0.7 mV/K, footprint width ~4×10⁷ µm per mm² of logic (85x density × ~0.03 µm per device).
- At Tj 95 °C: SS ≈49 mV/dec, Vt ≈0.19 V, ~135 pA/µm. That is ~3 mW/mm², ~0.2–0.4 W per tile on the doubled XMX area (~70–140 mm²).
- At 125 °C worst case: ~680 pA/µm, ~15 mW/mm², ~1–2 W per tile.
- Against ~250–300 W of XMX dynamic power per tile in AI mode, this is under 1%. Even 10x on the width estimate stays under 5%.
- Idle XMX5 is power-gated, and hot reverse back-gate bias (operating-range decision) lowers it further.
- **The 305 PF figure stands; the open note is closed.**


## 6. Core Ultra lineup: Elementalist on every part (Dec 17)
**Francis's direction (Dec 17):** Core Ultra carries an Elementalist and, on most parts, no Druid. His words: "Core ultra should be using more elementalists... ultras are for high graphcis laptops that srent overkill, having an elementalist and no druid matters more than having both. Choose your dsicretion." Then: "Ofc some still have dual when available. Aka more expensive ones."
**Coordinator rulings under that delegation (Dec 17):**
- The mapping below, one Elementalist per Core Ultra part. Suffix order is V / U / H / HK / HX.
- HK and HX parts keep V1's Druid (U3 D310, U5 D330, U7 D360, U9 D390) alongside the Elementalist.
- U, H and V parts carry the Elementalist only.
- U9 row amended (Francis, Dec 17: "Iirc the E580 should be the lowest GPU for u9"): V / U / H / HK / HX = E580 / E750 / E770 / E1060 / E1080.
- This supersedes §1's correction for U3/U5/U7 (HX parts: E580 / E770 / E1070; U9-595HX keeps E1080). Every Arc E GPU now has a host.

Power basis:
- **U / H / HK / V:** V1 SKU generator (scripts/eventide-sku-model.js).
  - Balanced = tier tdpBase (U3 15, U5 18, U7 22, U9 28 W) × suffix tdpMult (V 0.30, U 0.35, H 0.50, HK 0.85).
  - Performance = Balanced × 1.8 + 15 W.
  - **GPU budget = half of Performance.** This is my assumption, for a light-CPU gaming load.
  - Only HK reaches docked Unleashed (generator: 650 W chip).
- **HX: Francis's Core Ultra HX power (Dec 16, relayed by the coordinator).**
  - PBP ~55 W.
  - MTP U3 125 / U5 160 / U7 200 / U9 250 W.
  - Peaks 165 / 210 / 265 / 330 W.
  - GPU budget = MTP − 30 W for a light CPU (my assumption).
- Clocks come from the §0 V/f model, capped at the sheet base.
- **Every laptop base is a dynamic reference envelope (coordinator ruling, option (a)).** The sheet shows it next to the docked/base clock. HWTD raises clocks whenever there is power or thermal headroom, with AFFINITY as its input (e.g. HX peaks, a lighter CPU, a dock).

| SKU | GPU | Druid | Chip power W | GPU budget (est.) | Base clock (sheet) | Laptop base (reference envelope) | Share of base | FP32 TFLOPS in budget | Flag |
|---|---|---|---|---|---|---|---|---|---|
| U3-537V | E310 (6) | — | 4 / 22 | ~11 W | 2.7 GHz | ~2.64 GHz | 98% | 16.2 |  |
| U3-533U | E310 (6) | — | 5 / 24 | ~12 W | 2.7 GHz | ~2.70 GHz | 100% | 16.6 |  |
| U3-534H | E380 (8) | — | 8 / 29 | ~14 W | 2.8 GHz | ~2.63 GHz | 94% | 21.5 |  |
| U3-536HK | E390 (10) | D310 | 13 / 38 | ~19 W | 2.9 GHz | ~2.67 GHz | 92% | 27.3 | docked Unleashed (650 W chip) reaches base |
| U3-535HX | E580 (18) | D310 | PBP ~55 / MTP 125 (peak 165) | ~95 W | 3.1 GHz | ~3.10 GHz | 100% | 57.1 |  |
| U5-557V | E380 (8) | — | 5 / 24 | ~12 W | 2.8 GHz | ~2.48 GHz | 89% | 20.4 |  |
| U5-553U | E390 (10) | — | 6 / 26 | ~13 W | 2.9 GHz | ~2.38 GHz | 82% | 24.3 |  |
| U5-554H | E560 (12) | — | 9 / 31 | ~16 W | 3.0 GHz | ~2.37 GHz | 79% | 29.1 | below base |
| U5-556HK | E580 (18) | D330 | 15 / 42 | ~21 W | 3.1 GHz | ~2.29 GHz | 74% | 42.3 | below base · docked Unleashed (650 W chip) reaches base |
| U5-555HX | E770 (48) | D330 | PBP ~55 / MTP 160 (peak 210) | ~130 W | 3.3 GHz | ~2.95 GHz | 89% | 144.8 |  |
| U7-577V | E390 (10) | — | 7 / 28 | ~14 W | 2.9 GHz | ~2.43 GHz | 84% | 24.9 |  |
| U7-573U | E560 (12) | — | 8 / 29 | ~14 W | 3.0 GHz | ~2.32 GHz | 77% | 28.5 | below base |
| U7-574H | E750 (22) | — | 11 / 35 | ~18 W | 3.2 GHz | ~2.01 GHz | 63% | 45.4 | below base |
| U7-576HK | E770 (48) | D360 | 19 / 49 | ~24 W | 3.3 GHz | ~1.70 GHz | 52% | 83.7 | below base · docked Unleashed (650 W chip) reaches base |
| U7-575HX | E1070 (176) | D360 | PBP ~55 / MTP 200 (peak 265) | ~170 W | 2.7 GHz | ~2.15 GHz | 80% | 388.3 | below base |
| U9-597V | E580 (18) | — | 8 / 29 | ~14 W | 3.1 GHz | ~2.02 GHz | 65% | 37.3 | below base |
| U9-593U | E750 (22) | — | 10 / 33 | ~16 W | 3.2 GHz | ~1.97 GHz | 62% | 44.4 | below base |
| U9-594H | E770 (48) | — | 14 / 40 | ~20 W | 3.3 GHz | ~1.57 GHz | 47% | 77.0 | **FLAG**: well below base |
| U9-596HK | E1060 (150) | D390 | 24 / 58 | ~29 W | 2.8 GHz | ~1.10 GHz | 39% | 168.6 | **FLAG**: well below base · docked Unleashed (650 W chip) reaches base |
| U9-595HX | E1080 (220) | D390 | PBP ~55 / MTP 250 (peak 330) | ~220 W | 2.5 GHz | ~2.18 GHz | 87% | 491.2 |  |

Findings (est.):
- **HX parts (at Francis's power):**
  - U3-535HX E580 holds full base (needs ~59 W).
  - U5-555HX E770 ~2.95 GHz (89%). It reaches ~3.2 GHz at the 210 W peak and needs ~202 W for 3.3 GHz.
  - U7-575HX E1070 ~2.15 GHz (80%). It reaches ~2.4 GHz at the 265 W peak; full 2.7 GHz needs ~349 W.
  - U9-595HX E1080 ~2.18 GHz (87%). It reaches ~2.4 GHz at the 330 W peak; full 2.5 GHz needs ~337 W.
  - **So not every HX holds full base undocked.** E1070 and E1080 need more than the HX peak, and E770 only reaches its base near the peak. All four are ≥80%.
- **Near base (≥80%):** every E310/E380/E390 V and U part, and U3-536HK.
- **50-80%:** U5-554H, U5-556HK, U7-573U, U7-574H, U7-576HK, U9-597V, U9-593U (1.7-2.4 GHz).
- **Under 50% of base:**
  - U9-594H E770 ~1.57 GHz (47%).
  - U9-596HK E1060 ~1.10 GHz undocked (39%); docked Unleashed reaches base.
- Low clock is not low throughput. U9-596HK E1060 at ~1.1 GHz is ~169 TFLOPS in ~29 W, more than any small die at full clock.
- V parts only have the GPU budget in Performance mode. In Balanced their chip is 4-8 W.
