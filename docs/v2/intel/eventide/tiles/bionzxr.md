# BionzXR (Intel 06E): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "Camera-Grade. Codec-Complete."
- "The first camera-grade transcoder in a consumer mobile APU, co-engineered between Intel QuickSync and Sony's BionzXR team."
- Badges: "World-First AV2 Encode", "8K ProRes", "Intel 06E", "VRV1/VRV2 Native", "8× BionzXR Cores", "8K120 ProRes Encode", "8K240 AV1 Encode", "1st AV2 Hardware"
- Heritage: "BIONZ 2004", "BIONZ X 2014", "BionzXR 2021–present"
- "ProRes (Apple Exclusive → Intel First)" / "BionzXR unlocks 8K ProRes HQ encode for PC & mobile workflows."
- "Full tile can sustain 18W peak without thermal throttle"; "~3.2% of total AP die area"; "42 mm²"

## Kept decisions
- 8 Sony-class cores, 35 mm2 on 06E, never smaller than MFX. V1's 42 mm2 is superseded.
- IPU 8.2 sits on 06E beside BionzXR (V1 said 14A-E; see FLAG below).

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| B1 | "8× BionzXR cores", 42 mm2 | CHANGED | 8 cores, 35 mm2 (kept) |
| B2 | "~3.2% of total AP die area" | PROPOSED (awaiting Francis) | Needs the AP area. 42/0.032 = 1,312 mm2; at 35 mm2 it becomes ~2.7% only if the total is unchanged. Re-derive |
| B3 | "Full tile can sustain 18 W peak" | PROPOSED (awaiting Francis) | Power density 18 W/35 mm2 = 0.51 W/mm2 (was 0.43 at 42 mm2). Coordinator to check against the floorplan |
| B4 | "1.2 mW/MHz during 1080p120 AV2 encode" | KEEP (S) | Test condition given |
| B5 | "8K240 AV2 encode, sustained >30 s" on 06E | PROPOSED (awaiting Francis) | Sustained 8K240 needs the thermal model. Label S |
| B6 | "direct copper connections to the IPU 8.2 L3 cache" | CHANGED | Copper is gone. Tile-to-tile is photonic (kept). Rewrite as "photonic link to IPU L3" (S) |
| B7 | "ProRes ... First Non-Apple" | PROPOSED (awaiting Francis) | Apple licenses ProRes. Confirm licence status before publishing "first" |
| B8 | "AV2 Encode (World-First)" | PROPOSED (awaiting Francis) | AV2 status and first-hardware claims must be checked against the AOM spec release. Label G/S accordingly |
| B9 | Codec matrix: "AV2 8K240", "AV1 8K240", "VRV1 8K120 stereo", "ProRes RAW 6K120" | KEEP (S) | Consistent with the page. Not verified in silicon |
| B10 | "Synchronous tethering of 4× α1 cameras" | KEEP (S) | Use case |
| B11 | "Latency <8 ms @1080p120" (VRV1), "<6 ms" (VRV2) | KEEP (S) | |
| B12 | BIONZ 2004 / BIONZ X 2014 / BionzXR 2021 heritage | KEEP | Real Sony lineage: keep dates as V1 states them, verify each against Sony |

## Surpass list
1. Sony camera tether as a photonic RAW pipe to ZAM (S): 6K RAW at 120 fps is about 5 GB/s as 16-bit Bayer and about 15 GB/s as 16-bit RGB (arithmetic at 6K ~20 MP). Both fit easily in the ZAM pool at V1's base bandwidth.
2. Sony lineage: BIONZ XR processing lifted onto the same tile as the encoder, so ISP and codec share the ZAM pool (S). Heritage: BIONZ (2004) to BionzXR (2021) (G, as dated by V1).
3. VRV2 predictive motion compensation (S). Latency target 6 ms is in V1, needs proof.

## Lineage
Sony BIONZ XR (co-engineered team). Use Sony's camera names only where the camera is a NewGen Sony product or the claim is verified.

## V1 verbatim additions (audit item 4)
- "14-stop dynamic range, advanced AF/AE, 4K240 & 8K60 native capture."
- "H.266/VVC Hardware": "Complex entropy coding pipelines — competitive advantage over software-only stacks. Part of Sony cinema IP flow."
- Codec row: "H.266/VVC — Encode ✓ Decode ✓ 8K60 — Main 10 profile".
