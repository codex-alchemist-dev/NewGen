# Round 97: MF4 assumption audit (signed RMA black box)

Proposed research, not decided. Francis decides. G = grounded, A = assumption, S = speculative.

MF4 (round 13): a 256 KB ring of fault and crash records, signed and read out-of-band through CSME/PSM for RMA. Q22: it needs NVM in the PSM, about 0.19 mm², and holds ~111 days of logs. 14A-E's kept roster lists only OTP/eFuse.

| # | Assumption | Label | Check | Changes the verdict? |
|---|---|---|---|---|
| 1 | Production eMRAM exists at ~10 Mb/mm² | **G** | Intel 22FFL MRAM: 0.0486 µm² cell, **10.6 Mb/mm²** macro, "production-ready", >99.9 % bit yield (WikiChip on ISSCC 2019). 256 KB = 2 Mb → **0.19 mm²**, matching round 13 | No: the area is grounded |
| 2 | Retention at Tj 105 °C | **G** | 22FFL: 10-year retention across −40 to 105 °C, and 10 years at 200 °C. TSMC/NXP 16 nm FinFET eMRAM: 20 years at 150 °C | No |
| 3 | Endurance vs log writes | G + A | 22FFL 10^6 writes; TSMC 16 nm "up to one million". A 256 KB ring filled in ~111 days rewrites each byte ~33 times in 10 years. Even a fault storm that wraps it **daily** is ~3,650 writes | No: >270× margin at daily wrap |
| 4 | Write speed for crash capture | G | 22FFL write <1 µs per word. A brownout-time record of ~1 KB takes ~0.1-1 ms with a modest write-buffer width (A); PH5's brownout hold-up has to cover that | Small: this ties MF4 to PW5/PH5's hold-up time, already linked in round 13 |
| 5 | MRAM can sit on the PSM's node | **A, open (Q22)** | Intel has eMRAM on 22FFL, not on 14A-E. The routes are BEOL eMRAM ported to 14A-E (S), the kept 06E ferroelectric (Vault Ferro) stack (S), or a tiny 22FFL-class NVM die bonded through FOveros 2.0 (S) | **This is the one real unknown.** It is Francis's Q22 call, not a physics blocker |
| 6 | Signing and out-of-band read through CSME/PSM | G (pattern) | V1's PSM = Pluton 2.1 + EGP dual root (kept). Signed logs follow the existing root-of-trust pattern | No |
| 7 | Magnetic immunity near the dock's magnets | A | The thermal-gate dock closes magnetically (coordinator design). STT-MRAM is field-sensitive. Shielding or distance in the PSM is assumed | Small. Flag: put the PSM/MRAM away from the dock magnets, or use the ferroelectric route, which is field-immune |

## Verdict
MF4's physics and area are grounded on Intel's own production eMRAM. The only open item is which node hosts the NVM (Q22), which is Francis's call. New small flag: dock magnets vs STT-MRAM (#7), which leans Q22 toward the ferroelectric route on docked SKUs, or toward shielding. **Confidence stays 0.9. No re-rank.**

## Edits
- HANDOFF: the Q22 line now cites the 22FFL fit; a TH2 line was added from round 96; one line tightened (707 words).
- SOURCES entry. Q22's text already names the 22FFL precedent and both routes. The dock-magnet flag is recorded here and in the appendix.
