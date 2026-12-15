# Morning brief: tiles Eventide may be missing (overnight, Dec 15-16)

Product research, not V2 or pages. **Every item is proposed; Francis decides.** Detail: `MORNING-BRIEF-APPENDIX.md`; sources: `SOURCES-VERIFICATION.md`. Branch `claude/project-thread-5llci9`, `research/overnight/missing-tiles/`.

**V1 covers more than it first looks** (Xeon accelerators, TME-MK, Key Locker, Connected Standby, refresh-on-demand below 1 Hz are all on V1 pages), so none of those is re-proposed.

## Top proposals
1. **On-package 48 V power delivery (A4):** 2 kW ≈ 2,500 A at 0.8 V; ~84 balls instead of ~5,000. +2.8 °C; +2.5-8 % V8 burst.
2. **Memory tagging in ECC bits (B1):** 0.66 mm², zero capacity cost.
3. **KV eviction + placement in Kache gain-cell tiers (C1, extends the kept XMX5 paged FP4 KV engine):** against the kept engine, 8B @128k 732 → 1,500 tok/s (2.05×) and 84 → 42 mJ/token; 70B 1.3×.
4. **ZAM row-grain activation (H1):** ~6-10 W saved at V1 rates, ~36 W at 2 kW.
5. **PQC engine in the PSM (C2):** 0.4 mm².
6. **Phone positioning + radios (G1/U1/N1):** V1's Killer S1 has no GNSS, UWB or satellite; ~3-4 mm² 14A-E.
7. **In-chassis camera ports (CAM1):** every V1 SKU ingests sensors over "native USB-C / Thunderbolt"; 4 phone sensors need ~55 Gbps.

## Fit and families
- **Locked X9 (B6c):** all 4 new tiles fit existing slack. 2 kW: 101 °C on top, or 91 °C budget-held (CPU+GPU −11-16 % watts).
- **Families:** phones gain most candidates at almost no area; only Xeon needs new tiles.

## By area (one line each)
- **I/O + Xeon:** CXL is the real gap; Xeon order C4 > A1 > C3 (C3 = Lightmatter L200-class, 8-17× V1 UPI); RAS: poison, patrol scrub, chipkill ZAM ECC, lockstep HWTD root, FOveros retry.
- **Phones:** Connected Standby budget ~19 → ~10 mW (PH1); cold boot ~262 → ~59 ms via UFS 5.0 inline hashing; skin-aware throttle; brownout limit.
- **Camera/audio:** genlock, S-Log3, APV, night-video denoise, speaker protection, haptics. **Wireless:** Thread, NFC, iSIM in the PSM; Wi-Fi 8 fits Killer.
- **Storage:** P2P storage → the approved Elementalist decompression engine, same decoder IP for the 97 non-Elementalist SKUs (ST1); inline crypto + crypto-erase (ST4/5); guaranteed-hibernate battery reserve (ST3).
- **Power:** one 240 W EPR leaves ~19 W to charge X9 → dual-EPR (PW1); DrGaN into A4's 48 V stage, ~99 W saved at 2 kW (PW2); fuel gauge → brownout limit (PW5).
- **Thermal:** virtual hotspots (TH1); online TIM/dock resistance from power steps (TH2); skin limits (TH3); fan masked under room noise (TH4).
- **Test:** in-field scan on idle cores (MF1, extends 06E Island Sense Mesh); trace hub; RMA black box. KGD + photonic test access dropped: FOveros 2.0 V2 already decided them (my yield maths, ~62 % → ~99.5 % good X9 packages, supports it).
- **Cross-NewGen:** CRT-VR names Eventide its "scan silicon" → Puretone + Skip-Scan feeder (XB1); XCD-LED expects AV2 over eDP 2.5 → display-stream AV2, ~6.9:1 on new frames (XB2); α0 Hexa RAW into IPU 8.2 (XB4); wH105 Wi-Fi 7 direct audio (XB6).
- **Package fit:** adds are +7 % on Atom, ~1-2 points on Core Ultra. V1's own Atom tiles (~130-145 mm²) need a stacked 12 × 10 mm build (3-level, nodes kept, ~63 %). Core i500 fits easily; U9 HX (E1080) fits 35 × 30 mm only with one taller ZAM stack + 4-tier Kache (~82-84 %). Xeon X7 ≤62 %, X9 on B6c 76 % with every add (C8 withdrawn). ±30 % area sweep: all hold except U9 HX (64–103 %).

- **2032 horizon (speculative):** mostly extensions of kept decisions: quantum seed for the kept per-domain TRNG + chip QKD to the dock (OX4; 20 Mbps-class QRNG covers X9 seed demand), the kept p-bit blocks coupled into one package fabric (OX2), the approved clock-energy recovery extended to always-on logic (OX5). New: in-package gas sensing feeding GNA, 0.16 mW always-on (OX3); photonic tensor tile (OX1).

- **Phone day (round 19, Atom Ultra 599HF, 18.5 Wh):** typical day 12.7 Wh, heavy day 27.7 Wh (display 42-54 %). All proposals −7 % typical / −10 % heavy (~40-60 min screen-on); biggest grounded movers H2 LPDDR6-PIM (LLM) and CAM1 camera ports. No proposal targets phone gaming energy.

- **Loop 2 (round 18):** 3 withdrawn (6G front end, ruby thermometer, CGRA tile); ZAM-base-die GEMV now extends a kept decision (power-matched, ~3.2× 70B decode); event-vision shrinks to a sensor port + binner (36 µW sensor); Wi-Fi 8 has shipping silicon.

**Full ranking (~54 live, each marked New / Extends a kept V2 decision):** `ranking/23-CONSOLIDATED-RANKING.md`, cross-check in `ranking/24-V2-CROSSCHECK.md`. My top 5: B1, C2, A3+MF1, C6, TH2.

## Withdrawn overnight
"Doze" (V1 has Connected Standby), A2's standby %, panel self-refresh (V1 has Refresh On Demand), and ST1 as a separate engine (Elementalist V2 has one).

## Questions for Francis
1. C1 logic in the Kache tier stack? 2. DLB in the HWTD for every family, or Xeon only? 3. Xeon-only new tiles (C3, A1) in the product? 4. A UCIe partner-chiplet port on the photonic base (reuses the approved 14A-E UCIe)? 5. Spare ZAM die per stack? 6. Phone chassis ≤3.3 K/W (Ceraluminesium back)? 7. Night-video denoise on the IPU's neural fabric or the LPNPU? 8. Claim "Wi-Fi 8 ready" (shipping silicon, standard due 2028)? 9. Keep a battery reserve so TB-memory SKUs always finish hibernating (X9 2 TB: 83 s, ~0.9 Wh)? 10. Should the 97 Druid-only SKUs (all but Xeon and Core Ultra HX) get the decoder IP (ST1b)? 11. XCD-LED link: AV2 payload over iDP 1.0, or add the eDP 2.5 the XCD-LED page names (XB2)? 12. Atom package as a 3-level stack with nodes kept? 13. U9 HX: one taller ZAM stack + 4-tier Kache, or a bigger package than 35 × 30 mm? 14. What does the 599HF run on battery while gaming (V1 lists Balanced/Performance on charger only)?
