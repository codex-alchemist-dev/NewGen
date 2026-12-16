# Eventide L0 cache, round 4 (speed)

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

- **What it does.** The ahead predictor supplies the next fetch address one cycle early, so the L0 read starts before the fetch cycle.
- **Benefit.** The L0 hit reaches fetch with no added cycle on predicted paths.
- **Cost.** Predictor energy is paid every cycle. A wrong address costs a wasted L0 read and a recovery.
- **Precedent.** The Alpha 21264 line predictor predicts the next fetch block (confirmed by search; Kessler, IEEE Micro 1999).
- **Overlap.** Same family as H7 (fetch-directed prefetch, round 3) and the kept ahead-prediction item. S1 is the read-timing side; H7 is the prefetch side.
- **Flag.** Power-hungry. UHP and DP only.

## S2. Per-cluster L0 replicas

- **What it does.** Each decode cluster keeps a local copy of the hottest lines beside it. Replicas avoid cross-cluster wires.
- **Benefit.** Shorter reads for the hottest code, with no cross-cluster hop.
- **Cost.** Replicated lines take area. Francis's no-meaningful-area rule applies, so this needs a size decision.
- **Coherence.** Replicas hold clean, read-only copies (the decided clean-copy repair rule), so no coherence traffic is needed.
- **Precedent.** Clustered core designs with replicated structures. I did not search for a specific paper.
- **Overlap.** Extends the round-1 cluster-banked L0 (Q1 in round 2).

## S3. L0-0 latch micro-tier (4–8 KB)

- **What it does.** A small latch or flip-flop array holds the hottest code and delivers it in about one cycle at 10 GHz, above the SRAM L0.
- **Benefit.** One-cycle hits on the hottest code.
- **Cost.** Latch cells are much larger than SRAM bits. The 04A SRAM cell size is still unstated, so the area cannot be sized yet. Even at 8 KB that is about 65,000 bits.
- **Overlap.** The V1 loop stream detector and µOP cache already serve hot loops. S3 would sit in front of that path, so the new benefit is on code that is hot but not a loop.
- **Precedent.** The V1 loop stream detector (Solar, Sunset, Lunar pages). Small loop buffers are the common precedent.
- **Flag.** Blocked on the 04A cell size.

## S4. 8T decoupled-read cell

- **What it does.** A separate read port (two extra devices) isolates the read from the storage nodes. Reads do not disturb the cell, and read operation holds at lower voltage.
- **Benefit.** Faster, lower-voltage reads.
- **Precedent.** IBM, "A 5.3 GHz 8T-SRAM with operation down to 0.41 V in 65 nm CMOS" (VLSI Symposium, 2007; confirmed by search). The coordinator's note said 2005. The search result points to 2007, so please check the year before citing.
- **Locked-node check.** The 06E assist cell is already 8T-style. For UHE this is already locked, so it is not a new item for UHE.
- **04A.** This is a candidate for the 04A L0 cell option (round 2, Q11). The 04A cell size is still unstated.

## S5. CAM-tagged micro-tier

- **What it does.** The predicted PC is matched directly against CAM tags, so no set index is needed.
- **Benefit.** Removes the set-index step from the hottest-path lookup.
- **Cost.** A CAM matches on every access, which costs power. Its size is small, but the energy is high.
- **Precedent.** CAM-tagged structures are classic in TLBs and small associative buffers. I did not cite a specific paper.
- **Overlap.** Same micro-tier as S3. Pick one.

## S6. Early partial-tag match

- **What it does.** The L0 starts the data read on the low tag bits, then confirms with the full tag in parallel.
- **Benefit.** Saves the tag-compare cycle on most hits.
- **Cost.** Aliasing: a partial match can point to the wrong line, which needs a recovery path.
- **Precedent.** Partial-tag matching in caches is classic. I did not cite a specific paper.
- **Overlap.** Same family as Q3 (way prediction), which it complements.
- **UHE.** Reduces tag-array energy, so UHE can take it without a power cost.

## S7. Full predecode stored in L0

- **What it does.** Instruction boundaries and branch markers are written when a line is filled, so length decode leaves the fetch path.
- **Benefit.** Fetch no longer waits on x86 length decode.
- **Cost.** Marker bits per instruction byte. One marker bit per byte adds about 12.5% to the array bits (arithmetic only; the real count depends on the encoding). Fill-time predecode logic adds area.
- **Precedent.** The predecode patents I found (US 8,898,437, "Predecode repair cache"; US 7,917,735, "pre-decoding instructions"). Those are patents, not shipped products. The claim that Zen stores predecode bits is not confirmed by my search; treat it as unverified.
- **Overlap.** Shares fill-time work with H5 (macro-fusion at fill) and Q1 (hybrid lines). Combine them into one fill-path design.

## S8. Pulsed-latch L0 periphery

- **What it does.** Pulsed latches replace flip-flops in the L0 periphery (queues, control, sense staging). The SRAM array is unchanged.
- **Benefit.** Fewer clock loads and less clock power on the L0 periphery.
- **Resonant clocking.** Not re-proposed. The resonant mesh is in V1 on Lunar Eclipse, and roster item 35 covers the 04A clock mesh.
- **Cost.** Hold-time and skew margin shrink, so the pulse width needs a tight control.
- **Precedent.** Pulsed-latch flip-flop replacement is a known technique (patent families found by search; the classic paper, Partovi et al., is from memory and not re-checked).
- **UHE.** Lower clock power, so UHE can take it.

## S9. L0 on the coolest core spot

- **What it does.** Places the L0 where the core runs coolest, so the L0 keeps Frame-Time Lanes speed at hot-spot temperatures.
- **Benefit.** Holds L0 speed at high core temperature.
- **Cost.** Distance from the decoders adds wire delay. That conflicts with H1 (SRAM tier beside the decoders). The two need one placement.
- **Flag.** Microfluidic cooling (roster item 24) is described for "logic tiers". CPU tiles are not named, and the spreader rulings have no entry. Coverage needs confirming.

## Carried from earlier rounds

- Round 1: steer-line L0, clean-copy repair (decided), cluster-banked L0.
- Round 2: Q3 way prediction, Q4 compression, Q7 bitline item (with E3), Q11 04A cell.
- Round 3: H1 SRAM tier (ruled), H2 Frame-Time Lanes (decided), H4 dual-path (decided), H6 second read port (ruled), H7 fetch-directed prefetch.

## Open items

- S3 and S5 need the 04A cell size before any area figure.
- S2 needs a replica size decision under the no-area rule.
- S9 versus H1 placement.
- S9 coverage: does roster item 24 reach CPU tiles?
- S4 year: 2007 by search, 2005 in the coordinator's note.

## Sources

- Kessler, "The Alpha 21264 Microprocessor," IEEE Micro 1999 (line predictor).
- Chang et al., "A 5.3 GHz 8T-SRAM with operation down to 0.41 V in 65 nm CMOS," VLSI Symposium 2007.
- Predecode patents: US 8,898,437; US 7,917,735.
- Pulsed-latch patent families (search results), not single papers.
- V1: Lunar Eclipse (resonant mesh), Solar, Sunset, Lunar (loop stream detector).
- V2: nodes/06E/LOW-VOLTAGE-0.2V.md (assist cell); nodes/04A/TECH-ROSTER.md (items 24, 35); nodes/04A/RULINGS-AND-SPREADER.md (no microfluidic entry); cpu/architecture notes (H1, H7 and Q-items).
