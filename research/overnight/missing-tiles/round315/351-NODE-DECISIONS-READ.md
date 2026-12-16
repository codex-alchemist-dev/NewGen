# 351 · Full read of 06E DECISIONS.md (66 lines) + 04A DECISIONS-LOG.md (115 lines), round 315

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

Read line by line on origin/v2-docs. Items already in FRANCIS-DECISIONS.md (r314) are skipped. Proposed only; Francis decides.

## 06E
| Decision | Research row | Effect |
|---|---|---|
| Thread Director (8 cores) and IPU 8.2 on 06E | CAM3-4, CAM5, XB4 (IPU items) | node of the host only; none |
| Retention flip-flops resume < 10 µs, hold < 1 µW per always-on island (temperature not yet stated) | PH1, C7 | **supports PH1**: always-on islands cost ~µW, so PH1's budget is dominated by the modem and ZAM, as r311 said. C7 (MRAM retention for non-06E tiles) stays a node-lock question |
| Idle leakage −61% vs 14A; standby leakage at 0.30 V/25 °C plus 85 °C | PH1 | basis; none |
| Certifications: JESD47, AEC-Q100, ENERGY STAR, EPEAT, Intel Evo | none | none |
| Resonant clock mesh with per-cluster gating | none | none |
| Lunar Eclipse V2 max turbo 5.0 GHz; IPC +22% | none | none |
| Open: perf/W baseline, 9-wide window | none | none |

## 04A
| Decision | Research row | Effect |
|---|---|---|
| **Ageing and droop monitors guarding Frame-Time Lanes, Razor-style timing-error detection** (approved Dec 16 02:31) | A3+MF1, DBG1 | A3's "kept ageing monitors" basis now has a named 04A form (Razor). In-field scan/KAT still new. None |
| E1 deep-trench capacitance per tier; E2 staggered tier wake-up | PW5+PH5 (brownout current limit) | E2 limits wake-up inrush per rail, a neighbour of PW5's brownout limit at the battery. Different layer; none |
| **Dropped by Francis: tier repair and redundancy, spare SRAM rows** | R1-R7, A3+MF1 | consistent with Francis's 30-year rule (no spares that cost area). R1-R7's remaining parts (poison containment, chipkill ZAM ECC) are not spares; A3 fences on failure only. None |
| HNPU 256 TOPS, 32 MB carried from V1 | P3 | basis |
| Composite spreader, GaNSi, inter-tier heat channels | TH2, TH1=T4 | more paths to measure; none |
| Low-thermal-budget upper tiers; Bi/Sb contacts; 2D CFET | none | none |
| 10 GHz V8 burst (Solar Eclipse feature) | PW5+PH5 | burst current is what the brownout limit protects; supports PW5, no re-score |

**Result:** no drops or re-scores. Two supports (PH1 from the 06E retention-flop figures; PW5+PH5 from the 10 GHz burst and staggered wake), one consistency check (Francis dropped tier spares; no research row depends on spares). Top 10 unchanged.
