# Morning brief: tiles Eventide may be missing (overnight, Dec 15-16)

Product research, not V2. **Every item is proposed; Francis decides.** Detail: `MORNING-BRIEF-APPENDIX.md`.

V1 already covers Xeon accelerators, TME-MK, Key Locker, Connected Standby and Refresh On Demand; none is re-proposed.

## Top proposals
1. **On-package 48 V power delivery (A4):** 2 kW ≈ 2,500 A at 0.8 V; ~84 balls instead of ~5,000. With tile-tech's on-package IVR (R4-5) as one chain: 94.6 %, ~44 A in, 98.6 °C (r35).
2. **Memory tagging in ECC bits (B1):** 0.66 mm², zero capacity cost.
3. **KV eviction + placement in Kache gain-cell tiers (C1, extends the kept XMX5 paged FP4 KV engine):** against the kept engine, 8B @128k 732 → 1,500 tok/s (2.05×) and 84 → 42 mJ/token; 70B 1.3×.
4. **ZAM row-grain activation (H1):** ~6-10 W saved at V1 rates, ~36-38 W at 2 kW.
5. **PQC engine in the PSM (C2):** 0.4 mm²; merged into tile-tech's EGP item (r31).
6. **Phone positioning + radios (G1/U1/N1):** V1's Killer S1 has no GNSS, UWB or satellite; ~3-4 mm² 14A-E.
7. **In-chassis camera ports (CAM1):** every V1 SKU ingests sensors over "native USB-C / Thunderbolt"; 4 phone sensors need ~55 Gbps.

## Fit and families
- **Locked X9 (B6c):** all 4 new tiles fit existing slack. 2 kW: 101 °C on top, or 91 °C budget-held (CPU+GPU −11-16 % watts).

## By area (one line each)
- **I/O + Xeon:** CXL is the real gap; Xeon order C4 > A1 > C3; a RAS bundle.
- **Phones:** Connected Standby budget ~19 → ~10 mW (PH1); cold boot ~262 → ~59 ms via UFS 5.0 inline hashing; skin-aware throttle; brownout limit.
- **Camera/audio:** S-Log3, APV, night denoise, speaker protection, haptics. **Wireless:** Thread, NFC, iSIM; Wi-Fi 8 fits Killer.
- **Storage:** decoder IP for the 97 Druid-only SKUs (ST1b; the P2P path is tile-tech IO4); inline crypto + crypto-erase (ST4/5); hibernate reserve (ST3).
- **Power:** dual-EPR input (one 240 W EPR leaves ~19 W to charge X9, PW1); DrGaN stages, ~99 W saved at 2 kW (PW2); fuel gauge → brownout limit (PW5).
- **Thermal:** online TIM/dock resistance, skin limits, noise-masked fan (TH2-4; TH1 = tile-tech T4).
- **Test:** in-field scan on idle cores (MF1); trace hub; RMA black box. KGD dropped (FOveros 2.0 V2 decided it).
- **Cross-NewGen:** CRT-VR's "scan silicon" = tile-tech DS1/DS2; display-stream AV2 for XCD-LED (XB2, competes with tile-tech VDC-6P); α0 Hexa RAW into IPU 8.2 (XB4); wH105 direct audio (XB6).
- **Package fit:** adds are +7 % on Atom, ~1-2 points on Core Ultra. V1's Atom tiles (~130-145 mm²) need a 3-level stacked 12 × 10 mm build (~63 %). U9 HX fits 35 × 30 mm only with one taller ZAM stack + 4-tier Kache (~82-84 %). Xeon X7 ≤62 %, X9 76 %. ±30 % sweep: all hold except U9 HX.

- **2032 horizon (speculative):** mostly extensions of kept decisions (OX2, OX4, OX5). New: gas sensing into GNA at 0.16 mW (OX3); photonic tensor tile (OX1).

- **Day budgets (rounds 19-22):** phone −7 to −10 % of the pack, led by H2 and CAM1. Laptop (594H) −11 to −13 %, led by sleep refresh: 06E-M ≥10× JEDEC retention cuts ZAM sleep 10×, data kept. X9: sleep is 28 % of the pack; that fix saves 25 %. Docked X7 (1,100 W, ~80-87 °C peak): C1 + C5 make 70B serving 5.1× faster (−28 %); PW2 + A4 return ~7-8 % of the ceiling. Summary: `round22/34-DAY-BUDGETS-SUMMARY.md`. All levers (r27): X9 day 133 % -> 99 % of the pack; 594H heavy 106 %.

- **Loops 2-3 (r18, r31):** ZAM-base-die GEMV = tile-tech Z3 (~3.2× 70B decode); event vision shrinks to a port + binner.

**Full ranking (~44 live after 10 merges into tile-tech, r35+r41):** `ranking/23-CONSOLIDATED-RANKING.md`, cross-check in `ranking/24-V2-CROSSCHECK.md`. My top 5 (after loop 3, r31): B1, TH2, A3+MF1, G1, MF4. Unblocks most (r42): A2 (4 items) and question 17 (3).

## Withdrawn overnight
Doze, A2's standby %, panel self-refresh (already in V1 or V2), plus the 3 from loop 2; 10 merged into tile-tech (r31-35, r41).

## Questions for Francis
1. C1 logic in the Kache tier stack? 2. DLB in the HWTD for every family, or Xeon only? 3. Xeon-only new tiles (C3, A1) in the product? 4. A UCIe partner-chiplet port on the photonic base? 5. Spare ZAM die per stack? 6. Phone chassis ≤3.3 K/W (Ceraluminesium back)? 7. Night denoise on IPU or LPNPU? 8. Claim "Wi-Fi 8 ready" (tile-tech W1)? 9. Keep a battery reserve so TB-memory SKUs always finish hibernating (X9 2 TB: 83 s, ~0.9 Wh)? 10. Decoder IP for the 97 Druid-only SKUs (ST1b)? 11. XCD-LED link: AV2 over iDP 1.0, or add eDP 2.5 (XB2)? 12. Atom package as a 3-level stack? 13. U9 HX: one taller ZAM stack + 4-tier Kache, or a bigger package than 35 × 30 mm? 14. On-battery gaming power for 599HF/594H (V1 lists charger only)? Context: `round28/` (heavy phone day fits ~42-67 min of gaming). 15. Require 06E-M ZAM ≥10× JEDEC retention? If not: skip refreshing empty arrays? 16. X9 ZAM idle (6.4 W) exceeds V1's 5.7 W Efficiency: low-power active idle, or does 5.7 W exclude memory? New 17-21 (chipkill ECC, power chain, panel watts, phone D390, XCD-LED codec): `round37/47-QUESTIONS-FOR-FRANCIS.md`.
