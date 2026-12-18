# ZAM memory tile V2: round 1 (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


> **Superseded in later rounds (audit, round 10).** The text below is kept as written; these items have newer figures:
> - P7 link energy: 27 W at V1's 0.08 pJ/bit is superseded by the decided 10 fJ/bit (~3.4 W). See round 2 §1.
> - P2 encryption sizing (1,312 lanes) is superseded by round 6 §3: 6 engines per stack, 48 on X9, ~0.08 pJ/bit.

Status: PROPOSED. Docs only. Nothing here is decided. Francis decides when the memory topic opens. Facts already recorded in `NOTES.md` (sections 1 and 2) are not re-proposed here, and each item below says what it adds.

Sources read (V1 on `main`): `Intel/Eventide/Tile/ZAM/index.html` (full), `Intel/Eventide/index.html` (memory and Kache sections), `Intel/Eventide/Technology/ThreadDirector/index.html`, the five CPU pages, `Family/*` (Atom 500, Atom Ultra 500, Core 500, Core i500, Core Ultra 500, Core Xeon 500), `GPU/Elementalist/index.html`, and all 107 `SKU/*` pages (memory rows only). V2 sources: `NOTES.md`, `FRANCIS-DECISIONS.md`, `gpu/architecture/elementalist/targets.md`, `caches/kache-kore/SIZES-PROPOSAL.md`.

Tile point, kept: ZAM is one unified, bandwidth-first pool on package. HWTD scheduling and power cutting are V1 givens. HWTD may cut the external DRAM path when ZAM covers the load (proposal P1 below).

---

## 1. V1 framing (verbatim)

### ZAM tile page
- Hero: "Eventide breaks from convention — the base configuration uses no DDR memory at all."
- Name: "Intel Z-Angle Memory is a proprietary vertical-stack memory architecture purpose-built for bandwidth and density …"
- Positioning: "ZAM is bandwidth-optimised, not latency-optimised — raw access latency is approximately 40% higher than GDDR7."
- Trade-off line: "for AI inference, GPU texture streaming, and large working-set workloads, bandwidth is the bottleneck, not latency."
- Mounting: "This photonic-proximity mounting eliminates the electrical signalling losses of socketed memory …"
- Controller: "Each controller implements hardware-level memory scheduling that prioritises requests based on source tile and workload class …"
- HWTD link: "The Hardware Thread Director's workload classification feeds directly into the memory scheduler …"
- Power: "The controller manages power states per channel, allowing unused channels to enter deep sleep independently while active channels run at full bandwidth."
- Stacks: "Each ZAM stack contains multiple DRAM dies connected via wide I/O interfaces, delivering 2–3 TB/s per controller …" and "2× dual-ch ZAM controllers (base)", "each managing one ZAM memory stack".
- Power figure: "ZAM draws approximately 75% less power than an equivalent-bandwidth GDDR7 configuration".
- Higher SKUs: "Higher-SKU Eventide processors — Core Ultra 500 and Xeon 500 — add a third dual-channel memory controller supporting standard DDR6-9600+ or LPDDR6X-10400 memory, providing up to an additional 1 TB".
- Unified: "every byte of ZAM and DDR6 is accessible by every tile".
- Badges: "5–6 TB/s Total Bandwidth", "Up to 2 TB Unified", "Inline ECC · Xeon 500 Class", "Intel 14A-E Controller", "~8 ns Kache Kore Latency", "−75% Power vs GDDR7".

### Hub (`Intel/Eventide/index.html`)
- Memory section name: "Zettascale Attached Memory Controllers" and "ZAM (Zettascale Attached Memory) architecture". (The tile page says Z-Angle. See section 3.)
- "Base configurations ship with 2× dual-channel ZAM controllers for 5–6 TB/s effective bandwidth."
- Kache: "a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A", "cache-latency DRAM for the entire APU".
- Photonic fabric: "448 Tbps of aggregate bandwidth at 0.08 pJ/bit".

### Thread Director page
- Decision table: "Full tile power-gate (FOveros 2.0)" latency "<1 µs", mechanism "Hardware rail cut; dark photonic links leak nothing." Frequency and voltage scale "10–100 ns". Core wake and sleep "1–10 ns".
- "Completed nodes stream into Kache Kore over Foveros 2.0 — zero-copy, sub-8ns".

### Family pages
- Core 500: "Z-Angle Memory (ZAM), on-package, fanless".
- Core i500: "Conventional DDR6 — no Z-Angle Memory".
- Core Ultra 500: "Z-Angle Memory + optional DDR6 expansion".
- Atom 500: "LPDDR6X primary memory — no ZAM, no DDR6".

### SKU pages (memory rows, all 107 read)
- ZAM capacity per SKU: C3 32 GB · C5 40 GB · C7 56 GB · C9 72 GB · U3 64 GB · U5 128 GB · U7 256 GB · U9 512 GB · X7 1 TB · X9 2 TB. All "+ inline ECC".
- Kache latency per SKU: "12 ns typical" on Core 500 (C); "9 ns typical" on Core i500, Core Ultra, Xeon.

---

## 2. Proposals (PROPOSED, product voice)

Each proposal states what it adds on top of NOTES.md. Figures are design points with their arithmetic shown. Area is not sized here; it waits for the floorplan run.

### P1. Memory Hand-Off Gate (HWTD cuts the external DRAM path)
Adds: lets HWTD switch off the external DDR/LPDDR path when ZAM and Kache cover the working set. ZAM stacks are not gated (Francis). Only the third controller and its rails are cut.
- Trigger: the HWTD memory telemetry (P3) shows zero external-path misses over a 1 ms window. The decision is made in the 10–100 ns class V1 already gives frequency and voltage steps.
- Cut and restore: ≤1 µs, the same rail-cut mechanism as the V1 tile power-gate (<1 µs).
- First-access wake: ≤1.5 µs including rail restore.
- Residual leakage with rails cut: design point ≤10 mW per controller (to be measured).
- Dirty lines are written back through ZAM before the cut. The path is never cut while a request is in flight.
- Performance: no cost by construction, because the cut happens only when the path is idle. Francis's rule holds.
- Scope: any SKU with external RAM fitted. V1 lists the third controller on Core Ultra 500 and Xeon 500 only. NOTES records it on every SKU (Francis, Dec 16). The hand-off works the same either way. Which list is correct is open question 3.

### P2. Inline memory-encryption lanes sized for the pool
Adds: sizes TME-MK over ZAM. V1 says every family runs TME-MK (AES-XTS over ZAM and DDR6), but no V1 page sizes the engine.
- Basis: one AES-XTS lane processes a 16 B block per clock at 2.0 GHz, which is 32 GB/s.
- Per stack at 5.25 TB/s: 5.25 TB/s ÷ 32 GB/s ≈ 164 lanes per stack.
- X9 with 8 stacks: 8 × 164 = 1,312 lanes (about 875 at 3.0 GHz, 109 lanes per stack).
- 2-stack C-series: about 328 lanes.
- Conclusion: at X9 peak, encryption is not free. It needs this lane count, and Francis decides the engine before any area or power figure is written.
- Area and power: not sized. Output is the lane count and the clock.

### P3. ZAM telemetry tap for HWTD
Adds: the sensors Francis asked for (more information for HWTD), built into the memory side. The memory-bound stall counter (already noted as V2) is one of seven.
Per stack: bytes read, bytes written, row-hit count, refresh cycles, ECC corrected count, upset count, temperature. Seven counters of 32 bits each.
- Per sample: 8 stacks × 7 × 32 bit = 1,792 bits = 224 B.
- At a 1 kHz snapshot: 224 KB/s to HWTD.
- Read latency to HWTD: ≤100 ns, in the V1 decision-latency class.
- Cost: counters only, no new power domain.
- Ties to NOTES: upset counters and ageing monitors are already decided. This adds the traffic and thermal counters.

### P4. Page migration engine inside the pool
Adds: the engine that V1 calls "transparent page migration", with figures.
- Granule: 4 KB normal pages and 2 MiB huge pages.
- Cross-tier move (ZAM to external DRAM) is limited by the DRAM side at 150 GB/s (the V1 DDR6 staging figure). 4 KB takes 27 ns. 2 MiB takes 14.0 µs.
- Stack-to-stack move inside ZAM at 5.25 TB/s per stack: 2 MiB in 0.40 µs.
- Coherence: the move is ordered with the coherence protocol (V1 "hardware cache coherency across all tiles"). Old mappings are invalidated before the new one is used.
- Engine sits in the controller base die. It moves data without CPU or driver involvement (V1: "no driver intervention").

### P5. Interleave map for eight stacks
Adds: the address map that makes "one unified pool, interleaved like dual channel" (decided) concrete.
- Granule: 256 B, rotating across 8 stacks.
- A 4 KB page covers all 8 stacks, 2 granules each.
- A 2 KB burst covers all 8 stacks, 1 granule each, so one GPU fetch uses the full X9 pool.
- A single 256 B request uses one stack. Reaching the X9 peak needs at least eight requests in flight, one per stack.

### P6. ZAM energy at the decided design points (arithmetic, not a new decision)
Adds: a single arithmetic table so the 323 W floorplan figure and the 1.2 pJ/bit figure can be compared (open issue 4 in NOTES).
- 1.2 pJ/bit at 42 TB/s peak: 42e12 × 8 × 1.2e-12 ≈ 403 W.
- 1.2 pJ/bit at 20 TB/s (half clock): ≈ 192 W.
- 1.2 pJ/bit at 2–4 TB/s battery tier: ≈ 19–38 W.
- The 323 W floorplan number sits between the 20 TB/s and 42 TB/s rows. It is not explained by the pJ/bit model alone.
- No change to the decided figures. This row exists only to show the basis.
- Peak figures are full-bandwidth only. Typical use runs far below peak. No duty-cycle figure exists yet; a measured typical-use profile is part of the open questions.
- Efficiency goal check: 1 TB/s per 10 W needs ≤1.25 pJ/bit. At 1.2 pJ/bit, X9 gives 1 TB/s per 9.6 W at peak, so the goal is met by a thin margin only. P7–P9 add margin.

### P7. Photonic links on FOveros for the stack I/O
Adds: the stack-to-controller link energy, priced from the V1 fabric figure.
- **Correction (round 2):** the decided V2 FOveros 2.0 figure is 10 fJ/bit (0.01 pJ/bit, `foveros-2/DECISIONS.md` D4), so the link costs about 3.4 W at 42 TB/s, not 27 W. See `ZAM-V2-ROUND2.md` section 1.
- V1 hub: photonic fabric at 0.08 pJ/bit (448 Tbps aggregate). V1 ZAM page: controllers reach the stacks over the photonic substrate.
- Link share at 42 TB/s: 42e12 × 8 × 0.08e-12 ≈ 27 W. Compare the 403 W total at 1.2 pJ/bit.
- Implication: the link is about 7% of the ZAM energy. The array and peripheral energy is the bulk, so the link alone cannot reach the goal.
- Open: whether the 1.2 pJ/bit figure already includes the link.

### P8. Low-swing TSVs
Adds: a lower signal swing on the stack-internal TSVs.
- Interface energy scales with the swing squared (CV²). Halving the swing from 0.8 V to 0.4 V gives 4× less interface energy.
- Basis to fix: the interface share of today's energy is not in V2 notes. Assumed here as 0.3 pJ/bit for illustration only. At that share, the saving is 0.3 × (1 − 1/4) = 0.225 pJ/bit, which takes 1.2 to about 0.98 pJ/bit.
- Cost: the reduced margin needs the ECC and scrub already decided. Needs the stack vendor's TSV data before any figure is final.
- Result at 42 TB/s: 1 TB/s per 7.9 W.

### P9. Near-stack compute keeps traffic in the stack
Adds: moves reduction and filtering onto the stack's base die, so bytes that would cross the link never do. This extends the kept item "logic in the ZAM base die" (blend, BVH refit, ray cull).
- Saving per GB kept in stack: 8e9 bits × (1.2 − 0.08) pJ ≈ 9.0 mJ per GB of link traffic avoided (using the link figure from P7).
- Example: a BVH refit that reads and writes 2 GB per frame at 60 fps avoids 240 GB/s of link traffic (2 GB × 60 fps × 2 for read and write), about 2.2 W at the 9.0 mJ per GB saving above. Small on its own; the saving grows with the amount of traffic kept local.
- Cost: base-die area and a power budget for the logic. Not sized here.

---

## 3. V1 conflicts found in this round

Already logged in NOTES.md (not repeated): name (Zettascale vs Z-Angle), 1 TB vs 2 TB, third controller higher-SKU-only, Kache 4 GB as blanket figure, Atom LPDDR capacity.

New in this round:
1. **Stack topology changes.** V1 is 2 ZAM controllers, one stack each, 2–3 TB/s each (ZAM tile page). V2 is 8 stacks on X9 and 2 stacks on the C-series. A 2-stack C-series part at 5.25 TB/s per stack is about 10.5 TB/s, against V1's "5–6 TB/s". This is a change to a V1 spec and needs flagging on the page.
2. **Controller mapping is open.** NOTES records "two ZAM controller units, the second optional" alongside 8 stacks. Eight stacks on two units is about 4 stacks per controller, about 21 TB/s per controller. V1 gives 2–3 TB/s per controller. Either the controller count changes, or the controller's bandwidth changes. Open question 1.
3. **X9 capacity sources disagree inside V1.** The ZAM tile page and the hub say 1 TB ZAM. The X9 SKU pages say 2 TB ZAM. The Elementalist page says "up to 2 TB on-package ZAM plus up to 2 TB DDR6". The X9 SKU page says DDR6 1 TB. V2 (2 TB ZAM, DDR up to 2 TB) agrees with the SKU pages on ZAM and with the Elementalist page on DDR.
4. **Kache latency is three figures.** The ZAM page says "~8 ns". The SKU pages say 9 ns (Core i500, Core Ultra, Xeon) and 12 ns (Core 500). Thread Director says "sub-8ns". Proposed: one figure per family on the page, with the SKU figure as its source.
5. **Inline ECC is on every SKU.** The ZAM page says "Inline ECC · Xeon 500 Class". The C3 page says "32 GB + inline ECC". V2 reads it as inline ECC on every ZAM SKU, matching the SKU pages and the decided ECC on ZAM.
6. **DDR6 speed grades vary.** The ZAM page says "DDR6-9600+". The SKU pages list DDR6-9000 (U9, X7, I9), DDR6-9400 (X9). Flagged, not fixed.
7. **Hub badge.** The hub lists "ZAM Controllers: 2× dual-channel (base) · 3× (higher SKU)". The third controller is DDR, not ZAM (ZAM page). Wording only.

---

## 4. Open questions (for Francis, when the memory topic opens)

1. How do 8 stacks map to controllers (2 units, or more)? What is the bandwidth per controller on X9?
2. Is the C-series 2-stack part a V1 change (about 10.5 TB/s vs "5–6 TB/s")? Which figure goes on the page?
3. P1: confirm that HWTD may cut the external DRAM path (not ZAM). Confirm the hand-off rule (1 ms zero-miss window).
4. P2: 1,312 AES-XTS lanes on X9, or a different engine (wider lane, or counter-less XTS at a lower clock)? Is TME-MK on ZAM a hard requirement at full pool rate?
5. P3: include the seven counters, or a smaller set? Does the 1 kHz snapshot rate suit HWTD?
6. P5: confirm 256 B granule across 8 stacks. Does the 4 KB page rule hold for huge pages?
7. Which ZAM power figure goes on the page: 1.2 pJ/bit (arithmetic above), or the 323 W floorplan number?
8. The ZAM tile page name: keep "Z-Angle Memory" and the hub's "Zettascale" wording to be fixed, or fix both?

---

## 5. Notes for the coordinator

- No V1 spec is overruled. Items 1–7 in section 3 are flagged for Francis.
- Nothing in this doc uses "envelope gated" or fixed docked/battery tiers. The HWTD gating in P1 uses telemetry (P3).
- ZAM stacks are never gated in any proposal here.
- Round 1 asks: decide on section 4, questions 1–2 first, since they change the controller tile.
