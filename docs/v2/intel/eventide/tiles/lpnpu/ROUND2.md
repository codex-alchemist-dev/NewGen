REJECTED (Francis, Dec 18): every V2 proposal here is rejected, and V1 stands on every point. See `v2/V1-AUDIT.md`.

# LPNPU — V2 round 2: more technology, harder numbers

Status: PROPOSED, docs only, nothing decided. Follows V1: the LPNPU stays "Eventide's intelligence layer that never sleeps", 88 TOPS, under 1.4 W peak, on the 06E LP island, with its three V1 roles (always-on inference, HWTD co-pilot, system intelligence). Every item adds to that.

**Superseded figures (round 10 audit).** Later rounds replace these; use the newer figure:
- §2 200 TOPS/W leakage-inclusive → 318 TOPS/W at 0.2 V (31 TOPS, 0.10 W) on the 06E V/f model (`ROUND3.md` §4).
- §3 Sentinel under 5 mW → about 22 µW typical (`SENTINEL.md`).
- §4 LPE resume under 50 µs and wake total under 25 ms → V1's "<1 ns power gating", about 20 ms total (`ROUND3.md` §2).
Read before writing: round 1 (`README.md`), 06E node docs (`nodes/06E/TECH-STACK.md`, `TECH-PROPOSALS.md`, `ROUND2.md`), X9 floorplan model.

## 0. Correction to round 1 (area) and new facts from the floorplan

- Round 1's 20–30 mm² estimate is withdrawn. The X9 floorplan model sizes the LPNPU at **4.0 mm² on 06E** (9 mm² of MAC logic at an N3B anchor plus 8 MB of SRAM). That is **22 TOPS/mm²**.
- The model gives it **8 MB of on-tile SRAM**. That answers round-1 question 3: a 2M-parameter INT8 co-pilot model (2 MB) fits on-tile with room to spare.
- Floorplan watts: 0.26 W in the 176 W and battery scenarios, 0.73 W in the 2 kW scenario. Both sit inside V1's "<0.3W" idle and "<1.4W" peak.
- Already in V2 and not re-proposed: the 06E body-bias Vt ladder for the LP island and LPNPU (06E ROUND2 item 14), and the island sensor fabric that samples into the LPNPU (06E TECH-PROPOSALS).

## 1. Prediction table: how "sub-100ns" holds (adds to V1 role 2)

V1: the LPNPU forecasts "task runqueue states before threads become schedulable" and gives a "sub-100ns arbitration advantage".
Issue found: even a 2M-parameter model needs about 0.5 µs just to read its 2 MB of weights (at an assumed 4 TB/s on-tile SRAM bandwidth). So a full inference cannot fit in 100 ns.
Proposal: the LPNPU runs its forecaster ahead of time and writes the results into a **prediction table** that HWTD reads in 1–2 cycles. HWTD's decision still lands under 100 ns, as V1 says, because the forecast is already waiting.
- Two model tiers:
  - **Reflex model**: up to about 40k parameters, held weight-stationary in the MAC array (88 TOPS is about 44k MACs per cycle at 1 GHz). One pass in **under 50 ns**. Used for urgent re-routes.
  - **Forecaster**: about 2M parameters, INT8, from the 8 MB SRAM. **About 0.5 µs** per update. Refreshes the table every **10 µs**, which is 2% duty for one core.
- HWTD stays the decider. The table is advisory.

## 2. Always-on mode at the 06E 0.2 V floor

06E's Inversa floor is 0.2 V (Francis, Dec 16). Dynamic energy per op scales with V².
- At 0.45 V the LPNPU reaches V1's 88 TOPS at 1.4 W, about **63 TOPS/W**.
- At 0.2 V the energy per op falls to about 0.2× (0.2² ÷ 0.45²), giving about **320 TOPS/W** dynamic-only.
- Leakage-inclusive figure proposed: **200 TOPS/W** in always-on mode. Needs a 06E leakage figure to close.
- Throughput at 0.2 V is lower; the clock at 0.2 V on Inversa is not yet stated in the 06E docs.

## 3. Sentinel core and four main cores (refines round-1 P5)

- One **Sentinel core** at 0.2 V runs presence and the system-intelligence heartbeat. Proposed budget: **under 5 mW** for the whole always-on path, leakage-dominated (needs the 06E SRAM retention figure).
- Four **main cores** of 22 TOPS each (88 TOPS total, as round 1) stay power-gated until HWTD wakes them.
- Compute in sentinel mode is tiny: a 1M-parameter keyword model is about 0.2 GOP/s; a presence pipeline is under 1 GOP/s. At 200 TOPS/W that is a few microwatts.

## 4. Wake-on-voice latency (if the LPNPU keeps it; owner open for Francis)

Note for the ownership question: the 14A-E tech roster already maps "Wake-on-Voice" to GNA 5.0. The coordinator ruled that both tiles can run it under HWTD.
Proposed latency chain from the end of the keyword to an awake LPE cluster:
- Keyword decision: **under 20 ms** after the keyword ends (two 10 ms frames).
- LPNPU to HWTD wake signal: **under 1 µs**.
- LPE cluster resume: **under 50 µs** (proposed; depends on the Darkmont C-state exit, not stated in V1).
- Total: **under 25 ms**, which meets V1's "system responsive before user finishes speaking".

## 5. SONAR compute, sized

V1: about 3 m range, under 100 ms wake, "Power Draw Negligible".
- Based on IEEE 802.11bf WLAN sensing (Wi-Fi channel-state-based sensing).
- Doppler processing of channel-state data at 1 kHz is under 1 GOP/s. At 200 TOPS/W that is about **5 µW** of compute. V1's "Negligible" holds; the radio is the real cost.
- Proposed scan rate: 1 Hz idle, 10 Hz within 1 s of motion (round 1). Wake latency: one 100 ms scan at 10 Hz, matching V1's under 100 ms.

## 6. Hero line (withdrawn)
- Hero line withdrawn: by the project's order rule, a hero line is written only after the tile's specs are locked by Francis. The V1 identity lines in README.md section 1 stay as the reference.

## 7. Questions for the coordinator
1. Prediction table: approve the two-tier reflex and forecaster split as the way V1's sub-100ns holds?
2. 06E leakage and SRAM retention figures for the 200 TOPS/W and 5 mW targets.
3. Darkmont LPE cluster wake time, for the wake-on-voice chain.
4. Sentinel core plus four main cores: approve as the core split?
