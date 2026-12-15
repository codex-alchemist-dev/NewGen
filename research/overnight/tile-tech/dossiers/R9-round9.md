# Round 9: checking proposals that had no check (batch 1)

Status: all PROPOSED. Script sims/round9_batch1.py (+ .out.txt). A = assumption.

| Check | Item | Result | Verdict |
|---|---|---|---|
| C45 | K4 Still Kache | Holding 4 GB as SRAM costs 4-41 W, which is over the whole 0.5 W Supersaver floor. Holding it in the decided IGZO 2T0C tiers costs ~0.02 mW of refresh (cells only; peripheral leakage A, mW-class). | Holds, **as a policy on the decided tier tech**: on Supersaver entry, flush the SRAM hot tier into IGZO and keep only the IGZO tiers alive. Battery. |
| C46 | E1 Live GPU handoff | A 4K frame's state (~464 MB) moves in 0.46 ms at 1 TB/s and 0.04 ms at 10.5 TB/s. Resources already in the shared ZAM pool need no copy; only on-die caches and bin buffers flush (<0.1 ms). | Fits one 120 Hz frame with ~95% spare. Battery. |
| C47 | D2 per-core LDO rails | LDO efficiency = Vout/Vin: 75% at 0.8→0.6 V, 94% at 0.8→0.75 V. | Use only as a 50-100 mV trim under a shared rail, not as per-core DVFS. Narrowed. |
| C48 | A3 Razor guardband reclaim | 5% / 10% margin removed gives −10% / −19% dynamic energy, or about +8% / +15% clock (A: f ∝ V^1.5). | Holds (precedent: Razor, Intel resilient circuits). Both. |
| C49 | IO1 PCIe 7.0; IO3 CXL dock memory | x16 is ~248 GB/s per direction. CXL.mem is ~190-270 ns vs ZAM ~100 ns (A). | PCIe 7.0 fine. CXL dock memory is a capacity tier, not a bandwidth tier. Dock. |
| C50 | N3 prefill on HNPU, decode near ZAM | 8B model, 4k-token prompt = 66 TFLOP: 0.66 s at 100 TOPS effective, 0.13 s at 500. Decode is bandwidth-bound (~250 tok/s at 1 TB/s). | Split is sound. Both. |
| C51 | S5 Sweet Spot Follow | 2×2 crosstalk-cancellation filters at 512 taps = ~98 MMAC/s, updated from 60 Hz head tracking. | Trivial on Klangkerne. Both. |
| C52 | A3' Ember Link | 1 Gbps of control traffic on copper at 1-2 pJ/bit = 1-2 mW. | Fits the Supersaver floor; matches the V1 "copper for control" rule. Battery. |
| C53 | F3 Comb Clock | A comb-locked clock has fs-class jitter (A, ~10 fs) vs ~1-2 ps on electrical trees. At 5 GHz that is 0.005% of a period. | Holds; the gain is jitter margin, not power. Both. |
| C54 | DS4 iDP-O optical link | 8K at 240 Hz and 4K at 1,000 Hz (30 bpp raw) both need ~240-250 Gbps. | Beyond copper DP80 without DSC; an optical link is justified. Dock. |

Still unchecked after batch 1: A2, B1-B3, C2, D1, T1, T3, A1', L1/L2, K2, K3, Z1, Z3-Z7, R3-3, E2, E3, N4-N8, I1-I4, B1'-B3', DS1-DS3, S2-S4, F2/F4/R3-5, F5. Batch 2 next.
