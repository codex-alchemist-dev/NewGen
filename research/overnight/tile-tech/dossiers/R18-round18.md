# Round 18: second-pass loops + cross-check against missing-tiles rounds 36-49

Status: all PROPOSED. Script sims/round18_second_pass.py. A = assumption.

## Second pass on tiles that had only round 1
Checked for overlap first: V1 text, the missing-tiles rounds (radio energy r26, cross-NewGen r14, Atom/phone rounds), and this folder.
- **Killer S1: no new item.** The SoC-side radio energy work (traffic batching R1, MLO link parking R2) is already covered by missing-tiles round 26. A "deep TWT keepalive" would duplicate their R2.
- **MFX: no new item.** Display-direct decode is already C25. MFX's node is V1's and belongs to node rulings.

| ID | Tile | Proposal | Numbers | Case |
|---|---|---|---|---|
| **R18-1** | GNA 5.0 | **VAD-gated mic array.** One mic in low-power mode plus an analog voice-activity detector stays on; the other 3 mics power up in ~1-5 ms on voice. GNA keeps a 200 ms pre-roll ring from mic 1 so the start of the wake word is kept. | 4 mics high-perf 2.4 mW → 0.26 mW (A: datasheet-class mic currents). The saving (~2.1 mW) is bigger than V1's GNA idle (<1 mW). | battery |
| ~~R18-2~~ (WITHDRAWN: V1 TD page already has proactive core preparation : frequency scaling, voltage adjustment, and cache pre-warming before threads become runnable) | Kache + HWTD | **Schedule-Ahead Warmup.** The HWTD already knows the next thread, so it tells Kache to stream that thread's working set into the hot tier ahead of the switch. | Cold-start stall 51-205 µs (1-4 MB at ~100 ns, MLP 32) vs streamed ahead in 1-4 µs. Helps migrations and long-sleeping threads only. Precedent: Intel TD hints + prefetch. | both |
| (R18-3, context only) | Druid | **Not a proposal: Druid design is Francis's topic.** Kept only as context for his Druid question (9). Snapshot Resume: Druid power-cuts with its context (64-256 MB, A) in a Kache IGZO tier, and resumes in 0.07-0.27 ms, under one 120 Hz frame. | IGZO tiers keep data for only ~seconds, so a cut longer than that needs refresh. Each refresh is a read-write of the whole snapshot (A: 0.1-0.3 pJ/bit periphery): at 1 refresh/s, **0.05-0.16 mW (64 MB) or 0.2-0.64 mW (256 MB)** for as long as the cut lasts. That is still ~5,000× under the hub's 3 W floor. | battery |

**L1 note:** project notes record that Francis kept ferroelectric NV flops for 06E. L1's retention SRAM (0.13 mW, C57) can move into those flops for 0 W retention. Missing-tiles C7 (MRAM/HZO flop retention on 04A/14A-E) is the same idea on the other two nodes, so it becomes one NV-flop story across all three. Node rulings stay with the coordinator.

## Cross-check vs missing-tiles rounds 36-49 (round 42 dependency graph)
| Their item | Depends on / touches | Check | Result |
|---|---|---|---|
| A2 sensor hub (r42, r43) → A7 + **R5-3** | kHz IMU feed | R5-3 (C43) assumes a 2 kHz IMU, 0.5 ms sample age. Their r43 design note has Klangkerne read A2's FIFO directly with no hub wake. | **Consistent.** In battery modes that read rides the copper control path (Ember Link, C52): 6 axes × 16 bit × 2 kHz = 192 kbps, ~0.4 µW at 2 pJ/bit. R5-3's 2.2 ms holds. |
| A2 events → HWTD | **R15-1** event-driven root director | A2 batches to ~250 wakes/s (r43), against the 100k events/s R15-1 was sized for (C73). | **Consistent.** A2 adds <0.3% to director load, and R15-1's 31-50 mW root stands. |
| C7 flop retention + MF4 store (r41, r44) | **L1 / K4** | C7: MRAM/HZO NV flops on 04A/14A-E. L1: LP Island retention (06E). K4: Kache IGZO tiers. | **Complementary, no overlap.** C7/L1 hold logic state (flops); K4 holds bulk data (GB). MF4's 256 KB log must survive power loss, so it needs C7's NVM, not K4's IGZO (seconds retention). |
| Q16 (X9 ZAM idle 6.4 W > 5.7 W Efficiency) (r37) | R10-1 | — | **Answered by R10-1** (C66): fast power-down, 6.4 → ~1.8 W, stacks powered. Efficiency ledger ~2.5-3.0 W (C70-C74). |
| Q15 (06E-M ≥10× retention) (r37) | R4-4 | — | Same requirement as tile-tech question 0, and now #1 in the top 10 (route to V1's 0.8 W, C75). One answer serves both. |
| Q18 package power: 48 V A4 + R4-5 IVR (r35, r37) | R4-5 | Their chain 94.6 % (98.6 °C, 2 kW) vs my R4-5 alone 97 % at ZAM 42 TB/s (100.7 °C, C67; a different load) | **Consistent.** The 48 V chain is dock-only. My IVR bypass (C39) applies on battery, where the 48 V stage isn't used, so the two don't conflict. |
| Merges into tile-tech (r35, r49): C4→IO3, C5→Z3, C9→W1, C10→I2, TH1→T4, XB1→DS1/DS2 | — | Every target ID exists in INDEX. | **OK.** |
| Q21 XB2 AV2 vs VDC-6P (r37) | C8 | — | Unchanged; Francis's choice. |
