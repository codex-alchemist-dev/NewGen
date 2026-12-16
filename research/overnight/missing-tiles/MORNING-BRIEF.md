# Morning brief: tiles Eventide may be missing (overnight, Dec 15-16)

Product research, not V2. **All proposed; Francis decides.** Detail: `MORNING-BRIEF-APPENDIX.md`.

V1 tech (Xeon accelerators, TME-MK, Key Locker, Connected Standby, Refresh On Demand) is not re-proposed.

**Start here (r42, r45, r61):** question 17 → B1, then A2, then C7 → MF4. That set plus TH2, A3+MF1, AUD1 and ST4+ST5 costs Atom ~3.4 mm², X9 ~14 mm², no new tile; A3's agents must sleep with their tiles (r60); docked, MF1 skips armed V8 cores; TH2 gates the ramp (r61-70).

## Top proposals
1. **On-package 48 V power delivery (A4):** 2 kW ≈ 2,500 A at 0.8 V; ~84 balls instead of ~5,000. Chained with tile-tech IVR R4-5: 94.6 %, ~44 A in, 98.6 °C (r35).
2. **Memory tagging in ECC bits (B1):** 0.66 mm²; no capacity cost at SEC-DED, ~10 % with chipkill (Q17, r40). Kache carries the tags at zero area via a line-wide TEC-QED code; IGZO refresh for 12 GB is ~50 mW (21-184), as cheap in-array refresh plus a correcting scrub, sized from the measured tail (r63, r86-88: ~0.6 % of 594H Efficiency at idle temperatures). Phones and i500: Q17e.
3. **KV eviction + placement in Kache gain-cell tiers (C1, extends the kept XMX5 paged FP4 KV engine):** 8B @128k 732 → 1,500 tok/s (2.05×) and 84 → 42 mJ/token; 70B 1.3×.
4. **ZAM row-grain activation (H1):** ~6-10 W saved at V1 rates, ~36-38 W at 2 kW.
5. **PQC engine (C2):** merged into tile-tech EGP (r31).
6. **Phone positioning + radios (G1/U1/N1):** V1's Killer S1 has no GNSS, UWB or satellite (NTN half = tile-tech W2); ~3-4 mm².
7. **In-chassis camera ports (CAM1):** V1 ingests sensors over USB-C / Thunderbolt; 4 phone sensors need ~55 Gbps.

## Fit and families
- **Locked X9 (B6c):** all 4 new tiles fit existing slack. 2 kW: 101 °C on top, or 91 °C budget-held (CPU+GPU −11-16 % watts).

## By area (one line each)
- **I/O + Xeon:** CXL dock memory = tile-tech IO3 (C4 merged, r41); Xeon order A1 > C3; RAS bundle.
- **Phones:** Connected Standby budget ~19 → ~10 mW (PH1); cold boot ~262 → ~59 ms via UFS 5.0 inline hashing; skin-aware throttle; brownout limit.
- **Camera/audio:** S-Log3, APV, night denoise, speaker protection. **Wireless:** Thread, NFC, iSIM.
- **Storage:** decoder IP for the 97 Druid-only SKUs (ST1b; the P2P path is tile-tech IO4); inline crypto + crypto-erase (ST4/5); hibernate reserve (ST3).
- **Power:** dual-EPR input (one 240 W EPR leaves ~19 W to charge X9, PW1); DrGaN stages, ~99 W saved at 2 kW (PW2); fuel gauge → brownout limit (PW5).
- **Thermal:** online TIM/dock resistance, skin limits, noise-masked fan (TH2-4).
- **Test:** in-field scan on idle cores (MF1); trace hub triggered by the Jank Ledger (DBG1, r69); RMA black box. KGD dropped (FOveros 2.0 V2 decided it).
- **Cross-NewGen:** CRT-VR "scan silicon" = tile-tech DS1/DS2; AV2 for XCD-LED (XB2, vs tile-tech VDC-6P); α0 Hexa RAW into IPU 8.2 (XB4); wH105 audio (XB6).
- **Package fit:** adds are +7 % on Atom, ~1-2 points on Core Ultra. Atom needs a 3-level stacked 12 × 10 mm build (~63 %). U9 HX fits 35 × 30 mm only with a taller ZAM stack + 4-tier Kache. Xeon X7 ≤62 %, X9 76 %.


- **Day budgets (rounds 19-22):** phone −7 to −10 % of the pack, led by H2 and CAM1. Laptop (594H) −11 to −13 %, led by sleep refresh: 06E-M ≥10× JEDEC retention cuts ZAM sleep 10×, data kept. X9: sleep is 28 % of the pack; that fix saves 25 %. Docked X7: C1 + C5 make 70B serving 5.1× faster; PW2 + A4 return ~7-8 % of the ceiling. All levers (r27): X9 day 133 % -> 99 % of the pack; 594H heavy 106 %.

**Full ranking (53 live; 10 merges into tile-tech, 7 whole + 3 partial, r31-r41):** `ranking/23-CONSOLIDATED-RANKING.md`; V2 cross-check `ranking/24-V2-CROSSCHECK.md`. Top 5: B1, TH2, A3+MF1, G1, MF4.

## Withdrawn overnight
Doze, A2's standby %, panel self-refresh (in V1/V2), and loop 2's three.

## Questions for Francis
1. C1 logic in the Kache tier stack? 2. DLB in the HWTD for every family, or Xeon only? 3. Xeon-only tiles (C3, A1)? 4. A UCIe partner-chiplet port on the photonic base? 5. Spare ZAM die per stack? 6. Phone chassis ≤3.3 K/W (Ceraluminesium back)? 7. Night denoise on IPU or LPNPU? 8. Claim "Wi-Fi 8 ready" (tile-tech W1)? 9. Battery reserve so TB-memory SKUs always finish hibernating (X9 2 TB: 83 s, ~0.9 Wh)? 10. Decoder IP for the 97 Druid-only SKUs (ST1b)? 11. XCD-LED link: AV2 over iDP 1.0, or add eDP 2.5 (XB2)? 12. Atom package as a 3-level stack? 13. U9 HX: one taller ZAM stack + 4-tier Kache, or a bigger package than 35 × 30 mm? 14. On-battery gaming power for 599HF/594H (V1 lists charger only)? 15. Require 06E-M ZAM ≥10× JEDEC retention? If not: skip refreshing empty arrays? 16. X9 ZAM idle (6.4 W) exceeds V1's 5.7 W Efficiency: low-power idle, or 5.7 W excludes memory? New 17-22 (17 = memory ECC + tag placement per family, sub-choices a-f; power chain, panel watts, phone D390, XCD-LED codec, 14A-E NVM): `round37/47-QUESTIONS-FOR-FRANCIS.md`.
