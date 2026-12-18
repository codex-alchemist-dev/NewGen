> **REJECTED (Francis, Dec 18, 11:03 UTC): every V2 proposal in this file is rejected for now.** Francis: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". No new rounds. A verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md). Only decisions Francis made himself still stand: nodes locked (04A, 06E, 14A-E, FOveros 2.0); ZAM M1 IGZO access cell; Kache sizes per family (card, Dec 17); 24 MB L3 per Compute Tile; X9 ZAM 2 TB (256 GB × 8); director cores Atom 1, X9 about 8; Elementalist on every Core Ultra part; Druid may shut off with no 3D work; every chip idles below 1 W; Tj ≤ 105 °C, −55 to 125 °C, 30-year life; micro steps 1–2 mV / 10 mA / 1 MHz; HWTD gates every feature; Darkmont renamed Arctic Wolf; the V1 family pages win over the generated SKU pages. Everything else below (defaults, ledgers, idle and battery figures, pitches) is rejected, kept for history only.

# Eventide families: idle ledger and the ≤0.1 W stretch (round 3, PROPOSED)

Status: PROPOSED. Round 3, Dec 17 2026; updated in round 3b with 2D Kanvas round 13 (PR 554) and ZAM round 4 (PR 552); round 3c adds Kache retention (PR 566, `caches/kache-kore/RETENTION.md`) and the LPNPU Sentinel (PR 567, `tiles/lpnpu/SENTINEL.md`); round 3d adds the HWTD root idle from Thread Director round 4 (PR 575); round 3e moves the Kache line to Kache RETENTION round 2 (PR 580) and itemises X9 at 85 °C; round 3f takes ZAM's ≤45 °C figures from ZAM round 6 (PR 584, corrected refresh basis, patrol scrub included); round 3g takes ZAM's 85 °C figures from ZAM round 7 (PR 621) and fixes X7's Kache to the decided 12 GB (it was counted at 16 GB). Docs only, product voice, no page plans. `idle_ledger.py` (same folder) prints every number here. Round 3h (Dec 18) adds the deep-idle column: Killer round 4, PSM round 4 and Klangkerne K23 bring every family under 20 mW at 40 °C. Round 3i (Dec 18) brings hot Xeon idle under 20 mW without the M1 cell (Cold Park). Round 3j (Dec 18) folds in ZAM M1, which **Francis adopted**: every family idles at 4.6–13.0 mW at 40 °C and 4.7–13.8 mW at 85 °C. **Round 3k (Dec 18) supersedes that range:** a V1 SKU-page audit found Atom's on-package LPDDR6X and Core i500's DRAM left out; with the DRAM line booked on every family, deep idle is 6.2–20.7 mW at 40 °C.

## How to read the tags

Every figure carries a tag: `[source · check]`.
- **Source** is the tile doc and round the figure comes from. `V1` means the V1 page. `this doc` means it is derived here.
- **Check** is one of:
  - **F**: decided by Francis.
  - **C**: the coordinator has ruled on or agreed this figure. The ruling is written in the source doc.
  - **U**: proposed in a tile doc, and no coordinator check is written down.
  - **A**: an assumption or estimate made in this doc. It needs an owner to replace it.

## Standing rules

- Druid shuts off with no 3D work (Francis, Dec 17): "druid does NOT have to stay awake… It can shut off when no 3d acceleration is needed." `[Francis ruling · F]`
- HWTD gates every block. Nothing is "envelope gated". `[Francis, Dec 17 · F]`
- Every chip idles below 1 W. `[Francis, Dec 16 · F]`
- Power-cutting memory is bad, so memory holds its data by default (Francis, quoted in Druid round 3). Every retention option below keeps the data somewhere on the chip or in ZAM. `[Druid r3 · F]`

## 1. Idle ledger, block by block, with wake-to-useful latency

Idle means a static desktop with the Display at 0 Hz, no 3D work, no camera, and no AI job beyond the always-on paths. Powers are at about 40 °C idle junction temperature unless a column says otherwise. The 40 °C point is an assumption `[this doc · A]`. The 85 °C column is the worst case that the tile docs use.

| Block (always-on part) | Idle now | Wake to useful | Source · check |
|---|---|---|---|
| **HWTD root director** (lockstep pair, about 0.85 mm² on 06E) | 0.08–0.23 mW at 40 °C, 0.11–0.26 mW at 85 °C. The fast-wake clock source dominates. About 0.04 mW if the root runs from the 32 kHz always-on clock between events (microsecond wake). | Always on. Leaf decision <100 ns; core wake 1–10 ns; tile power-cut <1 µs; cross-tile about 220 ns (V1 TD) | power: `TD r4 · U` (PR 575; replaces this doc's 1–10 mW estimate); latency: `V1 TD · V1` |
| **HWTD sensors** (Island Sense Mesh, current sense) | Part of each tile's cut residual (below). Current sense: 0.92 mA step on live rails, 1 µA step on gated and retention islands | Sensor to cut about 1.2 µs | `TD v2-notes · U` |
| **LP island** (Arctic Wolf (LPE, V1: Darkmont) and Lunar Eclipse clusters, all gated at idle) | Sub-µW per gated Arctic Wolf cluster | Power-gate <1 ns, then core wake 1–10 ns. Interrupts are coalesced by HWTD (Arctic Wolf X3) | `V1 · V1`; X3 `Arctic Wolf v2-notes · U` |
| **2D Kanvas, retained part** (command ring, damage table, scan-counter link) | 0.26 mW at 4K, 0.28 mW at 16K (round 12 had ≈5 mW). Line buffers are not retained; the first band refills from Kache. | Scalable cores rail-cut, wake <1 µs; rail recharge about 20 nJ | `2DKR r13 · U`. Needs the always-on micro-core on the 06E rail, the smallest form of Q5's split (open for Francis) |
| **Display tile, chip side** (timing core at 0 Hz) | Hot ≈0.5 mW; Deep ≈10 µW | Idle to first line: Hot ≈40 µs, Deep ≈115 µs. HWTD uses Hot for 2 s after input, then Deep | parking rule `Display D11 · C`; standby powers `Display D11 · U` (marked "to check") |
| **Panel, at 0 Hz** (outside the chip) | Static drive 0 W; keep-alive <1 mW full panel; TCON Hot ≈1.2 mW, Deep ≈40 µW | TCON Hot ≤10 µs, Deep ≤50 µs after link | `Display D1/D2/D14 · U` |
| **PSM** (CSME 2.0, EGP key vault, anti-rollback counters; V1 says CSME stays active in standby) | ≤15 mW | Retention to first attestation ≤2 ms | `PSM-2 · U` (on the PSM morning list to confirm) |
| **Killer S1** Wi-Fi radio + Bluetooth | ≤20 + ≤5 mW per chip (V1 tile idle <50 mW) | Wi-Fi: next beacon listen; not stated in the tile doc | `S1-2 · U` |
| **SONAR** (Wake on Wi-Fi presence, V1: runs on the LPNPU) | ≤5 mW S1 front end per chip. The LPNPU Doppler compute is about 0.3 µW at a 1 Hz scan (V1 booked <10 mW for it) | Approach to wake ≤200 ms | front end `S1-3 · U`; compute `LPNPU SENTINEL · U` |
| **LPNPU Sentinel** (event-driven: wake domain, 0.5 MB retention, 10 Hz heartbeat; 4 main cores gated) | About 22 µW typical, 60 µW hot (round 2 had <5 mW; round 1 <50 mW) | GNA, SONAR or HWTD event to a running Sentinel under 1 µs. Main cores: V1 wake <100 ms | `LPNPU SENTINEL · U` (its 20 µW wake domain is assumed); wake `V1` |
| **GNA** (wake-word path) | Whole block <1 mW (V1); wake-word path <100 µW proposed | DNN engine wakes on a wake-word hit; about 1.2 µs compute per 10 ms frame | `V1`; `GNA P3 · U` |
| **Klangkerne + SoRT** | ≤1.8 mW | Not stated in the SoRT docs | `SoRT r2 §5 · C` |
| **I/O**, four idle TB6 ports | ≤10 mW per port, ≤40 mW for four | Link wake ≤100 µs (display link budget) | `IO-1 · U`; wake `Display D6 · U` |
| **Cut tiles** (Druid, Elementalist, HNPU, BionzXR, MFX, IPU, compute tiles) | Residual about 1.0 mW per tile at 25–40 °C, 1.7 mW at 85 °C (Druid deep cut: sensors and isolation 1 mW, plus L2 retention) | Druid: warm cut 104 ns, deep cut 1.6 µs. Others are assumed to follow the Druid figures | Druid `Druid r3 · U`; other tiles `this doc · A` |
| **IPU** (camera closed) | V1 lists 0.3 W standby. Here it is counted as a cut tile (about 1 mW). | Camera start is sensor-bound (ms-class) | `V1` + `this doc · A`. Note: V1's 0.3 W alone would use 30% of the 1 W budget |
| **Kache hot tier** (SRAM on 04A) | Left at the 0.45 V park rail: 8.8 mW (12 GB) and 12 mW (16 GB) at 40 °C; 357 / 476 mW at 85 °C. HWTD ladder step 1 (option A, 0.30 V + back gate): 0.22 / 0.29 mW at 40 °C, 13 / 18 mW at 85 °C. Step 2 (A + B, 64 MB kept): 0.01 mW at 40 °C, 0.34 / 0.38 mW at 85 °C | Step 1 exit under 1 µs; a moved line costs IGZO latency (about 10–14 ns) once | `Kache RETENTION r2 · C` (ladder accepted by the coordinator; figures proposed, 04A-cell rate, replaces the Druid-rate line) |
| **Kache IGZO tiers** (06E 2T0C gain cell) | Refresh hold about 0.08 nW/MB at 25 °C and about 8 nW/MB at 85 °C. Microwatts even at 16 GB | Tier access about 10–14 ns | retention >10³ s `Kache README · F` (node decision); refresh energy 10 fJ/bit and 10 s at 85 °C `this doc · A` (retention above 85 °C is an open gate) |
| **ZAM** (Z6 retention bins + Z7 used-page refresh + periphery floor) | Base floor (5 mW/stack): Core 500 C3 / C9 10.6 mW; Core Ultra U3 11.3, U7 21.3, U9 31.3 mW; Xeon X7 35.0, X9 45.0 mW at ≤45 °C. At 85 °C: 11.3 / 12.5 / 22.5 / 32.5 / 40.1 / 50.1 mW. Rated floor (2.5 mW/stack): 5.6 / 6.3 / 11.3 / 16.3 / 20.0 / 25.0 mW. Stretch floor (0.81 mW/stack): 2.2 / 2.9 / 4.5 / 6.1 / 9.9 / 11.5 mW | External path wake ≤1.5 µs | `ZAM r3 §1.6 · C` (round 3 accepted by the coordinator); floors `ZAM r4 §4 · U`. **Round 6 (≤45 °C, corrected refresh basis, 24 h patrol scrub):** base floor C 9.9, U3 10.0, U7 19.8, U9 29.6, X7 30.1, X9 39.9 mW; stretch C 1.7, U3 1.8, U7 3.4, U9 5.0, X7 5.6, X9 7.3 mW `ZAM r6 · U`. **Round 7 (85 °C, hot scrub included):** base C 11.8, U3 13.7, U7 23.5, U9 33.4, X7 45.1, X9 55.1 mW; rated 7.0 / 8.9 / 13.9 / 19.0 / 30.7 / 35.9 mW; stretch 3.6 / 5.5 / 7.2 / 8.8 / 20.5 / 22.3 mW `ZAM r7 §3.2 · U`. These assume 06E-M keeps its 10× retention margin at 85 °C (DEC16 §5, pending). Without it, stretch is 21–162 mW. 85 °C is the worst-case line; ≤45 °C is typical. |
| Core i500 DDR6 / LPDDR6X (off-package), Atom and Atom Ultra LPDDR6X (**on-package**, V1) | ~~Self-refresh is device-side, on the board. It is not chip idle.~~ **Wrong for Atom, and not like for like anywhere: corrected in round 3k.** V1 solders Atom's LPDDR6X on the package, and every family now books its DRAM line | Controller wake ≤1.5 µs (ZAM P1 external path) | `ZAM r2 P1 · U`; V1 SKU pages |

### Ledger totals with today's tile figures

| Family (top part) | Idle at 40 °C | Idle at 85 °C | Biggest items |
|---|---|---|---|
| Core 500 (C9) | 112 mW | 465 mW | Kache 357 at 85 °C (park rail), I/O 40, Killer 25, PSM 15 |
| Core i500 (I9) | 102 mW | 453 mW | Kache 357 at 85 °C, I/O 40, Killer 25 |
| Core Ultra 500 (U7) | 124 mW | 481 mW | Kache 357 at 85 °C, I/O 40, Killer 25 |
| Core Ultra 500 (U9) | 134 mW | 491 mW | Kache 357 at 85 °C, I/O 40, ZAM 29.6 |
| Core Xeon 500 (X7) | 137 mW | 506 mW | Kache 357 at 85 °C, I/O 40, ZAM 30.1 |
| Core Xeon 500 (X9) | 184 mW | 672 mW | Kache 476 at 85 °C, Killer 50, ZAM 39.9, I/O 40 |
| Atom 500 (A9) | 63 mW | 66 mW | Killer 25, PSM 15 |
| Atom Ultra 500 (P9 DX) | 94 mW | 97 mW | Killer 50, PSM 15 |

`[this doc · A]`, built from the tagged rows above, with ZAM at the 5 mW/stack base floor. Assumptions: four TB6 ports on every laptop and Xeon part, and one port on Atom parts (the I/O notes give no Atom port count). SONAR is counted once per Killer chip.

**Read:** every family is below the 1 W rule even with Kache left at the 0.45 V park rail, which no HWTD ladder step uses. X9 at 85 °C is the closest at 672 mW, and 476 mW of that is Kache. The accepted ladder (step 1) takes X9 to about 210 mW at 85 °C on these unshrunk lines.

## 2. Stretch target: ≤0.1 W at Display 0 Hz (PROPOSED)

The target is ≤0.1 W of chip idle on every family, with the panel at 0 Hz, while every V1 always-on feature stays on: CSME active, Wake on Wi-Fi, SONAR, wake-on-voice and presence. Nothing in the stretch changes a block's purpose.

### Blocks that must shrink

| Block | Now → stretch | How | Wake cost of the stretch | Check |
|---|---|---|---|---|
| I/O ports | 40 → ≤1 mW | Ports with nothing plugged in are fully cut, and plug detect stays on the PSM wake line. Ports with a device attached park at ≤10 mW each. | Plug-in to link-up is link-training class (ms), as on today's USB4. Attached ports keep ≤100 µs. | `this doc · A` |
| Killer S1 | 25 → ≤8 mW per chip | Wi-Fi Target Wake Time (a real Wi-Fi 6/7 feature) with a long service interval that HWTD sets. BLE sniff for Bluetooth. | Wake on Wi-Fi waits for the next TWT slot. HWTD picks the interval (for example 100–500 ms) from the AFFINITY instruction. | `this doc · A` |
| SONAR (S1 front end) | 5 → ≤4 mW per chip | Extends the LPNPU round 1 duty-cycled presence scan (1 Hz, up to 10 Hz within 1 s of movement): HWTD holds the low rate while the presence state is stable. The compute side is already about 0.3 µW (Sentinel doc). The approach-to-wake time stays ≤200 ms. | None at the ≤200 ms target. | scan rates `LPNPU r1 · U`; front-end power `this doc · A` (needs a radio power model) |
| PSM | 15 → ≤6 mW | CSME stays active, as V1 says, but runs from the 06E 0.2 V floor at a slow clock. Dynamic energy scales by about (0.2/0.45)² ≈ 0.2×. | Attestation stays ≤2 ms. | `this doc · A` |
| Kache hot tier | 357–476 mW (85 °C, park rail) → step 1: 13–18 mW → step 2: 0.34–0.38 mW | Kache RETENTION ladder: step 1 is option A (0.30 V rail + reverse back gate) at idle start; step 2 (A + B) keeps 64 MB and moves the rest to IGZO once idle passes the break-even (about 1.8 s at 85 °C, about 108 s at 40 °C). The data stays in Kache. | A moved line costs IGZO latency (about 10–14 ns) once. | `Kache RETENTION r2 · C` (ladder) |
| Cut-tile residual | 1.0 → 0.2 mW per tile | Deep cut (PLL off). Sensors on cut tiles fall to a slow thermal and ageing poll. | Wake 1.6 µs (deep cut) instead of 104 ns. HWTD keeps warm cut where a wake is near. | `this doc · A` |
| Display timing core | 0.5 → 0.01 mW | Deep after 2 s, per D11's policy. | First line ≈115 µs instead of ≈40 µs. | `Display D11 · C` (policy) / `U` (power) |
| GNA | 1 → 0.1 mW | Wake-word path only (P3). | None. | `GNA P3 · U` |
| ZAM periphery floor | 5 → 0.81 mW per stack | ZAM round 4's stretch floor (rated 2.5 mW). With round 6's corrected refresh basis and patrol scrub, X9's 2 TB idles at about 7.3 mW at ≤45 °C. | None; wake stays ≤1.5 µs. | `ZAM r4 · U` |

Blocks that stay as they are: LPNPU Sentinel (about 22 µW, already shrunk in the Sentinel doc), Klangkerne + SoRT (≤1.8 mW), HWTD root (0.08–0.26 mW, TD r4), 2D Kanvas retained part (0.26 mW, already shrunk in round 13).

### Stretch totals

| Family (top part) | Stretch at 40 °C | Stretch at 85 °C | At 85 °C on the rated ZAM floor (2.5 mW/stack) | Meets ≤0.1 W? |
|---|---|---|---|---|
| Core 500 (C9) | 24 mW | 26 mW | 30 mW | yes |
| Core i500 (I9) | 19 mW | 20 mW | 20 mW (no ZAM) | yes |
| Core Ultra 500 (U7) | 26 mW | 30 mW | 37 mW | yes |
| Core Ultra 500 (U9) | 28 mW | 32 mW | 42 mW | yes |
| Core Xeon 500 (X7) | 29 mW | 44 mW | 54 mW | yes |
| Core Xeon 500 (X9) | 43 mW | 59 mW | 72 mW | yes, with 41 mW to spare |
| Atom 500 (A9) | 22 mW | 22 mW | 22 mW (no ZAM) | yes |
| Atom Ultra 500 (P9 DX) | 34 mW | 35 mW | 35 mW (no ZAM) | yes |

`[this doc · A]`

**Read:**
- With ZAM's stretch floor (0.81 mW/stack, ZAM r4) and the 0.26 mW 2D Kanvas retained part (2DKR r13), every family clears ≤0.1 W with room, even at 85 °C. X9 is the tightest at 59 mW at 85 °C with ZAM round 7 (round 3d: Kache retention A + B, the LPNPU Sentinel at about 22–60 µW, and the HWTD root at 0.11–0.26 mW from TD r4).
- On the rated ZAM floor (2.5 mW/stack), X9 is about 72 mW at 85 °C and still clears.
- The largest items left are the Killer S1 radios (8 mW per chip), PSM (6 mW) and the SONAR front end (4 mW per chip), all radio or security domains. Two Killer chips make X9 and Atom Ultra DX the heaviest on radios. The LPNPU is now a rounding error: about 22 µW.
- Round 3's first version had X9 at 91–98 mW. Five tile rounds since then (2D Kanvas r13, ZAM r4, Kache retention, LPNPU Sentinel, Thread Director r4) bring it to about 59 mW at 85 °C with ZAM round 7's hot figures, roughly 40 mW lower.

### Round 3h: deep idle under 20 mW, radios and security included (PROPOSED)

The review asked for idle under 20 mW with the radios and security still on. Three tile rounds already pushed exactly those blocks, and this round folds them in. Every V1 always-on behaviour stays: Wi-Fi connected with wake on Wi-Fi, Bluetooth, SONAR presence, wake on voice, and CSME reachable.

| Block | Stretch (above) | **Deep idle** | Source |
|---|---|---|---|
| Killer S1 chip 1 (Wi-Fi TWT + BLE + SONAR) | 8 + 4 mW | **≤1.5 mW** (1.3 present, 0.5 absent) | Killer round 4 §2 `[U]` |
| Killer S1 chip 2 (two-chip parts) | 8 + 4 mW | **0**: HWTD power-cuts it, back in 10–50 ms | Killer round 4 §2.1 `[U]` |
| SONAR | 4 mW per chip | **≤0.3 mW, inside chip 1**: a DSP pre-filter wakes the LPNPU only on Doppler energy | Killer round 4 §2.4 `[U]` |
| PSM (CSME, vault, counters) | 6 mW | **≤0.5 mW**: CSME domain up and reachable in ≤200 µs, vault in retention | PSM round 4 §3 `[U]` |
| Klangkerne idle | 1.8 mW | **≈0.2 mW** (K23 core-grain cut) | Klangkerne summary `[U]` |
| Everything else | as stretch | unchanged | above |

| Family (top part) | **Deep, 40 °C** | Deep, 85 °C | 85 °C with ZAM M1 (option) | 40 °C, user absent |
|---|---|---|---|---|
| Core 500 (C9) | **6.3 mW** | 8.6 | 6.6 | 5.3 |
| Core i500 (I9) | **4.6 mW** | 5.0 | 5.0 | 3.6 |
| Core Ultra 500 (U7) | **8.6 mW** | 12.8 | 8.9 | 7.6 |
| Core Ultra 500 (U9) | **10.2 mW** | 14.4 | 10.6 | 9.2 |
| Core Xeon 500 (X7) | **11.2 mW** | 26.5 | 11.0 | 10.2 |
| Core Xeon 500 (X9) | **13.7 mW** | 29.2 | 13.8 | 12.7 |
| Atom 500 (A9) | **4.6 mW** | 4.7 | 4.7 | 3.6 |
| Atom Ultra 500 (P9 DX) | **4.8 mW** | 4.9 | 4.9 | 3.8 |

`[this doc · A, built from tagged tile figures; idle_ledger.py round 3h]`

**Read:**
- **Every family idles under 20 mW at 40 °C**, radios and security included: 4.6 mW (Atom 500, Core i500) to 13.7 mW (X9).
- **At 85 °C, X7 and X9 do not make 20 mW** (26.5 and 29.2 mW). What is left is ZAM refresh in a hot room: 20.5 and 22.3 mW, which holds only if 06E-M keeps its 10× margin. ZAM round 8's M1 (an IGZO access cell, OCTRAM-style) brings both to about 11–14 mW. **Francis adopted M1 (Dec 18): see round 3j.**
- X9 at 40 °C, itemised: ZAM 7.3, cut tiles 2.6, Killer 1.5, I/O 1.0, PSM 0.5, 2D Kanvas retained 0.26, HWTD root 0.23, Klangkerne 0.2, GNA 0.1, LPNPU Sentinel 0.02, Kache 0.01, Display 0.01. ZAM is now half of it.
- **Figures to reconcile.** The stretch table above (19–43 mW) is the round 3g basis and is kept for history. Deep idle is the current hub figure. Pitch 4 in new-pages ("Chip side, static page", X9 about 12–46 mW) sums four blocks only: display path, 2D Kanvas, ZAM on its rated or stretch floor, and HWTD. That is why it reads close to, but not equal to, the full ledger. It now points here.

### Round 3m: no GNA on Core i500 (Dec 18)

The V1 family pages give Core i500 no GNA, and the GNA thread confirmed it. The round 3k–3l default (GNA tile hosts the i500 sensor hub and SONAR check) is dropped.

- **New always-on home (proposed, DEFAULTS rows 11 and 17):**
  - An always-on microcontroller on the IO tile hosts the sensor hub. The sensors already land on the IO tile over I3C or SPI (IO notes, option B), and the IO tile is powered on every family.
  - SONAR's check runs DSP-only on the Killer S1 pre-filter, already inside its 0.5–1.5 mW chip-1 figure.
  - A confirmed event wakes a Compute Tile core through the HWTD root director. The director stays a scheduler and only routes the wake.
- **Idle:** the 0.1 mW GNA line leaves i500 and an IO-tile microcontroller line of about 0.05 mW (`A`) comes in. Chip without memory is 4.56 mW at 40 °C (4.6 rounded, unchanged) and 4.92 mW at 85 °C. With 32 GB of DDR6 the total stays about 197 mW at 40 °C. `[this doc · A; idle_ledger.py round 3m]`
- **Alternatives:** HWTD director cores (mixes scheduling with sensor work), the PSM tile (security domain), or a small always-on island (new area on a tier built without one).

### Round 3l: the V1 family pages win over the SKU pages (Dec 18)

Francis ruled that the V1 SKU pages were generated and partly miss the intent, so where they conflict, the V1 family pages and hub text win. Round 3k took its facts from the SKU pages; this round re-checks each one against the six family pages (`Intel/Eventide/Family/*`) and the hub's family cards.

**V1 facts, from the family pages and hub cards:**

| Family | Memory | Kache Kore | NPUs | LP Island | Cores |
|---|---|---|---|---|---|
| Atom 500 | "LPDDR6X primary memory — no ZAM, no DDR6", 8–24 GB (hub) | none ("no Kache Kore") | LPNPU 88, "the phone tier's sole NPU"; no HNPU | yes | 0–2 UHE + 6–8 LPE |
| Atom Ultra 500 | LPDDR6X, "higher capacity than Atom 500", 12–28 GB (hub) | none | LPNPU 88; no HNPU | yes | 2 UHE + 5–8 LPE; **P7 = 7 cores (2 UHE + 5 LPE)**; HF suffix = 9-core 3 + 6 foldable (Atom Ultra 9 only) |
| Core 500 | ZAM, on package, fanless | not on the family page; Francis card Dec 17: 2–12 GB | LPNPU 88; HNPU "low-power configuration" (no TOPS figure) | LP Island only | UHE + LPE |
| Core i500 | **"Conventional DDR6 — no Z-Angle Memory"** | not on the family page; Francis card Dec 17: 4–12 GB | **none: "HNPU and LPNPU both disabled"** | **no** | UHP + DP, no SPE |
| Core Ultra 500 | "Z-Angle Memory + optional DDR6 expansion" | Kache bLLC (hub); Francis 8–12 GB | **HNPU up to 256 TOPS + LPNPU (88, hub LPNPU section)** | full | UHP + limited SPE + UHE + LPE |
| Core Xeon 500 | ZAM (+ DDR6, hub memory section) | Kache Kore (family page); Francis 12 / 16 GB | **HNPU 256 + LPNPU 88** | full | up to 4 Compute Tiles, 288+ SPE |

**What changes from round 3k:**
- **LPNPU is 88 TOPS on every family that has one** (Core Ultra was 20 / 24 / 28 / 32 from the SKU pages). The idle ledger books the LPNPU Sentinel at 22 µW, which does not depend on TOPS, so no idle figure moves.
- **HNPU follows the family text:** Core Ultra "up to 256 TOPS", Xeon 256, Core 500 "low-power configuration". The SKU-page figures (U3 65, U7 192, U9 173; X7 224; Core 500 16–36) are dropped. HNPU is cut at idle, so no idle figure moves.
- **Atom Ultra P7 is 7 cores (2 UHE + 5 LPE).** Battery and idle use the P9 DX, so nothing moves.
- **Atom memory is 8–24 GB (Atom 500) and 12–28 GB (Atom Ultra).** The SKU pages' 8–48 and 12–56 GB are dropped. The ledger already used 24 and 28 GB. The family pages do not say where the LPDDR6X sits; the ledger keeps it on the package (phone package-on-package, `A`), and the figure is the same either way.
- **Core i500 memory is DDR6, not LPDDR6X.** Round 3k booked a 32 GB LPDDR6X laptop from the SKU pages' "DDR6 / LPDDR6X". The family page says conventional DDR6, so the memory line is re-booked as DDR6 (below).
- **Kache stays on Core 500 and i500.** The family pages do not list it, but the sizes are Francis's own card (Dec 17), not SKU-page figures.
- **Core i500 always-on home (DEFAULTS row 17):** the family page lists no GNA either, and disables both NPUs. Superseded by round 3m: i500 has no GNA, so the sensor hub moves to an IO-tile microcontroller.

**DDR6 memory line (Core i500).** DDR6 has no public datasheet, so DDR5 is the anchor.
- **85 °C bound:** Micron 16 Gb DDR5 die rev D datasheet (Rev F, 04/2024), self-refresh 0–85 °C maxima, x8: IDD6N 112 mA × 1.1 V + IPP6N 15 mA × 1.8 V + IDDQ6N 50 mA × 1.1 V = 205 mW per 2 GB die, about 103 mW/GB `[datasheet max]`.
- **40 °C typical:** measured DDR5 SO-DIMM suspend deltas (Framework community, s2idle): 8 GB stick 46 mW, 48 GB stick 449 mW, 32 GB stick about 90 mW, so 3–9 mW/GB, battery side. Central figure 6 mW/GB `A`. No partial-array credit is taken.

| Family (top part) | Chip without memory, 40 °C | Memory, 40 °C | **Total, 40 °C** | **Total, 85 °C** | Memory type |
|---|---|---|---|---|---|
| Core i500 (I9 laptop, 32 GB) | 4.6 | 192 (96–288) | **~197 mW** | **~3.3 W (datasheet bound)** | DDR6, board |

Every other row of the round 3k like-for-like table stands (Core 500 6.2, U7 8.5, U9 10.1, X7 10.5, X9 13.0, A9 18.3, P9 DX 19.7 mW at 40 °C). `[this doc · A; idle_ledger.py round 3l]`

**Read:**
- **Core i500 is the one family that moves, and it moves a lot.** Conventional DDR6 has no LPDDR-class low-power self-refresh, so 32 GB costs about 0.2 W at room temperature, ten times the Atom line. The 85 °C figure is the datasheet worst case, about 3.3 W; real hot DIMMs sit well below it, but no measured figure was found.
- This matches the family page's own framing ("Classic Intel performance tier … without the efficiency architecture"). No V2 memory change is proposed for i500.
- The other seven rows do not move: every round 3k change from the SKU pages that the family pages reverse (LPNPU TOPS, HNPU TOPS, P7 cores, Atom capacity range) sits outside the idle sums.

### Round 3k: V1 SKU-page audit, DRAM booked on every family (Dec 18; superseded where the family pages differ, see round 3l)

Francis rejected the earlier pitches because several assumed Atom parts use ZAM. This round re-checks every family assumption against all 96 V1 SKU pages (`Intel/Eventide/SKU/*`).

**V1 facts, from the SKU pages** (Francis, Dec 18: the family pages win where these differ; see round 3l):

| Family | Memory | Kache Kore | NPUs | LP Island |
|---|---|---|---|---|
| Atom 500 (A3–A9) | "LPDDR6X (on-package, soldered) — no ZAM, no Kache Kore on this line", 8–48 GB | none | LPNPU 88 | yes |
| Atom Ultra 500 (P3–P9) | same, 12–56 GB | none | LPNPU 88 | yes |
| Core 500 (C3–C9) | ZAM 32–72 GB | 0.5–3 GB (V1; Francis 2–12) | HNPU 16–36, LPNPU 88 | yes |
| Core i500 (I3–I9) | "DDR6 / LPDDR6X (conventional, off-package) — no ZAM on this line", up to 256 GB | 1–4 GB (V1; Francis 4–12) | **none** ("Integrated NPU: None"); GNA only | **no** (Compute Tile only) |
| Core Ultra 500 (U3–U9) | ZAM 64–512 GB | 2–4 GB (V1; Francis 8–12) | HNPU 65–192, **LPNPU 20 / 24 / 28 / 32** | yes |
| Core Xeon 500 (X7, X9) | ZAM 1–2 TB | 3–4 GB (V1; Francis 12 / 16) | HNPU 224 / 256, LPNPU 88 | yes |

**What was wrong here:**
- Rounds 3–3j left Atom's LPDDR6X out of idle as "on the board". V1 puts it on the package.
- Core i500's DRAM was left out too, while ZAM was counted on the other families. So the 4.6 mW Atom and i500 figures were not like for like.
- ZAM sets the memory line only on the ZAM families (Core 500, Core Ultra, Xeon), not on every family.
- The ledger's `lpnpu` flags were already right (i500 none). The ZAM and Kache flags were already zero on Atom and Atom Ultra.

**Memory line for LPDDR6X.** Anchor: Micron LPDDR5 self-refresh, IDD6 (ZAM round 4 §1). Per GB: 0.31 mW flat floor on every die. Refresh is 0.46 mW at 25 °C, 0.92 at 45 °C, and 9.7 at 85 °C (the datasheet maximum). Commodity partial-array self-refresh keeps refresh on the 8 GB idle footprint only (`A`). Sizes are the smallest top-part configuration: A9 24 GB and P9 DX 28 GB (V1), and an i500 laptop with 32 GB of LPDDR6X (`A`; V1 allows DDR6 or LPDDR6X). A desktop i500 on DDR6 DIMMs is wall-powered and not modelled.

**Like for like, deep idle with the DRAM line booked:**

| Family (top part) | Chip without memory, 40 °C | Memory, 40 °C | **Total, 40 °C** | **Total, 85 °C** | Memory type |
|---|---|---|---|---|---|
| Core 500 (C9) | 4.6 | 1.6 | **6.2 mW** | **6.6 mW** | ZAM, on package |
| Core i500 (I9) | 4.6 | 16.1 | **20.7 mW** | **92.5 mW** | LPDDR6X, board (laptop) |
| Core Ultra 500 (U7) | 5.2 | 3.3 | **8.5 mW** | **8.9 mW** | ZAM |
| Core Ultra 500 (U9) | 5.2 | 4.9 | **10.1 mW** | **10.6 mW** | ZAM |
| Core Xeon 500 (X7) | 5.6 | 4.9 | **10.5 mW** | **11.0 mW** | ZAM |
| Core Xeon 500 (X9) | 6.4 | 6.6 | **13.0 mW** | **13.8 mW** | ZAM |
| Atom 500 (A9) | 4.6 | 13.6 | **18.3 mW** | **89.7 mW** | LPDDR6X, on package |
| Atom Ultra 500 (P9 DX) | 4.8 | 14.9 | **19.7 mW** | **91.2 mW** | LPDDR6X, on package |

`[this doc · A; idle_ledger.py round 3k]`. Without partial-array self-refresh (whole array refreshed), the LPDDR6X lines at 40 °C are 26.0 / 30.3 / 34.7 mW.

**Read:**
- **With the DRAM line booked, every family idles at 6.2–20.7 mW at 40 °C.** The ZAM families are lowest, because ZAM's IGZO cell (M1) turns refresh into a guard band. Commodity LPDDR6X refresh grows steeply with heat, so Atom, Atom Ultra and i500 reach about 90 mW at 85 °C. That is still far inside Francis's 1 W rule.
- This is V1 memory, unchanged. No V2 memory change is proposed for Atom or i500 in this round.
- **Core i500 has no LP Island (V1), so the always-on functions need a home.** ~~Working default (proposed, DEFAULTS row 17): the GNA tile on 14A-E hosts the sensor hub and the SONAR check, with the Killer DSP pre-filter in front; HWTD's root director stays where it is. The chip-side figure above already counts GNA, Killer, PSM and HWTD, and no LP Island.~~ Superseded by round 3m: no GNA on i500; IO-tile microcontroller hosts the sensor hub.

### Round 3j: ZAM M1 adopted (Francis, Dec 18)

Francis adopted ZAM round 8's M1: the 06E-M cell transistor is built on 06E's IGZO device, OCTRAM-style (a vertical IGZO FET over the storage capacitor). Refresh shrinks to a guard-band term of about 0.6 µW/GB, so ZAM idle becomes its floor plus scrub and is nearly flat with temperature (ZAM round 8 §4 `[F decision; figures U]`). The ZAM lines are ZAM's IGZO-cell figures (ZAM round 8 table at 85 °C; ZAM PR 715 at ≤45 °C). X9's ZAM holds about 6.9 mW up to 95–105 °C. The fallback column keeps the silicon-cell figures (round 3h).

| Family (top part) | **Deep, 40 °C** | **Deep, 85 °C** | 40 °C, user absent | ZAM line, ≤45 / 85 °C | Fallback, silicon cell: 40 / 85 °C |
|---|---|---|---|---|---|
| Core 500 (C9) | **6.2 mW** | **6.6 mW** | 5.2 | 1.6 / 1.6 | 6.3 / 8.6 |
| Core i500 (I9) | **4.6 mW** | **5.0 mW** | 3.6 | no ZAM | 4.6 / 5.0 |
| Core Ultra 500 (U7) | **8.5 mW** | **8.9 mW** | 7.5 | 3.3 / 3.3 | 8.6 / 12.8 |
| Core Ultra 500 (U9) | **10.1 mW** | **10.6 mW** | 9.1 | 4.9 / 5.0 | 10.2 / 14.4 |
| Core Xeon 500 (X7) | **10.5 mW** | **11.0 mW** | 9.5 | 4.9 / 5.0 | 11.2 / 26.5 |
| Core Xeon 500 (X9) | **13.0 mW** | **13.8 mW** | 12.0 | 6.6 / 6.9 | 13.7 / 29.2 |
| Atom 500 (A9) | **4.6 mW** | **4.7 mW** | 3.6 | no ZAM | 4.6 / 4.7 |
| Atom Ultra 500 (P9 DX) | **4.8 mW** | **4.9 mW** | 3.8 | no ZAM | 4.8 / 4.9 |

`[this doc · A; idle_ledger.py round 3j]`

**Read:**
- **Every family now idles under 14 mW from 40 °C to 85 °C**, radios and security included. Hot X9 goes from 29.2 to 13.8 mW; hot X7 from 26.5 to 11.0 mW.
- The 85 °C line no longer waits on 06E-M's 10× margin. The one gate left is storage-capacitor leakage at 85–105 °C (ZAM round 8 §4).
- **Cold Park (round 3i) is not used.** With refresh gone it would save under 0.05 mW. It stays on file only as the fallback if the capacitor-leakage gate misses.
- Battery hours do not move: the U7 base drops 0.1 mW (ACTIVE-LEDGER round 4j).

### Round 3i: hot Xeon idle without the M1 cell (PROPOSED; superseded by round 3j, kept as fallback)

At 85 °C the ZAM line is refresh on the idle footprint plus the periphery floor and scrub (ZAM round 7 §3.2). The idle footprint is 8 GB on Core 500, 16 GB on Core Ultra and 64 GB on Xeon (ZAM round 5 §1.4). On X9 that is refresh 15.5 + floor 6.5 + scrub 0.35 = 22.3 mW. The review asked for routes that leave the 06E-M cell as it is.

| Route | What it does | Credit taken |
|---|---|---|
| **T1. Temperature-tracked refresh** | Refresh period set per bank from its retention bin, re-set as temperature moves | **None extra.** Z6 already does this (4× at 85–105 °C, RAIDR-class bins). Counting it again would double-count |
| **T2. Cold Park compression** | Above about 70 °C, and once idle passes break-even, HWTD has the ZAM base die compress idle-cold pages with the round 11 compress-then-encrypt engine. Fewer pages hold data, so fewer pages need refresh (Z7) | Ratio **2×** (`A`; zram/LZ4 class is 2–3×). Display, 2D Kanvas and OS-hot pages are excluded, so the keypress path is unchanged |
| **T3. Kache IGZO park** | Up to 8 GB of the compressed footprint moves into Kache's 06E IGZO tier: a gain cell with retention above 10³ s, holding at about 8.4 nW/MB at 85 °C | 8 GB (`A`: Kache is at ladder step 2, with 64 MB kept, so its IGZO tier has room) |
| T4. Empty-stack cut (bound only) | Consolidate the footprint into one stack, and cut the stacks that hold no data | **Not taken.** Francis: power-cutting memory is bad. Shown only as a bound |

| Family (85 °C, deep idle) | Round 3h | **T2 + T3 (Cold Park)** | + T4 bound | ZAM line | Break-even |
|---|---|---|---|---|---|
| Core 500 (C9) | 8.6 mW | **6.7 mW** | 5.9 | 3.6 → 1.7 | 42 s |
| Core Ultra 500 (U7) | 12.8 mW | **9.0 mW** | 9.0 | 7.2 → 3.4 | 42 s |
| Core Ultra 500 (U9) | 14.4 mW | **10.6 mW** | 9.8 | 8.8 → 5.0 | 42 s |
| Core Xeon 500 (X7) | 26.5 mW | **16.9 mW** | 14.5 | 20.5 → 10.9 | 66 s |
| Core Xeon 500 (X9) | 29.2 mW | **19.6 mW** | 13.9 | 22.3 → 12.7 | 66 s |

`[this doc · A; idle_ledger.py round 3i]`. Break-even counts reading and writing the footprint once at 0.57 pJ/bit, plus 0.1 pJ/bit for the engine (`A`).

**Read:**
- **Best figure without M1: X9 19.6 mW at 85 °C**, under 20 mW with every V1 always-on feature kept. X7 is 16.9 mW. With M1, X9 is 13.8 mW.
- **It rests on the compression ratio.** X9 is 22.2 mW at 1.5×, 19.6 at 2×, 18.0 at 2.5× and 17.0 at 3×. Below about 1.9×, X9 misses 20 mW.
- **The cost is on wake.** A parked page decompresses on first touch, which takes microseconds a page in the base die (`A`). Pages on the keypress-to-photon path are never parked. Cold Park runs only when hot, so at 40 °C nothing changes.
- **ZAM owns T2.** It reuses ZAM round 11's engine, and the ZAM thread should confirm the ratio and engine energy.

### X9 at 85 °C, itemised (round 3e)

The stretch totals above assume Kache at ladder step 2 (A + B). At ≤45 °C the same X9 stretch is 43.3 mW, with ZAM at round 6's 7.3 mW. If 06E-M lost its 10× margin at 85 °C, ZAM would be 162 mW and X9 would come to about 198 mW at step 2. That would miss the ≤0.1 W stretch, but it stays far inside the 1 W rule. During the first ~1.8 s of an idle at 85 °C, Kache sits at step 1 (A).

| Part | Stretch, Kache step 2 | Stretch, Kache step 1 (first ~1.8 s) | Source · check |
|---|---|---|---|
| ZAM, 8 stacks (stretch floor + 85 °C refresh + hot scrub, ZAM round 7 §3.2) | 22.3 | 22.3 | `ZAM r7 · U` (assumes 06E-M keeps its 10× margin at 85 °C; without it, 162 mW) |
| Killer S1 ×2 (Wi-Fi TWT + BLE) | 16.0 | 16.0 | `this doc · A` |
| SONAR front end ×2 | 8.0 | 8.0 | `this doc · A` |
| PSM (CSME at the 0.2 V floor) | 6.0 | 6.0 | `this doc · A` |
| Cut-tile residuals, 13 tiles × 0.2 | 2.6 | 2.6 | `this doc · A` (Druid r3 basis) |
| Klangkerne + SoRT | 1.8 | 1.8 | `SoRT r2 · C` |
| I/O, ports unplugged | 1.0 | 1.0 | `this doc · A` |
| **Kache hot tier** | **0.38** | **18.0** | `Kache RETENTION r2 · C` |
| 2D Kanvas retained part | 0.26 | 0.26 | `2DKR r13 · U` |
| HWTD root | 0.26 | 0.26 | `TD r4 · U` |
| GNA wake-word path | 0.10 | 0.10 | `GNA P3 · U` |
| LPNPU Sentinel | 0.06 | 0.06 | `LPNPU SENTINEL · U` |
| Display timing core (Deep) | 0.01 | 0.01 | `Display D11 · U` |
| **Total** | **58.8 mW** | **76.4 mW** | |

**Reconciling the ~220 mW figure.** The 223 mW in Kache RETENTION §4 is a different sum, not a different Kache state. It puts Kache at step 2 (0.38 mW, the same as the 53 mW column), but keeps every other block at the *unshrunk* round 3 "now" values: I/O 40, Killer 50, SONAR 30, PSM 15, LPNPU 5, ZAM 50.1 at the base floor, and HWTD at the old 3 mW estimate. The ~170 mW gap is all non-Kache. In order: I/O 39, Killer 34, SONAR 22, ZAM 32.8 (base → stretch floor at 85 °C, ZAM r7), PSM 9, plus cut-tile residuals, LPNPU and HWTD.

- Ledger "now" at 85 °C, with Kache at each state: park rail 672 mW, step 1 about 214 mW, step 2 about 197 mW.
- Stretch at 85 °C: step 1 about 76 mW, step 2 about 59 mW. Both clear ≤0.1 W. Kache never needs a full power-cut: the data stays in Kache SRAM or IGZO at every step.

## 3. Retention options (µW and µs), per MB

| Option | Hold power per MB | Wake / restore per MB | Energy to restore per MB | Break-even vs option 1 | Check |
|---|---|---|---|---|---|
| **1. SRAM retention** (drowsy, 0.45 V park rail; Druid L2 rate. Kache uses its own 04A-cell rate from RETENTION r2, which is higher) | 0.62 µW at 25 °C, 1.81 µW at 40 °C, 43.8 µW at 85 °C (doubles every ~9.8 °C) | a few cycles | none | — | scaled from Druid r3 (16 MB L2: 0.01 mW at 25 °C, 0.7 mW at 85 °C) `U` |
| **2. Move to the IGZO tier, then cut the SRAM** (Kache only; data stays on-chip) | about 0.08 nW at 25 °C, about 8 nW at 85 °C (IGZO refresh) | about 1 µs at 1 TB/s, or 10–14 ns per line on a demand hit | 3.4 µJ at 0.4 pJ/bit | 5.4 s at 25 °C, 1.9 s at 40 °C, 77 ms at 85 °C | 0.4 pJ/bit Kache access: coordinator figure used in SoRT `C`; refresh `A` |
| **3. Power-cut, restore from ZAM** (clean lines only; ZAM already holds them) | 0 (isolation residual only) | ZAM wake ≤1.5 µs + about 1 µs at 1 TB/s | 10.1 µJ at 1.2 pJ/bit (decided); 4.8 µJ at 0.57 pJ/bit (rated) | decided: 16 s at 25 °C, 5.6 s at 40 °C, 230 ms at 85 °C. Rated: 7.7 s / 2.6 s / 109 ms | 1.2 pJ/bit `F`; 0.57 `ZAM r2 · U` |
| **4. NV flops for state** (GPU Blink, Druid D-round 1) | 0 | about 5 ns restore for about 2 Mbit | 0.1 pJ/bit (0.20 µJ per 2 Mbit save) | state only, not bulk data | `Druid r3 · U` |
| **ZAM itself** (Z6 + Z7) | 5 mW/stack floor + 0.63 mW/GB used (at 640 ms) | ≤1.5 µs external path | — | — | `ZAM r3 · U` |

**Read:**
- Option 1 wins any idle shorter than the break-even. Option 2 wins longer idles and keeps the data in Kache, so it respects Francis's "no power-cutting memory" rule. Option 3 drops only clean lines that ZAM already holds.
- Option 3 matches Druid's own L2 break-even (0.24 s hot, 18 s at 25 °C, Druid r3) to within rounding, which cross-checks the per-MB rate.
- HWTD picks between options from the measured temperature and the LPNPU idle-time prediction. That is the same break-even rule as TD v2-notes (t_be = E_cycle / P_saved).

## 4. V1 conflicts found in this round (not resolved)

1. **Core i500 and SONAR.** V1 SKU pages (and the hub) list Wake on Wi-Fi (SONAR) on every family, and V1 says "SONAR processing runs on the LPNPU". V1 Core i500 has its LPNPU disabled. Either SONAR runs elsewhere on i500, or i500 drops it. Working default (round 3m): DSP-only on the Killer S1. Open for Francis. In the ledger, i500 counts only the S1 front end (≤5 mW).
2. **IPU standby 0.3 W (V1).** HWTD cuts the IPU when the camera is closed, so this ledger counts about 1 mW. V1's 0.3 W figure stays as V1 wording for camera-armed standby.

## 5. Open items

1. HWTD root director idle power: answered by Thread Director round 4 (0.08–0.26 mW). It no longer moves any family's total by more than a quarter of a milliwatt.
2. Which ZAM floor the hub uses: stretch 0.81 mW/stack or rated 2.5 mW/stack (ZAM round 4, question 4).
3. Kache hot-tier share of capacity (1/3.5 assumed) and 04A SRAM retention leakage. The per-MB rate here is the Druid L2 rate.
4. IGZO retention above 85 °C (Kache README open gate).
5. Q5: 2D Kanvas always-on core on 06E (Francis).
6. A SONAR radio front-end power model at a variable chirp rate (the compute side is settled at about 0.3 µW).
7. Kache retention: answered by `caches/kache-kore/RETENTION.md` (round 1, proposed). Its HWTD ladder awaits the coordinator and Francis.
8. For Francis (via the coordinator): the family names (V1 names kept for now) and the two V1 conflicts in section 4.

## 6. V1 restored (Dec 18 audit)

Restored from the V1 audit (Dec 18, [V1-AUDIT.md](V1-AUDIT.md) §5); coordinator-approved. V1 facts, not proposals.

- **5G modem (audit M1).** V1 has "an integrated 5G modem" on the Killer × OPPO SignalBoost S1 (hub L1370), covering "5G Sub-6 + mmWave · 4G LTE · VoLTE" (hub L1386). The SKU pages list cellular on Atom, Atom Ultra, Core 500, Core Ultra and Xeon, and "Not present" on Core i500.
  - It is now booked as an idle line on every family except i500.
  - V1 gives no modem power figure, so the line's value is **open** and belongs to the Killer S1 thread. The totals above leave it out, so every non-i500 idle total reads "+ modem".
- **Core i500 always-on (audit M6).** The V1 path is restored: SmartSound and Wake-on-Voice on the 14A-E tiles (hub L116), plus the family page's "No Low Power Island — classic always-on design".
  - The round 3m IO-tile microcontroller is withdrawn.
  - Its 0.05 mW line stays in `idle_ledger.py` as a placeholder for SmartSound retention until a figure exists. No V1 figure is given.
- **Refresh on demand and LP-only idle are V1 (audit M11).** AFFINITY Supersaver: "Display 0Hz refresh-on-demand", "LPNPU + GNA managed", "LPE cores only", "Typical TDP 0.5–5W" (hub L1632-1649). The idle state in section 1 is V1 Supersaver behaviour, not a V2 addition.
- **V1 envelopes (audit M12):** "On Battery 0.5W – 45W envelope", "On Adapter 15W – 175W envelope", "Docked Up to 2,000W envelope". The Francis 0.5–15 W dynamic laptop curve sits inside the V1 battery envelope.
- **V1 ceilings beside the V2 tile figures (audit M13):**
  - 2DKR: "<1W active · <0.1W idle · 0W GPU overhead" (hub L732).
  - LPNPU: "88 TOPS, <1.4W, always-on" (hub L580) and "never sleeps" (hub L1144).
  - GNA 5.0: "sub-milliwatt power" (hub L1265).
- **Druid V1 (audit M8):** "Always-on in Eventide" (hub L873), "Standby · low-activity · full (no shutdown)" (hub L891) and "3W sustained active floor" (hub L702). These are superseded by Francis's ruling that Druid may power off with no 3D work, which is why the ledger books Druid cut.
