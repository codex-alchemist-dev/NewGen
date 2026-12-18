REJECTED (Francis, Dec 18): every V2 proposal in this report is rejected. Decisions Francis picked himself still stand. The V1 record and V1 technology roster are in `V1-AUDIT.md`.

# LPNPU V2 report (Intel 06E): per-tile thread

Status: Dec 18 2026. Every V2 item here is PROPOSED. Nothing is Kept or locked until Francis decides. Non-node questions took a default (marked) and are listed in §9; none of them stopped work.

This replaces the rejected combined-thread pitch (`../REPORT.md`, PR 709). That work was used as material only: each item from it was re-checked, kept where it still holds (§4, "carried"), and pushed further where it could go higher (§5, "new").

Files: `V1-FRAMING.md` (verbatim V1 quotes), this report, `sim/` (scripts and outputs). Deck: see §11.

## 1. V1 identity (reference only)

- "Always-On Intelligence · LPNPU · Intel 06E"
- "88 TOPS. Under One and a Half Watts."
- "The LPNPU is Eventide's intelligence layer that never sleeps."
- Three roles: "Always-On Inference", "Hardware Thread Director Co-Pilot", "System Intelligence Layer".

These are V1's words, kept here as reference for what the tile is for. Headlines and taglines for V2 are Francis's to set; nothing in this report proposes one. Full quotes are in `V1-FRAMING.md`.

## 2. V2 in one paragraph

The LPNPU keeps 88 TOPS at under 1.4 W and its three roles. The always-on part now holds its watch at about **1.7 µW** (about 4 µW hot). The rejected pitch had 22 µW, and V1 had "<0.3W" idle. Its weights rest on an **IGZO Warm Shelf** stacked above the cores, so all 88 TOPS are back in about **1 µs** without touching Kache or ZAM. The co-pilot gains a **Long-Rhythm Forecaster**. On a 30 fps video-call thread, it calls the work 2 ms ahead correctly **76%** of the time, up from 57%. It learns in place from HWTD's own outcomes, and it gives HWTD a **Thermal Twin** of the chip. The tile is built from **2-TOPS Neuron Cores**, so HWTD wakes exactly the TOPS it needs, and V1's 88 TOPS is 44 cores.

## 3. Spec sheet

| Item | V1 | V2 (proposed) |
|---|---|---|
| Peak | 88 TOPS, "<1.4W" | Same (63 TOPS/W at 0.45 V) |
| Precisions | "INT4, INT8, FP8, BF16" | Same; adds ternary/INT2 for the assistant option only (N9, a Francis question) |
| Idle, whole tile | "<0.3W" | Kept as the tile idle figure |
| Always-on watch | — | **~1.7 µW typical, ~3.9 µW hot (85 °C)** (N1 + N2 + N3) |
| Cores | one block | 1 Sentinel (~1 TOPS) + **44 Neuron Cores × 2 TOPS** in 4 clusters of 22 TOPS |
| Wake | SONAR "<100ms" | Event to Sentinel <1 µs; **Sentinel to all 88 TOPS ~1 µs, ~3 µJ** |
| Co-pilot latency | "sub-100ns" | Kept, through the prediction table (HWTD reads in 1–2 cycles) |
| Forecast | "predicts workload class in advance" | Long-Rhythm Forecaster: 30 fps video thread at 2 ms ahead **56.8% → 75.7%** (model) |
| 0.2 V mode | — | 31 TOPS at ~0.10 W logic (318 TOPS/W logic only; see §7 item 1) |
| Memory port | not stated | 0.5 TB/s Kache/ZAM port (carried) |
| SONAR | ~3 m, <100 ms, Doppler, "Zero imaging" | Kept; adds approach and leave direction and a people count (N10) |
| Combined | "344 TOPS Combined" | Kept |

Family sizes follow the V1 family pages (Francis, Dec 18: where SKU pages conflict, the family page wins). 88 TOPS on Atom 500, Atom Ultra 500, Core 500 and Core Xeon 500. Core Ultra 500 says "HNPU up to 256 TOPS + LPNPU always-on" with a "full LP Island" and gives no LPNPU figure, so the default is the full 88 TOPS (proposed). The SKU pages' 20/24/28/32 TOPS are not used. Core i500 has no LPNPU ("No NPU — HNPU and LPNPU both disabled"). Atom and Atom Ultra have no HNPU, no Kache and no ZAM (LPDDR6X only), so roles 4 and 5 change there (§7 item 9).

## 4. Carried technologies (from the rejected pitch, re-checked, PROPOSED)

| # | Technology | Figure | Status in this thread |
|---|---|---|---|
| C1 | **Sentinel core**: one always-on core at 06E's 0.2 V rung | ~1 TOPS; ~3 mW only while running | Kept. Its SRAM shrinks to 64 KB (N2), which makes it a small hot array on the decided 0.2 V assist cell |
| C2 | **Event-driven wake**: GNA, SONAR and HWTD raise events; the Sentinel never polls | <1 µs to a running Sentinel | Kept |
| C3 | **Prediction table**: forecasts written ahead so HWTD reads them in 1–2 cycles. Reflex model <50 ns; forecaster ~0.5 µs, refreshed every 10 µs. Also writes HWTD's V2 policy tables (HWTD P6) | V1 "sub-100ns" holds by construction | Kept; N5 and N6 feed it |
| C4 | **0.2 V always-on mode** | 31 TOPS, ~0.10 W logic | Kept, with the SRAM-rail note (§7 item 1) |
| C5 | **Wake chain**: GNA keyword → Sentinel → HWTD → LPE ("<1 ns power gating", V1 LPE) | ~20 ms from keyword end | Kept |
| C6 | **SONAR, duty-cycled**: 1 Hz scan, 10 Hz within 1 s of motion | ~5 µW compute; the radio is the real cost | Kept; N10 builds on it |
| C7 | **0.5 TB/s Kache/ZAM port** | 7.5 MB in ~16 µs | Kept for drafting and the assistant. No longer on the wake path (N2) |
| C8 | **Vault Ferro state**: Sentinel state that must survive a full power-down in 06E non-volatile flops | — | Kept |
| C9 | **Draft engine for the HNPU** (role 4) | 8B: +9% | Kept as a Francis question |
| C10 | **Always-on assistant** (role 5) | 1B: ~2.8 mW while talking | Kept as a Francis question; N9 adds a cheaper option |
| — | Retain-what-matters (retain or reload 7.5 MB) | break-even 0.1–26 s | **Replaced by N2**: nothing is reloaded from Kache/ZAM on wake |

## 5. New technologies (this thread, PROPOSED, product voice)

### N1. Nanowatt Wake Domain
- **What:** the latch, timer and event inputs that keep watch are rebuilt as asynchronous, clockless logic on a 32 kHz pulse-injection crystal oscillator. Nothing switches until an event edge arrives.
- **Figure:** ~1 µW for the whole wake domain, down from the pitch's assumed 20 µW. The always-on floor goes from 22 µW to 2.6 µW.
- **Based on:** a 32 kHz crystal oscillator at 510 pW (University of Michigan, JSSC); a 5.8 nW CMOS wake-up timer (JSSC 2015).
- **Has to come true:** HWTD event-input buffers and level shifters fit in the remaining ~1 µW budget.

### N2. IGZO Warm Shelf
- **What:** a BEOL layer of IGZO 2T0C gain cells (the cell already decided for Kache's 06E tiers) sits above the LPNPU and holds a copy of all 8 MB of weights. Asleep, the SRAM is simply switched off. On wake, the cores refill from the shelf over a short, wide local bus.
- **Figure:** all 88 TOPS back in **~1 µs for ~3 µJ**, against ~16 µs and 25–36 µJ from Kache or ZAM, and against the pitch's "<100 µs". Shelf refresh costs ~0.1 nW at room temperature and ~0.07 µW even at 1 s hot retention. The Sentinel keeps only 64 KB of live SRAM.
- **Why:** it removes the retain-or-reload trade-off and the ZAM self-refresh exit from every wake. HWTD can cut the main cores even for very short gaps.
- **Based on:** imec capacitor-less IGZO 2T0C DRAM (>400 s, later >10³ s retention, BEOL-stackable); IGZO eDRAM compute-in-memory (ISCAS 2021). 06E already carries IGZO for Kache (Francis decision, Dec 16).
- **Has to come true:** an IGZO layer is free above the LPNPU's 4.0 mm² (64 Mbit at a stacked cell of ~0.03 µm² is ~1.9 mm² of one layer; assumed cell size); a ~8 TB/s local refill bus; hot retention of at least ~1 s, which sits under the open 85–125 °C retention gate.

### N3. Sleep Bias
- **What:** while the Neuron Cores are power-cut, the decided 06E buried bias layer applies reverse bias to the gated logic and the retained SRAM.
- **Figure:** the hot floor goes from ~24 µW to **~3.9 µW**, and typical from 2.6 to **~1.7 µW**. Only 10× leakage reduction is booked, against the 06E figure of ~180× per 100 mV.
- **Based on:** the decided 06E buried bias layer (aged-island fix, Dec 16) and reverse body bias in FD-SOI sleep modes.
- **Has to come true:** the bias-layer range covers ~100 mV of reverse bias on the LPNPU islands. Its range is already open in the 06E notes.

### N4. Delta Sentinel (Loihi lineage)
- **What:** the Sentinel runs sigma-delta networks, so a layer only computes when its input changes. Telemetry and presence streams change slowly, so most work is skipped.
- **Figure:** energy follows the rate of change, not time. Booked as 5–20× fewer operations on idle telemetry (assumed; to measure on captured traces).
- **Based on:** Intel Loihi 2 graded spikes and sigma-delta neurons (arXiv 2310.03251; sigma-delta conversion on Loihi 2, arXiv 2505.06417). Loihi is Intel's own asynchronous neuromorphic line.

### N5. Long-Rhythm Forecaster
- **What:** the HWTD director predictor searches rhythms of 1–25 ms. The LPNPU has compute to spare, so it searches out to 50 ms and more, which covers 30 fps video (33 ms) and other long frame rhythms. It writes the result into the prediction table (C3).
- **Figure (model, `sim/long_rhythm.py`, same traces and seed as HWTD round 6):**

| Thread (video-call trace) | 1 ms ahead, HWTD | 1 ms ahead, LPNPU | 2 ms ahead, HWTD | 2 ms ahead, LPNPU |
|---|---|---|---|---|
| Video 30 fps | 74.6% | **84.0%** | 56.8% | **75.7%** |
| UI 30 fps | 29.3% | **36.4%** | 0.8% | **12.8%** |
| Audio 10 ms | 54.8% | 54.8% | 52.3% | 52.3% |
| Office (random) | 23.5–25.8% | same | 10.5–16.3% | same |
| Whole trace | 39.6% | 42.1% | 27.0% | 31.9% |

- Gaming and compile are unchanged (their rhythms are already inside 25 ms). Placement EDP gap on the video call is 2.6% → 2.5%.
- **Where it pays:** V1's pre-staging ("pre-stage frequency targets", cache and voltage pre-warming), which the HWTD notes found is where forecast depth matters most. Random office threads cannot be forecast by anyone.
- **Cost:** ~4.9 GOP/s for 20 threads, so ~15–78 µW, only while the system is awake. That is ~100× the director predictor's work, which is why it belongs on the LPNPU.

### N6. Learn-in-Place
- **What:** V1 says the LPNPU "learns user habits and system patterns" and the TD page says "LPNPU for continuous learning and adaptation". V2 makes this concrete. HWTD reports whether each forecast was right, and the LPNPU retrains the forecaster's last layers on-chip from that, with no cloud and no OS.
- **Figure:** a 64k-parameter update costs ~6 nJ, which is ~60 nW at 10 updates a second.
- **Based on:** MIT "On-Device Training Under 256KB Memory" (NeurIPS 2022); Apple's on-device speaker adaptation for "Hey Siri".

### N7. Thermal Twin
- **What:** the LPNPU reads HWTD's event-driven Island Sense Mesh (HWTD P4, 108 CPU islands) and runs a learned model of the chip's heat flow. It predicts each island's temperature 1–10 ms ahead, so HWTD can plan V8 HyperBOOST windows and avoid hot spots before they form. This is V1's "fewer thermal missteps" in silicon.
- **Figure:** ~2.2 GOP/s, ~7–34 µW, only while the Compute Tile is awake.
- **Based on:** Francis's sensors-everywhere rule (Dec 16) and HWTD P4; learned thermal estimation in mobile SoCs.
- **Has to come true:** the prediction error target (proposed ≤1 K at 5 ms ahead) has to be met on a HotSpot run of the X9 floorplan. That run is a next step.

### N8. Neuron Cores (scalability through cores)
- **What:** the main array is 44 identical 2-TOPS Neuron Cores in 4 clusters of 11 (so the pitch's 4 × 22 TOPS clusters remain). HWTD wakes cores one at a time.
- **Figure:** 88 TOPS = 44 cores on every family with an LPNPU (family pages). HWTD steps power in 2-TOPS increments, about 32 mW at peak efficiency. A smaller part, if Francis ever wants one, is a core count, not a new design.
- **Based on:** Eventide's "scalability through cores" principle.

### N9. Ternary assistant option (for role 5; Kache families, see §7 item 9 for Atom)
- **What:** if Francis keeps the always-on assistant, it can run a 2B-class ternary model instead of a 1B INT4 one.
- **Figure:** BitNet b1.58 2B holds ~0.4 GB of weights. At τ 3.5 from Kache, that is **~0.43 mJ/token, ~1.4 mW while talking, ~0.22 mW over a busy hour**. That is twice the model at half the energy of the 1B default (0.86 mJ, 2.8 mW).
- **Cost:** adds a ternary/INT2 precision mode to the LPNPU. V1 gives "INT4, INT8, FP8, BF16"; the HNPU's V1 list already has INT2.
- **Based on:** Microsoft BitNet b1.58 2B4T technical report (arXiv 2504.12285).

### N10. SONAR Approach Sense
- **What:** the same Doppler presence sensing, now also using the phase across the Killer radio's antennas. It tells approach from leaving, gives the bearing, and counts one person versus several. The feature it enables is an **onlooker alert**: when a second person comes close behind the user, the screen can blur or lock. There is still no image: V1's "Privacy Impact Zero imaging" holds.
- **Figure:** angle estimation on 4 antennas at 1 kHz is a few MOP/s, so it stays in the µW class.
- **Based on:** IEEE 802.11bf-2025 WLAN sensing; Wi-Fi channel-state sensing research (direction finding, people counting).

### N11. Sealed Sentinel
- **What:** raw microphone audio and raw Wi-Fi channel data never leave the GNA–LPNPU path. Only events leave it: "present", "approaching", "keyword", "onlooker".
- **Figure:** zero cost; it is a dataflow rule. It meets the 06E zero-cost security rule.

## 6. Always-on budget (µW, `sim/budget.py`)

| Item | Pitch 25 °C | Pitch 85 °C | V2 25 °C | V2 85 °C |
|---|---|---|---|---|
| Wake domain | 20 | 20 | 1.0 (N1) | 1.0 |
| Sentinel SRAM retention | 0.2 (0.5 MB) | 19 | 0.003 (64 KB + N3) | 0.24 |
| Heartbeat 10 Hz | 0.3 | 0.3 | 0.3 | 0.3 |
| SONAR compute, 1 Hz | 0.3 | 0.3 | 0.3 | 0.3 |
| Gated logic leakage | 1 | 20 | 0.1 (N3) | 2.0 |
| IGZO shelf refresh | — | — | 0.0001 | 0.07 |
| **Total** | **~22** | **~60** | **~1.7** | **~3.9** |

On a laptop's 0.5 W browsing floor, 1.7 µW is about 0.0003%.

## 7. V1 conflicts, rule checks and the defaults taken (PROPOSED)

1. **06E SRAM rails (Francis, Dec 16):** small hot arrays run at 0.2 V on the assist cell, and large arrays sit on a dynamic rail that parks around 0.45 V. The Sentinel's 64 KB is a small hot array, so that is fine. The 7.5 MB of Neuron Core SRAM is a large array, so the "318 TOPS/W at 0.2 V" figure counts logic only, and SRAM reads on the parked rail add to it. Default: quote 0.2 V mode as "31 TOPS" with no TOPS/W until the SRAM share is sized.
2. **Wake-on-voice on two pages (LPNPU and GNA):** default is the two-stage design real products use. GNA detects the keyword, and the Sentinel verifies it with a 1M-parameter model (+~0.6 µW), then wakes Darkmont. This keeps V1's LPNPU wake stack ("LPNPU Analysis") and GNA's detection. Background noise suppression goes to GNA.
3. **"Never powers down" (SKU pages) vs prediction "even when the LPNPU does" (TD page)** (HWTD C8): default is that the Sentinel never sleeps and the Neuron Cores power down. Both lines are then true.
4. **Killer S1 "<10 mW continuously" for SONAR:** the compute is µW. The mW figure belongs to the radio.
5. **HNPU page "~0.3–0.5 W continuous":** this is the level-1 escalation load; the tile idle stays "<0.3W" (V1).
6. **IPU "LPNPU real-time scene classification, <40 ms inference":** kept as LPNPU work for the IPU. No vision block is added.
8. **Family page over SKU pages (Francis, Dec 18):** Core i500 has no LPNPU (family page), so the SKU lines "5 TOPS AI (NPU)" and "Wake on Voice (LPNPU-powered)" are not used. Core Ultra 500 takes the full 88 TOPS by default, since its family page gives no smaller figure.
9. **Atom and Atom Ultra have no HNPU, no Kache and no ZAM.** V1 family pages: "LPDDR6X primary memory — no ZAM, no DDR6" and "No HNPU — the 04A-node NPU complex has no home on this die" (Atom 500). There, role 4 (drafting for the HNPU) does not exist, and the assistant (role 5, N9) reads its weights from LPDDR6X. At an assumed ~3 pJ/bit for LPDDR6X, the 2B ternary option costs about 2.8 mJ/token (~9 mW while talking), and the 1B INT4 option about 6.5 mJ/token (~21 mW). Ternary matters even more here. N2 (IGZO Warm Shelf) also matters most on Atom, because without it every LPNPU wake would refill from LPDDR6X.
10. **Rule checks:** HWTD gates every wake, core, shelf refill and model (AFFINITY is only an input to HWTD). There is no runtime derating and there are no spare cores. Nodes are untouched: N2 and N3 use only the decided 06E IGZO and buried bias layer.

## 8. What has to come true

1. Wake domain at ~1 µW, including the HWTD event inputs (N1).
2. A free IGZO BEOL layer over the LPNPU, a ~8 TB/s local refill bus, and at least ~1 s IGZO retention hot (N2).
3. About 100 mV of reverse bias from the buried bias layer (N3).
4. The forecast gains in §5 N5 hold on captured traces. These are synthetic-trace results.
5. Thermal Twin at ≤1 K error 5 ms ahead on a HotSpot run (N7).
6. τ about 3.5 on small assistant targets (C10, N9).

## 9. Questions for Francis (none blocks work; defaults in brackets)

1. Wake-on-voice: two-stage GNA → LPNPU verify → Darkmont? [yes]
2. Role 4, drafting for the HNPU? [yes, HWTD-optional]
3. Role 5, always-on assistant? [yes, HWTD-optional]
4. If role 5: 1B INT4 or 2B ternary (adds a ternary/INT2 mode)? [2B ternary]
5. SONAR onlooker alert as a feature? [yes, off by default in the OS]
6. 44 × 2-TOPS Neuron Cores as the core split, with the full 88 TOPS on Core Ultra 500? [yes]
7. HWTD C8 wording: Sentinel never sleeps, Neuron Cores power down? [yes]

## 10. Sources

- V1 pages: `Intel/Eventide/Tile/LPNPU/`, `Intel/Eventide/` and the pages in `V1-FRAMING.md` §3.
- Earlier V2 material: `../README.md`, `../ROUND2.md`, `../ROUND3.md`, `../SENTINEL.md`, `../ROUND8-ASSISTANT.md`, `../REPORT.md` (rejected pitch).
- HWTD V2: `../../../technology/thread-director/SUMMARY.md` and `sim/predictor_depth.py`.
- 06E: `../../../../nodes/06E/` (DEC16.md, LOW-VOLTAGE-0.2V.md, ELECTRICAL.md) and `../../../FRANCIS-DECISIONS.md`.
- Web (checked Dec 18 2026):
  - [510 pW 32 kHz crystal oscillator, U. Michigan](https://blaauw.engin.umich.edu/wp-content/uploads/sites/342/2022/09/A-510-pW-32-kHz-Crystal-Oscillator-With-High-Energy-to-Noise-Ratio-Pulse-Injection.pdf)
  - [5.8 nW CMOS wake-up timer](https://typeset.io/pdf/a-5-8nw-45ppm-c-on-chip-cmos-wake-up-timer-using-a-constant-3tjv8bgi4f.pdf)
  - [Loihi 2 graded spikes, arXiv 2310.03251](https://arxiv.org/abs/2310.03251) and [sigma-delta conversion on Loihi 2, arXiv 2505.06417](https://arxiv.org/abs/2505.06417v1)
  - [BitNet b1.58 2B4T technical report](https://arxiv.org/abs/2504.12285)
  - [On-Device Training Under 256KB Memory](https://arxiv.org/abs/2206.15472v3)
  - [IEEE 802.11bf-2025](https://webstore.ansi.org/standards/ieee/ieee80211bf2025) and [802.11bf overview](https://arxiv.org/pdf/2310.17661)
  - [imec capacitor-less IGZO DRAM, 400 s retention](https://www.eejournal.com/industry_news/imec-demonstrates-capacitor-less-igzo-based-dram-cell-with-400s-retention-time/) and [IGZO eDRAM CIM, ISCAS 2021](https://sites.utexas.edu/CRL/files/2021/05/IGZO_eDRAM_CIM_ISCAS_2021.pdf)

## 11. Deck

Slide deck: https://claude.ai/artifact/96KxraDZLKUwMNWwn8mpYZ (slug 418783b6-5c29-45cc-83d3-bc6bfca78732). Source in `deck/` (`gen.py` writes the slides).
