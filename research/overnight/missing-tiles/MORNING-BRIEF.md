# Morning brief: tiles Eventide may be missing (overnight, Dec 15-16)

Product research, not V2 or pages. **Every item is proposed; Francis decides.** Detail: `MORNING-BRIEF-APPENDIX.md`; sources: `SOURCES-VERIFICATION.md`. Branch `claude/project-thread-5llci9`, `research/overnight/missing-tiles/`.

**V1 covers more than it first looks** (Xeon accelerators, TME-MK, Key Locker, Connected Standby, refresh-on-demand below 1 Hz are all on V1 pages), so none of those is re-proposed.

## Top proposals
1. **On-package 48 V power delivery (A4):** 2 kW ≈ 2,400 A; ~84 balls instead of ~5,000. +2.8 °C; +2.5-8 % V8 burst.
2. **Memory tagging in ECC bits (B1):** 0.66 mm², zero capacity cost.
3. **LLM context engine on Kache gain-cell tiers (C1):** 8B @128k 289 → 1,240 tok/s.
4. **ZAM row-grain activation (H1):** ~6-10 W saved at V1 rates, ~36 W at 2 kW.
5. **PQC engine in the PSM (C2):** 0.4 mm².
6. **Phone positioning + radios (G1/U1/N1):** V1's Killer S1 has no GNSS, UWB or satellite; ~3-4 mm² 14A-E.
7. **In-chassis camera ports (CAM1):** every V1 SKU ingests sensors over "native USB-C / Thunderbolt"; 4 phone sensors need ~55 Gbps.

## Fit and families
- **Locked X9 (B6c):** all 4 new tiles fit existing slack. 2 kW: 101 °C on top, or 91 °C budget-held (CPU+GPU −11-16 % watts).
- **Families:** phones gain most candidates at almost no area; only Xeon needs new tiles.

## By area (one line each)
- **I/O + Xeon:** CXL is the real gap; Xeon order C4 > A1 > C3 > C8; RAS adds poison, patrol scrub, chipkill ZAM ECC, lockstep HWTD root, FOveros retry.
- **Phones:** phone budget inside V1's Connected Standby ~19 → ~10 mW (PH1); verified cold boot ~262 → ~59 ms via UFS 5.0 inline hashing; skin-aware throttle; brownout limit.
- **Camera/display/audio:** genlock, S-Log3 preset, APV codec, night-video denoise, speaker protection, haptics. Display and most audio already covered by V1.
- **Wireless:** Thread, NFC + integrated SIM in the PSM. Wi-Fi 8 fits Killer; 6G horizon only.
- **Storage:** P2P storage → GPU path feeding the already-approved Elementalist decompression engine, plus the same decoder IP for the 97 SKUs with no Elementalist tile (ST1; Elementalist is on 6 Xeon + 4 Core Ultra HX); inline storage crypto + one-command crypto-erase (ST4/5); battery-backed persistence domain (ST3).

- **Power/charging:** one 240 W USB-C EPR runs X9 Performance but leaves ~19 W to charge → dual-EPR input (PW1); GaN from charger to A4's on-package 48 V stage via Intel DrGaN (PW2, ~99 W saved at 2 kW); charge-aware AFFINITY + bypass charging on phones (PW3/4, OPPO SUPERVOOC lineage); fuel gauge feeding the brownout limit (PW5).

- **Thermal sensing:** V1 already has per-core/per-tile DTS + a Thermal Monitor Mesh. Adds: virtual hotspot sensors (TH1), online TIM/VC/dock-contact resistance from power steps (TH2, also gates the 2 kW dock ramp), skin-temp limits (TH3), fan masked under room noise via GNA (TH4, up to ~45 % more cooling).

- **Test/debug/manufacturing:** V1 implies test ("factory-validated bin", ">98% tile yield") but never names it. Adds: in-field scan on idle cores (MF1), photonic IEEE 1838-style test access + known-good-die stage (MF2/3: a 24-tile X9 goes from ~62 % to ~99.5 % good packages), trace hub (DBG1), signed RMA black box (MF4).

- **Cross-NewGen (round 14):** CRT-VR names Eventide as its "scan silicon": Puretone mapper + Skip-Scan dot packer in the Display Engine (XB1, link carries ~4.9 % of a 24K field at 226 Hz). XCD-LED expects AV2 over eDP 2.5: display-stream AV2 encoder, ~6.9:1 on new frames at 1,200 Hz, repeats as skip frames (XB2). α0 Hexa RAW (6-ch, 2.42 GB/frame) into IPU 8.2 (XB4). wH105 Wi-Fi 7 direct audio + head pose (XB6).

- **Atom fit (round 15):** all proposed Atom adds = +9.8 mm² (+7 %), mostly inside existing tiles. The real constraint is V1's own 13-14 tiles (~130-145 mm² by X9-derived parts) on a 12 × 10 mm package (~89 mm² usable): Atom needs a stacked build, which V1 already uses (LPDDR6X, SoRT).

**Full ranking of all ~53 live proposals:** `ranking/23-CONSOLIDATED-RANKING.md`. My top 5 there: B1, C2, A3+MF1, MF2+MF3, TH2.

## Withdrawn overnight
"Doze" (V1 has Connected Standby), A2's standby %, panel self-refresh (V1 has Refresh On Demand), and ST1 as a separate engine (Elementalist V2 has one).

## Questions for Francis
1. C1 logic in the Kache tier stack? 2. DLB in the HWTD for every family, or Xeon only? 3. Xeon-only new tiles (C3, C8, A1) in the product? 4. UCIe partner-chiplet port over FOveros? 5. Spare ZAM die per stack? 6. Phone chassis ≤3.3 K/W (Ceraluminesium back)? 7. Night-video denoise on the IPU's neural fabric or the LPNPU? 8. Claim Wi-Fi 8 / "6G-ready"? 9. Battery-backed persistence with ~1 Wh hidden below 0 %? 10. Should the 97 Druid-only SKUs (all but Xeon and Core Ultra HX) get the decoder IP (ST1b)? 11. XCD-LED link: AV2 payload over iDP 1.0, or add the eDP 2.5 the XCD-LED page names (XB2)? 12. Atom package: 3-level stack keeping nodes, or Atom-only re-node of 14A-E digital to 06E?
