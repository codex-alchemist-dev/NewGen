# Round 4: second-tool checks and refinements

## R4-1 · V8 Redline holds in the HotSpot grid model (C14)
- The grid model gives +6.7 K overshoot at 1 ms against +6.8 K in the block model. The firing order changes peak temperature by at most 0.8 K. Nothing changes from round 2.

## R4-2 · Kache compression in two levels (refines K6, check C15)
- **Hot SRAM tier:** BDI + zero-value bitmap per 64 B line, at single-cycle decode. Mixed data gives ~1.2–1.5×, and the gain comes mostly from index and sparse buffers.
- **IGZO tiers:** 1 KB-block LZ-class compression, since the cold tiers already pay extra latency. Mixed data gives ~2.8×: code ~1.6×, heaps ~3×, index ~4.7×, sparse buffers ≫10×. Blocks line up with the 2 KB sector pages of K1.
- **Effective capacity:** for compressible game and OS data, the 4 GB looks like ~8–10 GB (indicative). Quantized AI weights stay ~1.0×.
- **Verdict: PROPOSED (refined).** Precedent: BDI (PACT 2012), ZVC, and IBM z15 / Apple memory compression.

## R4-3 · Whisper NTV energy (check C17)
- McPAT shows energy per cycle halves by 0.6 V (0.48×). Below that the tool stops, and Intel's own Claremont NTV core (~4.7×) is the precedent.
- **Refinement:** Whisper NTV is for always-on Darkmont background work that doesn't care about latency, at ~0.4 V and a few hundred MHz.
  - The HWTD moves a thread back to the nominal V/f within µs when it becomes latency-critical (decided director-core path).
  - Inversa (06E) is the reason the low-clock leakage penalty stays small.
- **Verdict: PROPOSED.** The scale of the gain (~2–5×) is backed by a tool trend plus real silicon.

## R4-4 · Supersaver floor vs 2 TB ZAM (check C18)
- **The problem:** V1 says even the X9 "can AFFINITY down to 0.5–5 W", and gives 0.8 W for "reading on the train". The decided ZAM is 2 TB and never gated (Francis). At the floorplan's 0.161 W per stack in self-refresh, ZAM alone would draw 1.29 W.
- **Proposed route (keeps every V1 and decided number):**
  1. **Retention spec for 06E-M:** require ≥10× JEDEC retention at ≤45 °C. A laptop on battery is cool, and 06E-M is already defined as the low-leakage DRAM variant. ZAM self-refresh then falls to ~0.13 W.
  2. **Temperature-compensated self-refresh** on top (standard in LPDDR).
  3. **Still Kache:** in Supersaver the live working set sits in Kache's IGZO tiers, whose retention costs ~µW. ZAM then sees no traffic and stays in its deepest self-refresh.
  4. **HWTD Supersaver mode:** only the root director core stays on, at Whisper NTV. V1's "~2–3 W typical" is the busy figure.
- **Result:** ≈0.34 W SoC floor with ~0.16 W of margin.
- **For Francis/coordinator:** the 06E-M retention target. This is a requirement, not a change.
