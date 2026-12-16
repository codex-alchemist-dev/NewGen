# Round 103: C7 assumption audit (NV flop state for 04A and 14A-E tiles)

Proposed research, not decided. Francis decides. G = grounded, A = assumption, S = speculative.

C7 (round 1; narrowed in round 41): non-volatile retention of flop state on 04A and 14A-E tiles, so a tile can be fully power-cut with no retention supply. It extends Francis's kept 06E "Vault Ferro" ferroelectric NV flops (status E). SRAM-side retention is covered elsewhere: tile-tech L1, K4 and R2-IPU-1. It shares the 14A-E NVM requirement with MF4 (Q22).

| # | Assumption | Label | Check | Changes the verdict? |
|---|---|---|---|---|
| 1 | A few Mbit of flop state per tile, ~1 pJ/bit to save, ~4-8 µJ per cut (r41) | A | MTJ-NVFF literature: a VCMA-MTJ NVFF claims >342× lower backup energy per bit than the best STT/SHE NVFF (TCAS-II 2015). 1 pJ/bit is a mid-range STT figure | No |
| 2 | Restore is fast | **G** | ~2 ns restore (same paper) | No |
| 3 | Area overhead | **G** | NVFF cell up to ~1.3× a standard D flip-flop | No. Flops are a minority of tile area, so a ~1-3 % tile overhead (A) |
| 4 | **Endurance vs power-cut rate** | **G figures, not checked before** | endurance.out, over 10 years: retention-grade STT eMRAM (Intel 22FFL, 10^6) allows only **~274 cuts per day**. Endurance-tuned STT or HZO FeRAM at ~10^10 (A) allows ~32 per second. TI FRAM (>10^14, G) allows ~3×10^5 per second | **Yes. This shapes C7.** Ordinary power gating runs at many cuts per second and would wear out retention-grade MRAM within days. **Proposed rule:** C7 saves NV state only on deep power-cuts (Supersaver entry, Druid or tile power-cut, PSM shutdown), counted and capped at ≤~100 per day per tile. Shallow gating keeps classic retention latches on a tiny always-on rail. A high-endurance ferroelectric (FRAM-class) would lift the cap, which favours the HZO route in Q22 |
| 5 | Leakage saved per cut | A | Not re-derived. It depends on how long a tile stays cut versus the energy to save and restore. Break-even ≈ (save + restore energy) / retention-rail leakage | Small. With µJ saves against µW-mW retention leakage, break-even is ms to s, so the deep-cut-only rule is also the energy-sensible one |
| 6 | MF4 and C7 share one 14A-E NVM | A (Q22) | MF4's log needs retention (22FFL MRAM is ideal; round 97); C7 needs endurance | **New nuance for Q22.** The two uses favour different devices. eMRAM suits MF4; high-endurance ferroelectric suits C7. One ferroelectric stack could serve both (FRAM-class retention is fine for logs), so HZO becomes the better single answer if Francis wants one NVM |

## Verdict
C7 holds under a new rule: **NV save on deep power-cuts only, capped per day; shallow gating keeps retention latches.** That rule follows from grounded endurance figures, and it also turns Q22's default lean from eMRAM toward HZO ferroelectric if one NVM must serve both MF4 and C7. **Confidence stays 0.6** (it stays low because Q22 is open), no re-rank.

## Edits
- Q22's recommendation gets the C7 endurance note (see below). Update note on round41/51. SOURCES entry, appendix, README.

## Framing note (coordinator, after round 103)
On 06E tiles, C7 adds nothing new. It rides Francis's kept 06E ferroelectric NV flops (Vault Ferro, Dec 15 node round), which already supply endurance-grade NVM there. Tile-tech also moves L1 onto those flops. C7 is an **extension** of that decision to 04A and 14A-E tiles, not a re-proposal. Q22 is only about the 14A-E and 04A tiles. The deep-cut-only rule applies to those tiles if they use retention-grade MRAM. Reusing the kept ferroelectric stack there would remove the cap.

> **Update (round 194):** CEA-Leti (VLSI 2026) shows BEOL HZO FeRAM at 22 nm (two BEOL schemes, 0.047 µm2 1T-1C at 1.3 V, wake-up-free). That supports reusing the kept 06E ferroelectric stack as a BEOL module on 04A/14A-E tiles. Q22 lean to HZO is strengthened. Endurance is still A. No re-rank. See round194/205-C7-SECOND-PASS.md.
