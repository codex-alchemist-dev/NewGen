# Round 154: second pass on AUD1 (named capture path + multichannel AEC with a Klangkerne reference tap)

> **Update (round 208):** Third pass: Cadence HiFi 1 paper gives only relative gains (14-63 % energy vs HiFi 3); still no public pJ/MAC. Verdict rests on the ≥28x break-even margin. Rank 4 unchanged (round208/224).

Research only. Proposed; Francis decides. Not V2.

## Earlier work re-read
- r8: the original AUD1 item.
- r57: extended it.
- r98 (round98/103): assumption audit. It grounded the reference tap through Windows' loopback requirement, added a decorrelation requirement, and restated costs as phone 0.03-1.6 mW, 594H 0.08-4.2 mW, X9 0.12-6.3 mW at 2 pJ/MAC.

## A/S numbers AUD1 depends on
1. **2 pJ/MAC for the DSP/GNA datapath (A).** Every mW figure scales with it. **This is the weakest.**
2. Beamform 4 mics, ~49 MMAC/s (A, same basis).
3. Reference tap ~9 Mb/s (A, trivially small).
4. GNA 45 mW active (G, V1 figure).

## Fresh evidence (web, this round)
- Cadence's Tensilica HiFi product brief gives MACs per cycle: HiFi 1s 4, HiFi 3z up to 8, HiFi 4 up to 8, and HiFi 5s 16 (16x16). It publishes **no energy figure** (µW/MHz or pJ/MAC). Ceva-BX1's power data sits behind a login.
- **No public pJ/MAC for a shipping audio DSP was found**, so #1 stays A. Rather than search further, this round bounds the number.

## Break-even bound (own calculation)
AUD1's claim is that the capture path runs without waking an LPE core (~0.18 W, r57/r98). The MAC rates come from r98's upper figures at 2 pJ/MAC.

| Device | Upper MAC rate | Break-even energy vs. one awake LPE core | Power at 20 pJ/MAC (10x worse) |
|---|---|---|---|
| Phone | 0.8 GMAC/s | **225 pJ/MAC** | 16 mW |
| 594H | 2.1 GMAC/s | **86 pJ/MAC** | 42 mW |
| X9 | 3.15 GMAC/s | **57 pJ/MAC** | 63 mW |

- Any fixed-point audio DSP or NPU datapath on a modern node is far below 57 pJ/MAC. General-purpose CPU cores are in the tens to hundreds of pJ per operation, which is why offload exists (A, general knowledge). So the verdict holds even if 2 pJ/MAC is 10x optimistic.
- The real sensitivity is absolute battery cost on the phone. At 20 pJ/MAC the upper case is 16 mW during calls or recording. That is still small next to the ~1.3 W phone panel (r19-21), and it only applies while capturing.
- The upper figures assume time-domain NLMS. r98's partitioned frequency-domain filter is ~50x cheaper per pair, so the realistic cost is near the low end of each range.

## Verdict
- **Confidence kept at 0.9.** The weakest number (2 pJ/MAC) has a ≥28x margin to break-even (X9: 57 vs 2) and stays unpublished by vendors.
- Value 3.60, rank 4. The top 10 is unchanged. No change to MORNING-BRIEF.md or HANDOFF.md.
