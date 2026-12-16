# Eventide L0 cache, round 4 (speed)

Target (Francis): L0 hit latency 0.2 ns at 5 GHz, which is one cycle at 5 GHz. UHP and DP. UHE is exempt unless Francis says otherwise.

Round 4 proposals for L0 speed, from the coordinator's list S1 to S9. Each item: what it does, benefit, cost, precedent, V1 and kept-V2 check, and locked-node flags. Items that help UHE without a power cost are marked. Proposals for the coordinator to card. Product voice.

## Summary

| # | Technology | Overlap check | Helps UHE without power cost? | Flag |
|---|---|---|---|---|
| S1 | Address-ahead L0 read | Extends H7 and kept ahead prediction | No | Predictor energy |
| S2 | Per-cluster L0 replicas | Extends Q1 cluster banking | No | Area; clean read-only lines make coherence free |
| S3 | L0-0 latch micro-tier, 4–8 KB | Overlaps V1 loop stream detector | No | Latch area; cell size open |
| S4 | 8T decoupled-read cell | 06E assist cell is already 8T-style | Yes, but already in 06E | 04A cell option Q11 |
| S5 | CAM-tagged micro-tier | Overlaps S3 | No | CAM match energy every access |
| S6 | Early partial-tag match | Same family as Q3 way prediction | Yes | Aliasing recovery |
| S7 | Full predecode stored in L0 | Overlaps H5 and Q1 | No | Marker bits per byte |
| S8 | Pulsed-latch L0 periphery | Resonant mesh already in V1 and roster 35 | Yes, clock power | Hold and skew margin |
| S9 | L0 on the coolest core spot | Roster 24 coverage unclear for CPU tiles | n/a | Wire length versus H1 |

## Checks against V1 and kept V2

- **Loop stream detector.** V1 on Solar Eclipse, Sunset Cove and Lunar Eclipse. S3 and S5 overlap it.
- **Resonant clock mesh.** V1 on Lunar Eclipse ("the resonant mesh reduces clock network power by approximately 30%" on 06E). 04A roster item 35 is the Recovered-Energy Clock Mesh. S8 does not re-propose the resonant mesh.
- **8T cell on 06E.** The 06E assist cell is "6T plus two devices", which is 8T-style (LOW-VOLTAGE-0.2V.md). Already locked.
- **Microfluidic cooling.** 04A roster item 24: "Coolant channels in the logic tier". The spreader rulings file has no microfluidic entry, so coverage of CPU tiles is not confirmed.

## S1. Address-ahead L0 read

- **Budget (0.2 ns).** Hides the index decode on predicted paths. Not sized; counted as 0 ns in the sum below (overlap).

- **What it does.** The ahead predictor supplies the next fetch address one cycle early, so the L0 read starts before the fetch cycle.
- **Benefit.** The L0 hit reaches fetch with no added cycle on predicted paths.
- **Cost.** Predictor energy is paid every cycle. A wrong address costs a wasted L0 read and a recovery.
- **Precedent.** The Alpha 21264 line predictor predicts the next fetch block (confirmed by search; Kessler, IEEE Micro 1999).
- **Overlap.** Same family as H7 (fetch-directed prefetch, round 3) and the kept ahead-prediction item. S1 is the read-timing side; H7 is the prefetch side.
- **Flag.** Power-hungry. UHP and DP only.

## S2. Per-cluster L0 replicas

- **Budget (0.2 ns).** Shorter cluster-local wire, only if replicas sit on the hot path. Not in the sum below.

- **What it does.** Each decode cluster keeps a local copy of the hottest lines beside it. Replicas avoid cross-cluster wires.
- **Benefit.** Shorter reads for the hottest code, with no cross-cluster hop.
- **Cost.** Replicated lines take area. Francis's no-meaningful-area rule applies, so this needs a size decision.
- **Coherence.** Replicas hold clean, read-only copies (the decided clean-copy repair rule), so no coherence traffic is needed.
- **Precedent.** Clustered core designs with replicated structures. I did not search for a specific paper.
- **Overlap.** Extends the round-1 cluster-banked L0 (Q1 in round 2).

## S3. L0-0 latch micro-tier (4–8 KB)

- **Budget (0.2 ns).** A separate one-cycle latch path for the hottest code. Its own latch access is not sized. Not in the SRAM sum below.

- **What it does.** A small latch or flip-flop array holds the hottest code and delivers it in about one cycle at 10 GHz, above the SRAM L0.
- **Benefit.** One-cycle hits on the hottest code.
- **Cost.** Latch cells are much larger than SRAM bits. The 04A SRAM cell size is still unstated, so the area cannot be sized yet. Even at 8 KB that is about 65,000 bits.
- **Overlap.** The V1 loop stream detector and µOP cache already serve hot loops. S3 would sit in front of that path, so the new benefit is on code that is hot but not a loop.
- **Precedent.** The V1 loop stream detector (Solar, Sunset, Lunar pages). Small loop buffers are the common precedent.
- **Flag.** Blocked on the 04A cell size.

## S4. 8T decoupled-read cell

- **Budget (0.2 ns).** Faster read at the cell. The 04A cell size is unstated, so no ns figure yet. Not in the sum.

- **What it does.** A separate read port (two extra devices) isolates the read from the storage nodes. Reads do not disturb the cell, and read operation holds at lower voltage.
- **Benefit.** Faster, lower-voltage reads.
- **Precedent.** IBM, "A 5.3 GHz 8T-SRAM with operation down to 0.41 V in 65 nm CMOS" (VLSI Symposium, 2007; confirmed by search). The coordinator's note said 2005. The search result points to 2007, so please check the year before citing.
- **Locked-node check.** The 06E assist cell is already 8T-style. For UHE this is already locked, so it is not a new item for UHE.
- **04A.** This is a candidate for the 04A L0 cell option (round 2, Q11). The 04A cell size is still unstated.

## S5. CAM-tagged micro-tier

- **Budget (0.2 ns).** Removes set indexing from the micro-tier lookup. CAM match time not sized. Not in the sum.

- **What it does.** The predicted PC is matched directly against CAM tags, so no set index is needed.
- **Benefit.** Removes the set-index step from the hottest-path lookup.
- **Cost.** A CAM matches on every access, which costs power. Its size is small, but the energy is high.
- **Precedent.** CAM-tagged structures are classic in TLBs and small associative buffers. I did not cite a specific paper.
- **Overlap.** Same micro-tier as S3. Pick one.

## S6. Early partial-tag match

- **Budget (0.2 ns).** Overlaps the tag compare with the data read, taking the tag compare off the critical path. Counted as 0 ns in the sum below (overlap).

- **What it does.** The L0 starts the data read on the low tag bits, then confirms with the full tag in parallel.
- **Benefit.** Saves the tag-compare cycle on most hits.
- **Cost.** Aliasing: a partial match can point to the wrong line, which needs a recovery path.
- **Precedent.** Partial-tag matching in caches is classic. I did not cite a specific paper.
- **Overlap.** Same family as Q3 (way prediction), which it complements.
- **UHE.** Reduces tag-array energy, so UHE can take it without a power cost.

## S7. Full predecode stored in L0

- **Budget (0.2 ns).** Not on the hit path (predecode happens at fill). Contributes 0 ns to hit latency.

- **What it does.** Instruction boundaries and branch markers are written when a line is filled, so length decode leaves the fetch path.
- **Benefit.** Fetch no longer waits on x86 length decode.
- **Cost.** Marker bits per instruction byte. One marker bit per byte adds about 12.5% to the array bits (arithmetic only; the real count depends on the encoding). Fill-time predecode logic adds area.
- **Precedent.** The predecode patents I found (US 8,898,437, "Predecode repair cache"; US 7,917,735, "pre-decoding instructions"). Those are patents, not shipped products. The claim that Zen stores predecode bits is not confirmed by my search; treat it as unverified.
- **Overlap.** Shares fill-time work with H5 (macro-fusion at fill) and Q1 (hybrid lines). Combine them into one fill-path design.

## S8. Pulsed-latch L0 periphery

- **Budget (0.2 ns).** Less clock skew and flop overhead in the periphery, which adds margin inside the 0.2 ns cycle. Not sized.

- **What it does.** Pulsed latches replace flip-flops in the L0 periphery (queues, control, sense staging). The SRAM array is unchanged.
- **Benefit.** Fewer clock loads and less clock power on the L0 periphery.
- **Resonant clocking.** Not re-proposed. The resonant mesh is in V1 on Lunar Eclipse, and roster item 35 covers the 04A clock mesh.
- **Cost.** Hold-time and skew margin shrink, so the pulse width needs a tight control.
- **Precedent.** Pulsed-latch flip-flop replacement is a known technique (patent families found by search; the classic paper, Partovi et al., is from memory and not re-checked).
- **UHE.** Lower clock power, so UHE can take it.

## S9. L0 on the coolest core spot

- **Budget (0.2 ns).** Placement trades wire length. Far from the decoders it adds wire delay, so it works against H1. Not in the sum; flagged.

- **What it does.** Places the L0 where the core runs coolest, so the L0 keeps Frame-Time Lanes speed at hot-spot temperatures.
- **Benefit.** Holds L0 speed at high core temperature.
- **Cost.** Distance from the decoders adds wire delay. That conflicts with H1 (SRAM tier beside the decoders). The two need one placement.
- **Flag.** Microfluidic cooling (roster item 24) is described for "logic tiers". CPU tiles are not named, and the spreader rulings have no entry. Coverage needs confirming.

## L0 latency budget (coordinator estimates)

Target: 0.2 ns hit at 5 GHz (one cycle). Numbers are coordinator estimates, marked as such. The 22 nm CACTI point is from the coordinator's CACTI run; 04A numbers are scaled, not measured.

| Term | Value (ns) | Basis |
|---|---|---|
| Array access, 32 KB cluster bank, 22 nm | 0.230 | CACTI 7, 22 nm (coordinator's run) |
| Array access, 32 KB bank, 04A (÷3 scaling) | about 0.077 | Coordinator scaling; not a 04A measurement |
| Frame-Time Lanes on the read path (decided) | −0.008 to −0.015 | −10 to −20% of the array (coordinator) |
| Wire, decoder to L0, with H1 SRAM tier | 0.03 to 0.05 | Coordinator estimate |
| Drive, way mux, setup and clock skew | 0.01 to 0.03 | Coordinator estimate: 5–8 FO4 at 2–4 ps |
| Early partial-tag match (S6) | 0 (overlap) | Removes the tag compare from the path |
| Address-ahead read (S1) | 0 (overlap) | Hides the index decode |

Sum with the listed terms: 0.077 − (0.008 to 0.015) + (0.03 to 0.05) + (0.01 to 0.03) = **about 0.10 to 0.15 ns** (coordinator estimate). That meets the 0.2 ns single cycle at 5 GHz. At 6 GHz top turbo, the cycle is 0.167 ns, and the low end (about 0.10 ns) still fits.

Remaining caveats:
- The 0.2 ns is the whole cycle, so setup and clock skew sit inside it, not after it.
- The overhead row is an FO4 estimate, not sized on 04A.
- The earlier 0.12 to 0.18 ns range is superseded by 0.10 to 0.15 ns with the overhead row.
- The 32 KB bank figure comes from CACTI at 22 nm, scaled to 04A by ÷3. The 04A SRAM cell size is still unstated, so this is a proxy.
- Way prediction (Q3) adds a cycle on a mispredict. Q3 therefore stays off UHP and DP's hit path.

## V8 targets (PROPOSED, pending Francis's lock)

These are the coordinator's targets for the 10 GHz V8 burst on UHP. They are not decided.

- **L0-0 micro-tier:** 0.05 ns, a half-cycle read on both clock edges at 10 GHz.
- **Full L0:** 0.08 to 0.10 ns, one cycle at 10 GHz.
- **Effective fetch bubble:** 0 cycles, from S1 (address-ahead read) plus pipelining.

## UHE L0 target (decided, Francis, Dec 17)

- **Target:** L0 hit latency 0.5 ns on UHE.
- **What it means.** One cycle up to 2 GHz. That covers the coordinator's estimated 1.6 to 2.5 GHz perf-per-watt sweet spot. At the V1 4.8 GHz max turbo, 0.5 ns is about 2.4 cycles, so the hit is about 3 cycles there.
- **V1 clock figures (checked).** V1 Lunar Eclipse gives "4.8 GHz Max Turbo" and a base of 1.6 GHz. The 4.8 GHz is the non-burst ceiling; UHE has no V8 burst in V1.
- **How it is reached (coordinator).** Banking, way prediction (Q3), low-swing bitlines (Q7) and early tag match (S6). No power-hungry items (S1, S3, S5, S9 stay off UHE).
- **Power.** The UHE path adds no power-hungry items, so the target costs no extra energy per fetch.
- **Estimate status.** The 1.6 to 2.5 GHz sweet-spot range is a coordinator estimate, not a V1 figure.
- **Name candidate (not decided).** "HyperSpeed" is a name Francis likes for the L0. It is a candidate only.

## Carried from earlier rounds

- Round 1: steer-line L0, clean-copy repair (decided), cluster-banked L0.
- Round 2: Q3 way prediction, Q4 compression, Q7 bitline item (with E3), Q11 04A cell.
- Round 3: H1 SRAM tier (ruled), H2 Frame-Time Lanes (decided), H4 dual-path (decided), H6 second read port (ruled), H7 fetch-directed prefetch.

## Open items

- Replace the 22 nm to 04A scaling with a 04A cell size.
- Lock the V8 targets (L0-0 0.05 ns, full L0 0.08 to 0.10 ns) with Francis.
- S3 and S5 need the 04A cell size before any area figure.
- S2 needs a replica size decision under the no-area rule.
- S9 versus H1 placement.
- S9 coverage: does roster item 24 reach CPU tiles?

## Sources

- Kessler, "The Alpha 21264 Microprocessor," IEEE Micro 1999 (line predictor).
- Chang et al., "A 5.3 GHz 8T-SRAM with operation down to 0.41 V in 65 nm CMOS," VLSI Symposium 2007.
- Predecode patents: US 8,898,437; US 7,917,735.
- Pulsed-latch patent families (search results), not single papers.
- V1: Lunar Eclipse (resonant mesh), Solar, Sunset, Lunar (loop stream detector).
- V2: nodes/06E/LOW-VOLTAGE-0.2V.md (assist cell); nodes/04A/TECH-ROSTER.md (items 24, 35); nodes/04A/RULINGS-AND-SPREADER.md (no microfluidic entry); cpu/architecture notes (H1, H7 and Q-items).
