# Round 248: C7 third pass (NV flop state for 04A and 14A-E tiles)

Item: C7, rank 48, value 0.54, conf 0.6. Second pass: round194/205. Framing kept: on 06E C7 adds nothing (Francis's kept 06E ferroelectric NV flops); C7 is only the extension to 04A and 14A-E tiles.

## Movable assumption
HZO endurance ~10^10 cycles (A in r103/r194). That number decides whether NV flops can save on every power cut (C7's value) or only on deep cuts (r103's ~100 saves/day rule for eMRAM).

## Fresh source (G, slide deck)
Laurent Grenouillet (CEA-Leti), SEMI event deck, Nov 2026 (04_Laurent_Grenouillet.pdf), fetched:
- 22 nm 1T-1C FeRAM sub-array (S. Martin et al., VLSI 2026): **"> 10[^?] cycling endurance demonstrated"**. The exponent was lost in text extraction; the slide most likely reads >10^10. A/G.
- **Array operation down to 1.2 V** (VLSI 2026).
- 0.047 µm2 bitcell (~2.5x denser than SRAM); 3D FeCap 0.0028 µm2 at 17:1.
- 125 °C retention on a 130 nm array (Okuno, VLSI 2020; no duration).

## What it changes
- Endurance >10^10 (if the exponent is as read) at 1.2 V on a production-style BEOL stack moves HZO endurance from A toward G. At one save per power cut, even 10^5 cuts/day for 30 years is ~10^9, inside 10^10. So the r103 "deep cut only" cap does not apply to an HZO stack.
- **Reliability rule (Francis, 16 Dec: 30-year life):** 30 years x 365 x 10^4-10^5 cuts/day = 10^8-10^9 cycles. Inside >10^10, so C7 on HZO meets the 30-year design life with no derating. G (arithmetic) / A (exponent).
- 1.2 V write is above 04A's ~0.3-0.5 V logic rails: NV flops need a local write boost, which is a small area add (A).
- No re-rank. Conf stays 0.6 because Q22 (one NVM for MF4 + C7) is still Francis's call. Lean unchanged: HZO.
