**REJECTED (Francis, Dec 18): every unapproved V2 proposal is rejected pending a verbatim V1 audit. See `V1-AUDIT.md`. Decisions Francis picked himself still stand.**

# BionzXR (media encode tile) · V2 notes · round 1

Status: DRAFT for coordinator review. Every V2 item below is PROPOSED. Nothing here is decided.
Node: Intel 06E (locked node; no change proposed).
Source page: `Intel/Eventide/Tile/BionzXR/index.html` (V1). Hub and family pages cross-checked.

## 1. V1 framing (verbatim quotes)

Read in full: `Tile/BionzXR`. Read in context: hub (`Intel/Eventide/index.html`, "Media & Codec Tiles" and "Tile Mosaic"), `Family/CoreUltra500`, `Family/CoreXeon500`, `Family/Core500`, `Family/CoreI500`, `Family/Atom500`, `Family/AtomUltra500`, `SKU/*` (media blocks in all 107 SKU pages), `Tile/MFX`, `Tile/IPU`, `Tile/Display`, `Tile/IO`, `Sony/CRT-VR`.

Headline and identity (V1 wording, for reference only; V2 headlines are set by Francis):
- "Camera-Grade. Codec-Complete."
- "The first camera-grade transcoder in a consumer mobile APU, co-engineered between Intel QuickSync and Sony's BionzXR team."
- Hub: "The world's first camera-grade media engine integrated in a consumer mobile processor."
- Hub: "the BionzXR Cores bring broadcast-grade transcoding directly to the APU package."

Lineage: "BIONZ in 2004 camcorders" → "BIONZ X 2014" → "BionzXR 2021–present". Lineage is the Sony heritage line that the page carries.

Codec claims (V1):
- "AV2 Encode (World-First)" / "Zero prior hardware implementations."
- Matrix: AV2 enc/dec 8K240; AV1 8K240; VRV1 8K120 stereo; VRV2 8K120 stereo; H.266/VVC 8K60; H.265 8K60; H.264 4K120; ProRes 8K120 ("First Non-Apple"); ProRes RAW 6K120; VP9 4K120; VP8 decode 4K60; MPEG-4 AVC decode 1080p60; VC-1 decode 1080p60.
- VRV1: "Encode latency: <8ms @ 1080p120". VRV2: "Encode latency: <6ms @ 1080p120". VRV2 adds "predictive motion compensation".
- Hub: "Encode Peak 8K120 ProRes · 8K240 AV1"; "Encode Codecs AV2, AV1, H.266/VVC, H.265, H.264, VP9, ProRes, VRV1, VRV2"; "Decode Codecs All encode + VP8, MPEG-4, VC-1".

Silicon and power (V1):
- "Cores (X500): 8× BionzXR cores".
- "Die Size & TDP: 42 mm²" / "BionzXR occupies ~3.2% of total AP die area. Per-core power efficiency: 1.2 mW/MHz during 1080p120 AV2 encode. Full tile can sustain 18W peak without thermal throttle on APU's shared heat spreader."
- "Process Node: Intel 06E … video encode workloads exhibit memory bandwidth patterns and thermal headroom characteristics that scale better on 06E than on 04A".
- "The 06E placement also allows direct copper connections to the IPU 8.2 L3 cache, reducing memory latency for entropy tables and motion vector lookups".

SKU counts (V1 SKU media blocks, verified this round):
- Xeon 500 (X7/X9): 8 cores. Core Ultra 500: U3 2, U5 3, U7 4, U9 4 (family text: "BionzXR media cores (up to 4)"). Atom Ultra 500 (P-series): 1 core on every P-series block (family text: "BionzXR + QuickSync ISP camera pipeline").
- Core i500 and Core 500: 0 cores. Atom 500 (A-series): 0 cores per block.
- Dec 18: family pages win over SKU pages (Francis). Atom 500 now gets one Compact core: see `FAMILY-PAGES.md`.

Tile-to-tile fabric (V1 hub): "Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper."

Hub, IPU and MFX placement: BionzXR on 06E. IPU 8.2 moved to 06E by Francis (Dec 15 card; see `docs/v2/intel/nodes/06E/DECISIONS.md`). MFX stays on 14A-E.

## 2. V1 framing rules this doc follows

- BionzXR is the encode and computational-media engine. Streaming decode is an MFX job (V1 "Offloads BionzXR from routine decode work"). V2 keeps that split.
- Already V1, not presented as new: AV2/AV1/VVC/H.265/H.264/VP9/ProRes/VRV1/VRV2 encode, 8-core scaling, Sony USB-C and Thunderbolt 5 plug-and-play, tone-mapping for HDR10+ and Dolby Vision, HWTD-driven tile sleep and wake, per-SKU core counts.
- HWTD gates every BionzXR feature (Francis rule, Dec 17).
- Scalability through cores: the 8 cores are identical, and SKU variants change only the count (V1 already does this).

## 3. V1 conflicts found (for coordinator ruling; V1 pages not edited)

1. **Copper vs photonic.** BionzXR says "direct copper connections to the IPU 8.2 L3 cache". Hub says "Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper." The 06E TECH-STACK (line 87) repeats the copper link. The IPU V1 page has no L3 cache at all (it lists 256 MB SRAM and 1 GB eSRAM). Both the copper claim and the "IPU L3" claim need a ruling. Proposal in §4 (BX-5) resolves it by putting the two on the same die.
2. **0-core SKUs claim AV2 hardware encode.** Every SKU with 0 BionzXR cores (A-series, C-series, I-series) carries the spec line `Flagship Codec: AV2 (hardware encode)` in its media block. The C3-534H and A3-533U pages also say "Not present · BionzXR is Core Ultra 500 / Xeon 500 and Atom Ultra 500 only" in one place and "QuickSync BionzXR, 0 cores" in another. The Atom 500 family page says "BionzXR + QuickSync ISP camera pipeline". The Atom 500 family and the 0-core A-series blocks disagree.
3. **Family text vs SKU block for Core 500.** `Family/Core500` says "No BionzXR media cores". The C-series blocks show a 06E node line that lists BionzXR and an AV2 flagship line.
4. **"Industry's first shipping AV2 hardware encoder" and "World-First AV2".** *Withdrawn as a conflict (coordinator ruling, Dec 17): NewGen products are future concept hardware, so this is a product claim and needs no present-day source. Only past-tense facts (for example a release date) are checked against public record. Web context kept below for reference.* Web check (this round): AOMedia released the AV2 1.0 specification in mid-2026, and the first AV2 1.0.0 encoder reported in the press is a software encoder (sources in §6). Search did not turn up a shipping AV2 hardware encoder from any vendor. V1 needs a source before any page line keeps "world-first" or "shipping". Do not overrule V1 on this without Francis; flagging only.
5. **mW/MHz figure is unit-incomplete.** "1.2 mW/MHz" does not fix a frequency. Read literally, 8 cores at 1.5 GHz = 14.4 W, inside the V1 18 W peak, but at 2.0 GHz = 19.2 W, which is above the peak. The V1 figure needs a clock. Proposal BX-3 replaces it with energy per pixel.
6. **Die-area share.** "42 mm²" plus "~3.2% of total AP die area" implies total AP silicon of about 1,312 mm² (42 ÷ 0.032). A Core Ultra package is 35 × 30 mm (1,050 mm² footprint). The share only works if the total counts stacked silicon. The basis of the 3.2% needs a note.
7. **ProRes "First Non-Apple".** *Withdrawn as a conflict (coordinator ruling, Dec 17): a product claim for future concept hardware; no present-day source needed.* Note for the record only: ProRes is an Apple-licensed codec, and V1 does not state the licence basis.
8. **Decode codec overlap with MFX.** V1 BionzXR decode lists AV1 8K240. MFX decode lists AV1 8K120. Both are V1 figures. They are compatible (BionzXR does the 8K240 burst, MFX does the sustained 8K120). State the partition on the page, once, not as two claims.

## 4. V2 proposals (all PROPOSED; product voice; hard figures with basis)

Each item gives the figure, its basis, the V1 link, and cost. Items marked **[V1 CHANGE]** change a V1 spec and need Francis's explicit approval.

**BX-1. Identical encode cores, count-only SKU scaling.**
- The 8 cores are one repeated lane. SKUs change the count only (0, 1, 2, 3, 4, 8 as V1 has them).
- Basis: V1 "AV1 decode at 8K240" = 7,680 × 4,320 × 240 = 7.96 Gpx/s. ÷ 8 cores = 1.0 Gpx/s per core.
- Cost: none beyond V1. Scaling is pure count.

**BX-2. Frame-sliced pipeline for VRV1 and VRV2 latency. [V1 CHANGE: tighter latency]**
- Each frame is cut into slices across all active cores. Pipeline depth 3.
- Basis at 1080p120: frame = 2.07 Mpx. Compute across 8 cores = 2.07 ÷ 8.0 Gpx/s = 0.26 ms per stage. Three stages = 0.78 ms. Frame interval at 120 fps = 8.33 ms, so the compute fits with room. A 1 ms allowance for DMA and buffering gives about 1.8 ms.
- Proposed figures: VRV2 encode latency ≤ 2 ms at 1080p120 (V1: < 6 ms). VRV1 ≤ 3 ms at 1080p120 (V1: < 8 ms).
- Cost: slice boundary overhead in bitrate, to be measured. Requires the encoder to run one frame in three slices. V1 claims "Software stacks cannot guarantee this"; the figure is still the same story, tighter.

**BX-3. Energy per pixel replaces mW/MHz. [V1 CHANGE: unit only]**
- V1 peak: 18 W at 8K240 AV1 encode = 7.96 Gpx/s → 2.3 nJ/px for encode.
- Compare MFX decode, AV1 8K120 at 1.0 W = 3.98 Gpx/s → 0.25 nJ/px. Encode costs about 9× decode per pixel. That is the partition (MFX for routine decode, BionzXR for encode) in one number.
- Proposal: publish energy per pixel per codec, with the clock stated, in place of the mW/MHz line. Figures from the V1 values only; no new measurement.

**BX-4. ProRes 4444 XQ, 12-bit, 8K60 encode and decode. [V1 ADDITION, licence needed]**
- Pixel rate 7,680 × 4,320 × 60 = 1.99 Gpx/s, which is 25% of the AV1 8K240 engine rate. Fits the count-only scaling of BX-1 with no extra block.
- Needs the Apple ProRes licence basis confirmed before any page line (see §3 item 7).

**BX-5. Same-die IPU link: entropy and motion tables in a shared store. [V1 CHANGE: resolves the copper line]**
- Since IPU 8.2 is on 06E (Francis, Dec 15), BionzXR and IPU sit on one node. The "direct connection to the IPU L3" becomes a same-die table store. No copper link is needed, so the hub's photonic-only statement stays true.
- Proposed figure to check in the floorplan: a shared table store of 4 MB holds the entropy and motion-vector tables for the 8K240 AV1 path. Sizing basis: 4 MB = 32 Mb at 68 Mb/mm² (06E SRAM model) = 0.5 mm²; at the 3.5× fallback (26 Mb/mm²) = 1.2 mm². Basis for the 4 MB table size itself is not yet computed. Flagged as an open sizing item.

**BX-6. Sustained-session power figure. [V1 ADDITION]**
- V1 says the full 8K240 AV2 burst holds for more than 30 seconds.
- Proposal: state the sustained power at the 8K60 operating point (not the burst). Basis: 8K60 AV2 = 1.99 Gpx/s. At the BX-3 per-pixel encode energy (2.26 nJ/px), that is about 4.5 W. Hard figure, labelled as an estimate from the V1 energy-per-pixel model.

## 5. Open questions for the coordinator (round 1)

1. Copper vs photonic (§3.1). Pick one: "same-die table store" (BX-5) or "photonic IPU link" as the page line.
2. 0-core AV2 claim (§3.2). Ask Francis whether 0-core SKUs keep the AV2 flagship line, or whether the line moves to the 8-core SKUs only.
3. "World-first" and "shipping" AV2 claims (§3.4). Need a source. Francis decides whether to keep or soften.
4. ProRes licence and Intel support (§3.7). Need a source before BX-4 or any "First Non-Apple" line.
5. 3.2% die share and the 1.2 mW/MHz clock (§3.5, §3.6). Do we keep the numbers and add the basis, or drop them?
6. Approve or reject each **[V1 CHANGE]**: BX-2 (tighter VRV latency), BX-3 (unit change), BX-5 (copper resolution).

## 6. Sources used this round

- V1: `Intel/Eventide/Tile/BionzXR/index.html`, `Intel/Eventide/index.html`, `Intel/Eventide/Family/*`, `Intel/Eventide/SKU/*` (media blocks), `Intel/Eventide/Tile/MFX`, `Intel/Eventide/Tile/IPU`.
- Decisions: `docs/v2/intel/nodes/06E/DECISIONS.md`, `docs/v2/intel/nodes/06E/TECH-STACK.md`, `docs/v2/intel/nodes/14A-E/README.md`.
- Web (this round): AOMedia AV2 1.0 specification release (Phoronix, "AV2 v1.0 Specification Released For Next-Gen Video Coding"; 3DNews, dated 30 July 2026); first AV2 1.0.0 encoder (TweakTown, "The first AV2 1.0.0 encoder is here…"). Intel ProRes search returned no shipping Arc or Core ProRes encoder.

## Round 3 (Dec 17)

See the round 3 files in this folder. All items PROPOSED.

## Round 5
Cutting the 1080p30 call encode line: `ROUND5-CALL-ENCODE-CUT.md`.

## Round 8
Call path (IPU + BionzXR) under 30 mW, and the camera-module finding: `../ipu/ROUND8-CALL-PATH-30MW.md`.

## Per-tile V2 (Dec 18)
The per-tile V2 report is `V2-BIONZXR.md` (arithmetic `v2_calc.py`). It supersedes `REPORT.md` (rejected combined pitch).
