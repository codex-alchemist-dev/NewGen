# MFX QuickSync Low-Power (decode tile) · V2 notes · round 1

Status: DRAFT for coordinator review. Every V2 item below is PROPOSED. Nothing here is decided.
Node: **Intel 14A-E** (unchanged; MFX stays on 14A-E in V2).
Source page: `Intel/Eventide/Tile/MFX/index.html` (V1). Hub, family, SKU and BionzXR pages cross-checked.

## 1. V1 framing (verbatim quotes)

Read in full: `Tile/MFX`. Read in context: hub (`Intel/Eventide/index.html`, "Media & Codec Tiles" and "Tile Mosaic"), `Tile/BionzXR`, `Tile/IPU`, `Family/CoreI500`, `Family/CoreUltra500`, `Family/Core500`, `Family/Atom500`, all `SKU/*` MFX blocks (107 pages, read this round).

Headline and identity (keep these words on any future page):
- "Streaming Without the Tax."
- "The always-on decode engine that handles the routine — so BionzXR stays free for the extraordinary."
- "It's not a compromise; it's a partition: let each tile do what it was built for."
- Hub: "Always-on low-power decode for streaming, playback, and background media tasks."
- Hub: "Offloads BionzXR from routine decode work, freeing the full codec engine for encode and capture pipelines."

Stats (V1): "−35% Power vs PTL"; "AV2 Decode Ready"; "14A-E Process Node"; "Decode-First Design Philosophy".

Power (V1):
- Table: "Typical Power 0.8–1.2W (streaming)"; "Thermal Design: Low-power, passive-friendly".
- "MFX QuickSync Low-Power on 14A-E delivers up to 35% lower power consumption than Panther Lake's previous-gen QuickSync".
- Chart: "1.85W PTL QuickSync (Previous Generation)", "1.2W MFX QuickSync LP (Intel 14A-E)", "1.15W BionzXR (Decode)".

Decode codec table (V1, the MFX page):
- H.264 4K 60 fps 0.6 W; H.265 8K 60 fps 0.8 W; AV1 8K 120 fps 1.0 W; AV2 8K 120 fps 1.2 W; VP9 4K 60 fps 0.7 W.
- Header table: "Max Resolution: 8K @ 60fps"; "Encode (Fallback): H.264, H.265 (Limited)".

Use-case claims (V1): "Netflix, YouTube, Disney+ ... run at native resolution with minimal power draw." "→ Battery life +15–20%." "→ Thermal headroom for encoding." "→ Stable frame rates, zero stutter."

Hub decode and encode lists (V1): Decode "AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8"; Encode (limited) "H.265, AV1, H.264".

SKU blocks (V1, all 107 SKUs): "Function: Low-power decode". Core i500 family text: "2DKanvas, MFX QuickSync, IPU camera pipeline".

## 2. V1 framing rules this doc follows

- MFX is the routine decode engine; BionzXR is the encode engine. V2 keeps that partition. Decode cost is stated per pixel so the two tiles compare on one axis.
- Node: 14A-E. The "−35%" figure is a NewGen figure, worded so it does not read as Intel's 14A-vs-18A number (14A-E README ruling, Dec 16 02:31). V2 keeps that wording.
- HWTD gates every MFX feature, using telemetry (for example a memory-bound stall counter, a V2 addition) (Francis rule, Dec 17).
- Scalability through cores: MFX decode is built from identical lanes (MX-5).

## 3. V1 conflicts found (for coordinator ruling; V1 pages not edited)

1. **"LP Island" label on a 14A-E tile.** The hub defines the LP Island as the 06E tiles ("Tiles built on 06E Low Power Island (UHE+LPE)"). The MFX page header says "Intel 14A-E · LP Island", and the hub's MFX card says "Low-Power Decode Engine · Intel 14A-E · LP Island". Two different things share the name. Ruled (coordinator, Dec 17): keep V1's "LP Island" wording on the MFX page. Not changed. The overlap with the hub's 06E definition is noted for the record.
2. **Maximum resolution.** The header table says "Max Resolution: 8K @ 60fps". The decode codec table says AV1 8K 120 fps and AV2 8K 120 fps. The two cannot both hold.
3. **Decode list.** The hub says MFX decodes "H.266/VVC" and "VP8". The MFX page decode table has neither (it has H.264, H.265, AV1, AV2, VP9). Ruled (coordinator, Dec 17): extend the list with figures. See MX-8.
4. **Encode list.** The hub says "Encode (limited) H.265, AV1, H.264". The MFX page says "H.264, H.265 (Limited)". AV1 encode is in the hub only.
5. **Battery life claim.** "Battery life +15–20%" has no method, no baseline and no test condition on the page. It is the one claim that would need a source before a page line.
6. **"Up to 35%".** Intel's 35% is 14A vs 18A at matched performance (14A-E README). The NewGen figure is 1.85 W → 1.2 W on the chart, which is −35.1%. The two are kept apart by wording. V2 keeps the NewGen figure and its method (14A-E ruling, Dec 16).
7. **AV2 decode cost per pixel is higher than AV1 in V1.** AV2 at 1.2 W for 8K120 = 0.30 nJ/px; AV1 at 1.0 W = 0.25 nJ/px (MX-1). V1 describes AV2 as "Future codec, advanced compression" and is silent on the cost. The page should state the trade.
8. **Saving against BionzXR (round 7 audit).** The hub says MFX runs decode "~35% lower power than BionzXR for sustained playback". The MFX page says it "maintains efficiency parity with BionzXR decode", and its chart has MFX at 1.2 W against BionzXR (Decode) at 1.15 W. The page's 35% is against Panther Lake QuickSync (1.85 W). The hub line needs a ruling: compare with PTL, or state parity with BionzXR.
9. **"Typical Power 0.8–1.2W (streaming)" vs typical streams (round 7 audit).** At V1's own AV1 energy per pixel (MX-1), 4K60 AV1 is 0.12 W and 1080p30 is 0.016 W. The 0.8–1.2 W range matches the 8K rows of V1's table (H.265 8K60 0.8 W, AV1 8K120 1.0 W, AV2 8K120 1.2 W), not common 4K or 1080p streaming. Proposal: label the range as the 8K streaming case and add the 4K60 figure.

## 4. V2 proposals (all PROPOSED; product voice; hard figures with basis)

Items marked **[V1 CHANGE]** change a V1 spec and need Francis's explicit approval.

**MX-1. Decode energy per pixel, per codec, from the V1 table.**
- Pixel rate × V1 power gives energy per pixel. Basis, all from V1 values:
  - H.264 4K60: 3,840 × 2,160 × 60 = 0.50 Gpx/s; 0.6 W → 1.21 nJ/px.
  - VP9 4K60: 0.50 Gpx/s; 0.7 W → 1.41 nJ/px.
  - H.265 8K60: 7,680 × 4,320 × 60 = 1.99 Gpx/s; 0.8 W → 0.40 nJ/px.
  - AV1 8K120: 3.98 Gpx/s; 1.0 W → 0.25 nJ/px.
  - AV2 8K120: 3.98 Gpx/s; 1.2 W → 0.30 nJ/px.
- Reads as: the older codecs cost 3–5 times more energy per pixel than AV1. That is the strongest version of the "tax" line, and it is computed, not claimed.
- Proposal: publish energy per pixel per codec on the page in place of the bare watt table.

**MX-2. AV2 at AV1's energy per pixel. [V1 CHANGE: 1.2 W → 1.0 W at 8K120]**
- Proposed design point: AV2 at 1.0 W for 8K120 (3.98 Gpx/s) = 0.25 nJ/px, equal to AV1.
- Basis: V1 says AV2 is "Future codec, advanced compression". The energy cost now sits 20% above AV1 on the V1 table. Matching AV1 removes the penalty.
- Cost: entropy-decode work per bin, to be checked in the decoder design. Not a derating; the same pixel rate.
- Status (round 4, coordinator): option A kept for the page (1.2 W, plus HWTD DVFS); the 1.0 W design point (option B, +25% lane area) is on Francis's list. Sizing: `ROUND4-MX2-SIZING.md`.

**MX-3. Concurrent-stream budget for calls and background capture.**
- Four 1080p60 HEVC calls plus one 4K60 HEVC stream: 4 × 124.4 + 497.7 = 995 Mpx/s, about 1.0 Gpx/s. That is 25% of the AV1 8K120 rate (3.98 Gpx/s).
- At 0.40 nJ/px (MX-1, HEVC), the load is about 0.40 W.
- V1 says "Multiple concurrent streams remain smooth". This gives the number behind that line.

**MX-4. Eight identical decode lanes. [V1 ADDITION: lane count]**
- Eight lanes at 0.5 Gpx/s each = 4.0 Gpx/s, which covers AV1 8K120 (3.98 Gpx/s) with about 1% headroom.
- Every lane is the same block. Scale by count, as the scalability principle asks.
- Cost: lane area, to be sized in the floorplan run. The 14A-E MFX area is not stated in V1 (the 14A-E README lists "MFX" with no area).

**MX-5. Decode stall counters as HWTD telemetry. [V2 ADDITION; zero performance cost]**
- Each lane exposes a memory-bound stall counter to HWTD (Francis: sensors everywhere so HWTD has more information).
- HWTD uses the counter to decide frame-rate and lane-wake decisions. HWTD gates the features.
- Cost: counter logic only; no performance cost. Area not sized.

**MX-6. Battery line, computed from V1 figures. [V1 CHANGE: wording, figure replaces "+15–20%"]**
- V1 comparison: PTL QuickSync 1.85 W vs MFX 1.2 W during decode. Saving ΔP = 0.65 W.
- Battery-life gain from a fixed saving: G = P ÷ (P − ΔP) − 1, where P is the platform draw during streaming.
- What V1's "+15–20%" implies: for +15%, P = 0.65 × 1.15 ÷ 0.15 = **5.0 W**; for +20%, P = 0.65 × 1.2 ÷ 0.2 = **3.9 W**. So the V1 line holds for a platform drawing 3.9–5.0 W during streaming.
- Table of the same saving at other platform draws:

| Platform draw while streaming | Battery-life gain from 0.65 W saving |
|---|---|
| 2 W | +48% |
| 3 W | +28% |
| 5 W | +15% |
| 8 W | +9% |

- Caveat (V1 itself): the 1.2 W MFX figure sits against BionzXR decode at 1.15 W, so the saving is against PTL QuickSync, not against BionzXR. The page should name the comparison.
- Proposal: state the saving and the platform draw together, for example "0.65 W less decode power; +15% battery life at a 5 W streaming platform". Both numbers are computed; none is measured here.

**MX-8. Decode list extended: H.266/VVC and VP8. [V2 ADDITION; figures are assumptions beside V1 rows]**
- Ruled by coordinator (Dec 17). The hub already lists both; the MFX page does not.
- H.266/VVC 8K60: no V1 figure. Proposed design point: 0.8 W, the same as the V1 HEVC 8K60 row (0.40 nJ/px at 1.99 Gpx/s). Assumption: VVC decode costs what HEVC costs per pixel. To validate in the decoder design.
- VP8 4K60: no V1 figure. Proposed design point: 0.7 W, the same as the V1 VP9 4K60 row (1.41 nJ/px). Assumption, as above.
- Cost: no extra block if both run on the MX-4 lanes. Basis: the lane rate (0.5 Gpx/s) covers VVC 8K60 (1.99 Gpx/s) with four lanes, and VP8 4K60 (0.50 Gpx/s) with one.

**MX-9. Raise the top decode tier: options for Francis. [V1 CHANGE; options only; on Francis's morning list]**
- Coordinator ruling: 8K120 may be raised as an improvement proposal if priced. Priced here as three options. None is applied.

| Option | Top tier | Pixel rate | Lanes at 0.5 Gpx/s | Decode power, AV1 (0.25 nJ/px) | Decode power, AV2 (0.30 nJ/px) |
|---|---|---|---|---|---|
| A (V1) | 8K120 | 3.98 Gpx/s | 8 | 1.0 W | 1.2 W |
| B | 8K240 | 7.96 Gpx/s | 16 (or 8 at 1.0 Gpx/s) | 2.0 W | 2.4 W |
| C | 16K60 (15,360 × 8,640) | 7.96 Gpx/s | 16 (or 8 at 1.0 Gpx/s) | 2.0 W | 2.4 W |

- Option B and C have the same pixel rate, so the same lane count and power. B overlaps BionzXR's V1 AV1 8K240 decode; C does not.
- Cost of B or C: the lane count doubles (area not sized), and peak decode power roughly doubles. The V1 "Typical Power 0.8–1.2W (streaming)" range is the streaming case, so it stays as it is.
- Recommendation: keep A for the page, and put B and C to Francis as options.

**MX-7. Decode latency bound.**
- Proposed design point: single-frame decode latency ≤ one frame interval at the stream's rate. At 120 fps that is 8.3 ms; at 60 fps 16.7 ms.
- V1 has no latency figure for MFX. This is a bound, not a measured number, and it is stated so the video-call line has something behind it.

## 5. Open questions (round 2)

Rulings applied (coordinator, Dec 17):
1. "LP Island" on MFX: kept as V1 wording.
2. Top tier: option A kept for the page; options B and C (MX-9) go to Francis's morning list.
3. Decode list: extended with VVC and VP8 (MX-8, assumptions flagged).
4. Battery line: replaced with a computed line (MX-6).

Still open:
1. 8K max header ("8K @ 60fps") vs codec table ("8K 120 fps"): V1 inconsistency. A keeps 8K120 in the codec table; the header 8K60 needs a ruling.
2. MX-2 (option A kept by the coordinator; 1.0 W as option B) and MX-9 (B or C): on Francis's morning list.
3. VVC and VP8 figures (MX-8) rest on neighbouring V1 rows, not on measurement.

## 6. Sources used this round

- V1: `Intel/Eventide/Tile/MFX/index.html`, `Intel/Eventide/index.html`, `Intel/Eventide/Tile/BionzXR/index.html`, `Intel/Eventide/Tile/IPU/index.html`, `Intel/Eventide/Family/*`, `Intel/Eventide/SKU/*` (MFX blocks).
- Decisions: `docs/v2/intel/nodes/14A-E/README.md` (MFX 35% wording, MFX on 14A-E, ruling Dec 16 02:31), `docs/v2/intel/nodes/06E/TECH-STACK.md` (streaming decode on the efficiency MFX cores).
- Arithmetic is inline in each item. No new measurement; every figure is derived from V1 values.

## Round 3 (Dec 17)

See the round 3 files in this folder. All items PROPOSED.

## Round 5
Cutting the 4K60 decode line: `ROUND5-4K60-CUT.md`.
