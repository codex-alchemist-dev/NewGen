# Open questions from the V1 CPU / GPU / SKU read (for Francis, via the coordinator)

Nothing here is decided. Each question names the V1 conflict it comes from (see `INCONSISTENCIES.md`).

**Refresh (Dec 15, 22:05Z; Q55–66 added Dec 16 03:50Z).** The questions now group as follows (66 total, with 13 and 51 merged):
- **Settled in V2:** 17, 34, 40, 46, 52.
- **Partly settled in V2:** 20, 21.
- **Open in V2:** 13 (merged with 51).
- **Research context gathered:** 2, 4, 5, 6, 7, 15, 18, 30, 31 (table at the end).
- **Still open with no coverage:** everything else.

V2 status comes from the project's V2 memory notes, not from reading v2-docs (blocked for this thread). The coordinator will verify it in the morning. Duplicates: 13 = 51 (merged); 33 is EXTEND-LEDGER #1; 4 is EXTEND-LEDGER #16.

## CPU cores

1. **First assignment** (H3): is the first-choice class UHE (Lunar Eclipse "Class 0") or LPE (Darkmont "handles everything first")? Or does the AFFINITY profile decide (Supersaver = LPE first, Balanced = UHE first)?
2. **UHE parity** (H6): raise UHE ST gain vs PTL LP-E to ≥ +67% so "≥ PTL P-core" holds, or soften the parity claim?
3. **V8 octets** (H4): one octet per Compute Tile (X9 = four octets, 32 UHP) or one per package? What happens on parts with 2/4/6 UHP: smaller sequences, or no V8?
4. **V8 firing order** (R14): keep 1-4-6-3-8-5-7-2 or use a real Ford order?
5. **+67% peak clock** (R4): vs PTL turbo, or V8 10 GHz vs own 6.0 GHz turbo?
6. **DP P-SMT** (M13): hard 10/10 port split, or can a lone thread use all 20 ports?
7. **Darkmont +22% IPC** (M14): credit the node, or the new cluster L1 + LP L3?
8. **LPE clusters** (M19): should LPE always come in whole 4-core clusters?
9. **Node PPW** (M1): 06E vs 14A = +54% or +48%?
10. **TBM 5.0** (M3): UHP-exclusive, or all P-class cores?
11. **Panther Lake node** (R1): V1 says PTL is 14A everywhere; real PTL is 18A. Keep (in-universe) or correct?

## GPU

12. **Canon GPU lineup** (H1): overview E/D tables, or the SKU generator's per-tier models? Add E980/D330/D360, or rename SKU GPUs to existing models?
13. **XMX5 uplift** (M5): 2× vs XMX4E, 4.4× vs XMX2, or state the chain? (Merged with 51.) → **Open in V2**: XMX5 TOPS basis and the FP4 vs INT4 headline are awaiting Francis.
14. **TOPS vs clock** (L12): should each E-model's TOPS scale with its boost clock?
15. **Druid floor** (M8): 3 W for D390 only, with lower floors for D380/D310?
16. **Druid RT "first"** (R11): reframe as "first on an always-on 06E GPU"?
17. **2DKR scan-out** (H8, M22): 2DKR or the Display Engine? (V2 floorplan already chose no scan-out on 2DKR.) → **Settled in V2**: no GPU (Elementalist, Druid, 2DKR) has a display engine; the display engine is its own tile.
18. **XeSS** (M16, M17): who runs it (XMX5, HNPU, split) and is the headline 4× or 7×? What runs it on parts with no Elementalist/HNPU?
19. **APIs** (M10): DirectX 13 / OpenCL 3.1 / XeSS 5.0 (overview) or DX12U / OpenCL 3.0 / XeSS 3 (SKU sheets)?

## Memory and platform

20. **Max memory** (H2): 2 TB, 3 TB or 4 TB for X9? ZAM 1 TB or 2 TB max? → **Partly settled in V2**: ZAM 2 TB (Francis approved, Dec 16). The DDR6 +1 vs +2 TB question is still open in V2.
21. **ZAM name** (H7, R13): Z-Angle Memory (real Intel name, already used on Elementalist/families) or Zettascale Attached Memory? → **Partly settled in V2**: V2 uses Intel's real ZAM as the basis, so it reads as Z-Angle Memory; the name itself isn't recorded as decided.
22. **Kache Kore per tier** (M4): fixed 4 GB everywhere (arch pages) or 0.5–4 GB by tier (SKUs)? 8 ns or 9 ns?
23. **NPU headline** (M20): 256 / 344 / 352 TOPS?
24. **OS name** (L15): Alloy OS, Eventide OS, or NewGen's custom OS?

## Families and SKUs

25. **Atom core counts** (H5, M7): family text (0–2 UHE; Atom Ultra 2 UHE; P7 = 7-core foldable) or model (A9 3 UHE; P9 4 UHE; foldable = P9 HF 3+6)?
26. **Atom clocks** (M6): should a suffix reach the published 4.0 / 5.0 GHz peaks, and should DXL/DXXL exceed 5.0?
27. **Core i500 Druid** (H9): where does Druid live without an LP Island?
28. **Core Ultra NPUs** (H10): LPNPU 88 TOPS like everywhere else? Should some U SKU reach the claimed 256 TOPS HNPU?
29. **Core Ultra GPU** (H1): "up to ×1 E1080" on all HX, or a ladder of smaller tiles?
30. **Unleashed** (M15): only for parts with Elementalist/V8, or any unlocked part?
31. **Xeon form factor** (M18): mobile, socketed workstation (1S–8S, UPI), or both?
32. **Suffix reference** (L10): drop bare "X", add "T"?

## Thread Director / AFFINITY
33. **X9 core count** (TD-1): 376 (generator) or 372 (TD page)?
34. **TD node** (TD-4): 04A or 14A-E? → **Settled in V2**: Thread Director on 06E (Francis card).
35. **Performance+ and Casual** (TD-10): real profiles, or TD-page-only wording?
36. **Core i500 scheduling** (TD-2, TD-5): how do MESH/BVH and the LPNPU co-pilot work without LP Island or LPNPU?
37. **AFFINITY bands** (TD-7, TD-12): are the overview's "Typical TDP" bands X9-only?

## Die-map
38. **Package vs tiles** (DM-1, DM-2): do the stated package sizes have to hold every drawn tile?
39. **Stated die areas** (DM-3): should the die-map use Klangkerne 18, BionzXR 42, 2DKanvas ~4 mm²?
40. **Compute Tile L3** (DM-7): 12 or 24 MB per tile? → **Settled in V2**: 24 MB L3 (floorplan rules).
41. **Class names** (DM-9): DP = Dense Performance or Data Path? SPE = Spatial Processing Engine or Scalar Parallel Engine?

## Prices
42. **E1080 price** (PR-1): +$260 on Core Ultra vs +$700 on Xeon for the same tile. One price?
43. **Phone vs laptop** (PR-2): Atom Ultra flagship $994 > Core Ultra flagship $800. Intended?

## New from the later passes (Dec 15 night)

44. **V8 on locked SKUs** (DN-4): 34 locked SKUs print a V8 HyperBOOST clock. Show V8 only on K (unlocked) parts?
45. **DP vs UHP single-thread** (DN-1): DP comes out at 1.41× and UHP at 1.39× PTL at turbo. Claim DP as "fastest sustained ST", or is UHP meant to lead without V8?
46. **SKU GPU clock label** (GD-2, GD-6; gpu/07): label the SKU figure as the sustained in-package clock and the lineup figure as the rated boost? → **Settled in V2**: Elementalist clock spec sheet (base 2.5 / all-core turbo / max turbo / TVB / V8).
47. **Display ladder** (DI-1): should "16K@1200 / 6 displays" depend on the number of Elementalist tiles, when the display engine is its own tile?
48. **ZAM bandwidth vs capacity** (RM-1): bandwidth follows suffix only. Should it also scale with capacity (stack count)?
49. **Core Ultra halo** (PW-1, naming story): add a U-line HKX (E1080 + Unleashed)?
50. **XMX4E / LPNPU build** (efficiency/backing-routes.md): is the CIM-style weight-stationary route acceptable as the story behind 553 TOPS @ 3–5 W and 88 TOPS @ <1.4 W?
51. **XMX5 basis** (merged into 13; gpu/09-second-sweep.md SW-2): should the "+340% AI TOPS/unit vs Xe2" and "2× vs XMX2/XMX4E" lines state precision and sparsity, and should the baseline be XMX4E (text) or XMX2 (badge)?
52. ~~**Xe5 L1** (SW-1)~~ **Settled in V2**: 1 MB L1/SLM per Xe5 core (Francis, Elementalist V2).
53. **SPE FMA ports** (cpu/10-spe-avx512-flops.md): 1 or 2 512-bit FMA per SPE? That sets X9 AVX-512 at 16.6–66.4 TFLOPS FP32.
54. **Panel watts per SKU** (power/battery-hours.md BH-1; also missing-tiles round 25): V1 gives none. Should runtimes stay package-only, or carry a platform figure?

## New from the Dec 16 passes (01:10–03:45Z)

55. **GPU number per mode** (GX-2, `gpu/14`): print SKU GPU FP32/AI as "docked peak / undocked sustained" (e.g. X9 ~2.2 PFLOPS docked vs ~90–100 TFLOPS undocked), or keep the single peak figure?
56. **CPU MT per mode** (SM-2, `cpu/12`): should X9's ~28k CB24-class MT capacity also carry the condition that GPU/NPU/ZAM are mostly idle at 176 W, or be quoted at the dock?
57. **Single-thread headline** (SM-1): V1's IPC × clock puts best ST at ~Apple M5 level (CB24 ~180), with the lead coming from V8 bursts. Raise UHP/DP IPC, or keep V8 as the ST story? (Relates to DN-1/Q45.)
58. **HK vs HX order** (TS-1, L21): in Ultra and Xeon, HX out-turbos HK undocked. Keep that, with HK's edge on the dock, or put HK above HX on both?
59. **Desktop F/T label** (TS-2, CN-5, SIO-3): the 8 i500 F/T SKUs print "Desktop" verticals, Tj 100 °C, no Killer S1 and "TB6 host, optional", but Use Conditions says "Laptop". Should Use Conditions say Desktop?
60. **"Minimum Assured Power" name** (TS-3): keep it for the Supersaver floor (0.5 / 0.05 W), or rename it, since real Intel uses it for the lowest OEM PL1?
61. **Model-number rule** (NC-1, NC-2): one processor number across three brands (533U = Atom/Core/Core Ultra), and the last digit = suffix slot, not rank. Keep, or rank by number inside each series?
62. **Letter X** (NC-3): X = High Performance (HX), Xtreme (HKX) and extra RAM (XL). Give XL its own letter?
63. **Encode stream count** (MV-1): the max-encode line is the same for 1–8 BionzXR cores. Print streams scaled by cores?
64. **Camera ceiling** (MV-3): 160–201 MP vs a real 2026 phone ISP at 320 MP. Raise it?
65. **Wireless generation** (CN-1, CN-2): ship the 2028 SKUs on Wi-Fi 7 / Bluetooth 6.2, or Wi-Fi 8 / Bluetooth 6.3+ (real certification Jan 2028)? This pairs with missing-tiles C9.
66. **Launch-year comparisons** (LS-2): keep 2025 anchors (RTX 5090, 285K) for the × claims, or restate against 2028-class parts once their specs are public?

## Research context now available for earlier questions (nothing decided)

| Q | Context gathered tonight |
|---|---|
| 2 (UHE parity) | The P9 bin already gives clock parity (5.1 GHz). Parity at ~4.8 W needs ~1.06× Cougar Cove IPC + 06E PPW (`efficiency/backing-routes.md` §4) |
| 4 (firing order) | The real Coyote order is 1-5-4-8-6-3-7-2 (R14) |
| 5 (+67% clock) | vs real 5.1 GHz: turbo +18%, V8 +96%; V8 vs the 9,206 MHz helium record: +9% (R4, R23) |
| 6 (P-SMT ports) | +92% MT works with ~1.39× SMT yield (`cpu/09`) |
| 7 (Darkmont +22%) | The comparison table already credits cluster L1 + LP L3 (`cpu/09` §5) |
| 15 (Druid floor) | The Druid page's 32-step 0.8–2.4 GHz ladder (`gpu/07` addendum) |
| 18 (XeSS) | 7× = 3.5 × 2. The Druid page names four AI engines with roles (`gpu/02` addendum). Real XeSS 3 already ships 4× MFG |
| 30 (Unleashed) | In Core Ultra, Unleashed parts have no GPU and GPU parts are locked (PW-1) |
| 31 (Xeon form) | A real 288-core part is 450 W (R23); SPE full clock = docked (`efficiency/cpu-backing-routes.md` §3) |

67. **SoRT ladder** (TT-6): Core 500 laptops get 1 SoRT cluster while phones get 2. Intended (phones lead on spatial audio) or should laptops be ≥ phones?
68. **Launch calendar** (LD-1): the generator gives tiers 5/9 Q2 2028 and tiers 3/7 Q4 2028 from `n mod 4`. Keep it, or set a real calendar?
69. **Manageability on phones** (CC-5): vPro, AMT, SIPP and VMD cards appear on all 49 Atom/Atom Ultra SKUs. Phones get the enterprise stack, or PC-only?
