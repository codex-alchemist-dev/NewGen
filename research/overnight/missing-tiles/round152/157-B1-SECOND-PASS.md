# Round 152: second pass on B1 (memory tagging in ECC bits, checked at the MC)

> **Update (round 205):** Third pass: ChkTag tag WIDTH = 4 bits is now grounded (Intel "x86: Simplifying LAM" patches, Feb-Apr 2026, LWN 1059658). Granule still A. Rank 1 unchanged (round205/220).

Research only. Proposed; Francis decides. Not V2.

## Earlier work re-read
- r31: the B1 widening.
- r40: chipkill + tags (AmpereOne SymbolECC precedent).
- r62-63: Kache TEC-QED.
- r86-88: IGZO refresh.
- r92: LPDDR6 16 metadata bits per 32 B.
- r93 and r95: re-ranks to 0.9.
- Q17 (round 37).

r95 left one open item: the DDR6 ECC layout, which affects only Core i500 and has a fallback.

## A/S numbers B1 depends on
1. **ChkTag tag geometry = MTE-like, 4 bits per 16 B granule (r92; A).** This sets every fit:
   - 8 of LPDDR6's 16 metadata bits per 32 B
   - 16 tag bits per 64 B line in ZAM chipkill (112 + 16 = exact fit)
   - 16 bits on Kache lines
2. DDR6 ECC/metadata layout. Unknown; i500 has a fallback (A).
3. IGZO refresh ~13 mW idle, ~50 mW at 60 °C for 12 GB (A, r63, r86-88).
4. The TDX owner-bit route (G, r94: Intel doc 869103, US 12,066,888).

## Fresh evidence (web, this round)
- **ChkTag:**
  - As of the x86 Ecosystem Advisory Group's one-year update (Oct 2025), ChkTag is an x86 memory-tagging instruction set. It needs hardware support, and tagged software stays backward-compatible on CPUs without it (HotHardware, 14 Oct 2025).
  - No public source found this round gives the tag width, granule or storage location.
  - Intel's ChkTag blog redirects (not retrievable) and Phoronix failed to load, so the 2026 status is unknown.
  - **#1 stays A, and it is the weakest number.**
- **DDR6:** JEDEC's preview (ServeTheHome, Nov 2026) still says only "multiple ECC implementations", with a 96-bit bus and possibly 4x24-bit. It speculates that capacity could be allocated to ECC. No metadata layout. Same state as r92, so #2 is unchanged.

## Sensitivity to #1 (new this round)
| ChkTag geometry | LPDDR6 (16 meta bits / 32 B) | ZAM chipkill line (17a: 112 check + 16 tag) | Kache (16 bits in line ECC) |
|---|---|---|---|
| 4 b / 16 B (MTE-like, assumed) | 8 bits, fits; 8 left for host-side ECC | 16 bits, exact fit | fits |
| 8 b / 16 B | 16 bits, uses all metadata; no host-side ECC | 32 bits, doesn't fit (falls to SEC-DED 12.5 % + tags, or +16 bits) | +16 bits (~2.8 %, r62 fallback A) |
| 4 b / 32 B | 4 bits, fits easily | 8 bits, fits | fits |

**Reading:** only a wider-than-MTE tag hurts. The cost is the r62/Q17 fallbacks, which are already costed: ~2.8 % on Kache arrays, and SEC-DED-class instead of chipkill on ZAM. Nothing breaks. The fit just moves from free to the fallback columns.

## Verdict
- **Confidence kept at 0.9.** No new data contradicts B1, and the main unknown has bounded, already-costed fallbacks.
- Recommended addition to Q17 (wording only, for the coordinator): "the 17a/17b exact fits assume ChkTag uses MTE-like 4-bit tags per 16 B. Wider tags use the costed fallbacks."
- B1 stays at value 4.50, rank 1. The top 10 is unchanged. No change to MORNING-BRIEF.md or HANDOFF.md.
