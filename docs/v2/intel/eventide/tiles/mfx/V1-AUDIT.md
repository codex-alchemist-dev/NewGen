# MFX QuickSync Low-Power · V1 audit (verbatim)

Dec 18 2026. Francis has rejected all MFX V2 proposals. The only decision that stands is his own: **the decode lanes move to Intel 06E** (card, Dec 18). This file quotes every V1 statement about MFX word for word, gives the page each one comes from, lists every V1 technology with its V2 status, and lists every place the V2 work (`v2/MFX-V2.md`, PRs 726/751/782) missed or contradicted V1.

Source priority: V1 family pages win over SKU pages, because the SKU pages were generated (Francis, Dec 18).

Page keys:
- **[T]** `Intel/Eventide/Tile/MFX/index.html`
- **[H]** `Intel/Eventide/index.html` (hub)
- **[F:x]** `Intel/Eventide/Family/x/index.html`
- **[B]** `Intel/Eventide/Tile/BionzXR/index.html`
- **[I]** `Intel/Eventide/Tile/IPU/index.html`
- **[S]** `Intel/Eventide/SKU/*/index.html` (107 of 108 pages; generated)

## 1. The MFX tile page [T], every line

**Header and partner lineage**
- Eyebrow: "Intel — Sole Partner"
- "LP Media Engine · MFX QuickSync · Intel 14A-E"
- Title: "Streaming Without the Tax."
- "The always-on decode engine that handles the routine — so BionzXR stays free for the extraordinary. MFX QuickSync Low-Power on Intel 14A-E is the architectural heart of efficient media consumption, routing Netflix decode, video calls, and background capture review through purpose-built silicon while BionzXR focuses on what it does best: encode intensity and computational complexity."
- Stats: "−35%" / "Power vs PTL"; "AV2" / "Decode Ready"; "14A-E" / "Process Node"; "Decode-First" / "Design Philosophy"

**Architecture**
- "BionzXR is a 06E tile with 8 high-performance cores engineered for encode intensity and advanced computational workloads. It excels at the complex: real-time encoding, AI upscaling, and codec complexity. But streaming decode—the routine work that runs 24/7 in the background—is the architectural anti-pattern for a tile of that caliber."
- "Running Netflix decode on BionzXR all day wastes both power and encode capacity. That's where MFX QuickSync on 14A-E enters the picture. It handles all routine decode (streaming, video calls, background capture review) with the most power-efficient silicon in the package. It's not a compromise; it's a partition: let each tile do what it was built for."
- "The result is a system that can sustain high-resolution, low-latency streaming indefinitely while keeping BionzXR fresh for the moments when encode performance or AI complexity matters most."

**Spec table**

| Property | MFX QuickSync LP |
|---|---|
| Process Node | Intel 14A-E |
| Tile Class | Media Decode Engine |
| Primary Decode | H.264, H.265, AV1, AV2 |
| Encode (Fallback) | H.264, H.265 (Limited) |
| Max Resolution | 8K @ 60fps |
| Typical Power | 0.8–1.2W (streaming) |
| Thermal Design | Low-power, passive-friendly |
| Integration | Lunar Lake, Panther Lake |

**Decode Codec Support**

| Codec | Max Resolution | Max Framerate | Power (Typical) | Use Case |
|---|---|---|---|---|
| H.264 (AVC) | 4K (3840×2160) | 60 fps | 0.6W | Legacy streaming, video calls |
| H.265 (HEVC) | 8K (7680×4320) | 60 fps | 0.8W | Modern streaming (Netflix, YouTube) |
| AV1 | 8K (7680×4320) | 120 fps | 1.0W | Next-gen streaming, premium content |
| AV2 | 8K (7680×4320) | 120 fps | 1.2W | Future codec, advanced compression |
| VP9 | 4K (3840×2160) | 60 fps | 0.7W | YouTube legacy content |

**Power Efficiency Comparison**
- "MFX QuickSync Low-Power on 14A-E delivers up to 35% lower power consumption than Panther Lake's previous-gen QuickSync, and maintains efficiency parity with BionzXR decode—without consuming a high-performance encode tile for routine video consumption."
- Chart: "1.85W" "PTL QuickSync" "(Previous Generation)"; "1.2W" "MFX QuickSync LP" "(Intel 14A-E)"; "1.15W" "BionzXR (Decode)" "(Decode-only workload)"

**Key Use Cases**
- "Streaming Playback": "Netflix, YouTube, Disney+, and other streaming services run at native resolution with minimal power draw. MFX QuickSync handles AV1 and H.265 seamlessly, leaving BionzXR entirely free for foreground tasks." "→ Battery life +15–20%"
- "Video Calls": "Teams, Zoom, and WebRTC calls benefit from low-latency, power-efficient decode. Multiple concurrent streams remain smooth without hogging computational resources." "→ Thermal headroom for encoding"
- "Background Processing": "Camera preview, screen recording, and media review run independently. MFX QuickSync decode doesn't compete with UI responsiveness or computational workloads." "→ Stable frame rates, zero stutter"

## 2. Hub [H]

**MFX tile card**
- "LP Media Engine · Intel 14A-E"
- "MFX QuickSync"
- "Low-Power Decode Engine · Intel 14A-E · LP Island"
- "Always-on low-power decode for streaming, playback, and background media tasks."
- "Offloads BionzXR from routine decode work, freeing the full codec engine for encode and capture pipelines. Runs the entire video decode stack at up to 35% lower power than the previous-generation QuickSync on Panther Lake."
- Decode Codecs: "AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8"
- Encode (limited): "H.265, AV1, H.264"
- "−35% vs PTL QuickSync"

**14A-E node card**
- "Intel 14A-E" / "Extended Mature Node" / "Battle-proven 14A for cost-optimal, reliable ancillary tiles"
- "Process generation: 14A architecture, extended yield variant (14A-E)"
- "RibbonFET generation: 3rd-gen RibbonFET with Backside Power Delivery"
- "Extension differences: Wider design rules for higher yield; SRAMs optimized for density"
- "Cost role: Most cost-efficient node on package; reduces BOM on non-critical tiles"
- "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic"
- "Mature" / "High-yield baseline"; "Min" / "BOM contribution"

**06E node card** (where the decode lanes now go): "Tiles built on 06E: Low Power Island (UHE+LPE), LPiGPU (Arc Druid), QuickSync BionzXR, LPNPU"

**Neighbour: the BionzXR card**: "High-Performance Media · Intel × Sony · 06E"; "Co-engineered between Intel QuickSync and Sony Semiconductor's BionzXR imaging silicon"; Decode Codecs "All encode + VP8, MPEG-4, VC-1".

**Family cards** (media lines, verbatim)

| Family | Hub card lines |
|---|---|
| Core 500 | "2DKR, MFX QuickSync"; "No BionzXR cores" |
| Core i500 | "2DKR, MFX QuickSync, IPU"; "No BionzXR" |
| Core Ultra 500 | "BionzXR (up to 4 cores)" (no MFX line) |
| Core Xeon 500 | "8× BionzXR cores" (no MFX line) |
| Atom 500 | "No HNPU, no Kache Kore, no BionzXR"; "QuickSync MFX camera pipeline (2 cores, compact)" |
| Atom Ultra 500 | "Single BionzXR core (tiny) + QuickSync MFX" |

## 3. Family pages [F]

| Family | Media lines, verbatim | MFX named? |
|---|---|---|
| Atom 500 [F:Atom500] | "BionzXR + QuickSync ISP camera pipeline" | No ("QuickSync ISP") |
| Atom Ultra 500 [F:AtomUltra500] | "BionzXR + QuickSync ISP camera pipeline" | No |
| Core 500 [F:Core500] | "No BionzXR media cores" | No |
| Core i500 [F:CoreI500] | "2DKanvas, MFX QuickSync, IPU camera pipeline"; "No BionzXR"; Built From "… → MFX Tile → IPU Tile" | **Yes** |
| Core Ultra 500 [F:CoreUltra500] | "BionzXR media cores (up to 4)" | No |
| Core Xeon 500 [F:CoreXeon500] | "8× BionzXR media cores" | No |

Memory lines (they bear on where MFX's reference frames live): Atom "LPDDR6X primary memory — no ZAM, no DDR6" and "no Kache Kore"; Atom Ultra "LPDDR6X primary memory, higher capacity than Atom 500" and "no Kache Kore"; Core 500 "Z-Angle Memory (ZAM), on-package, fanless"; i500 "Conventional DDR6 — no Z-Angle Memory"; Ultra "Z-Angle Memory + optional DDR6 expansion".

## 4. Partner lineage

- MFX: "Intel — Sole Partner" [T]. No Sony involvement on this tile.
- QuickSync: "Intel's QuickSync video pipeline has delivered fixed-function hardware encode/decode since Sandy Bridge. The BionzXR co-design extends that proven foundation." [B, "QuickSync Reimagined"]
- Lineage named on [T]: "Integration: Lunar Lake, Panther Lake"; "Panther Lake's previous-gen QuickSync"; "PTL QuickSync (Previous Generation)".
- BionzXR (the partition partner, not MFX): "co-engineered between Intel QuickSync and Sony's BionzXR team" [B]; "Intel × Sony · Intel 06E" [B].
- IPU [I] names no MFX link. Its video codecs are "H.265 (HEVC), VP9, BionzXR (Sony native), ProRes intermediate".

## 5. SKU pages [S] (generated; the family page wins on conflict)

- All 107: lithography "Intel 14A-E" "· MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA"; spec row "MFX QuickSync (Low-Power)" with "AV2, AV1, H.266, H.265, H.264, VP9 decode" (no VP8).
- 51 (P, U, X lines): "· ~35% lower power than BionzXR for sustained playback".
- 56 (A, C, I lines): "· the primary media block on this line — decode-focused".
- 49 (A and P lines only): "LP Island active for everyday light use — MFX/IPU and the LPNPU wake on demand under Thread Director."
- BionzXR cores per SKU: A3–A9 and Core 500/i500 "0 cores"; P "1 core"; U3 2, U5 3, U7/U9 4; X7/X9 8.
- Atom SKUs: "HDR10+ Ultra, Dolby Vision 2 (via BionzXR tone-mapping)" on lines with 0 BionzXR cores; "Atom carries no 04A silicon — efficiency-first 06E only", next to the 14A-E MFX row.

## 6. V1 technologies and their V2 status

All V2 proposals are rejected, so every V1 item stands as V1 wrote it, except where Francis decided otherwise.

| V1 technology / fact | Source | V2 status |
|---|---|---|
| Intel 14A-E process node (whole tile) | [T] stat, spec; [H] 14A-E card; [S] | **Superseded for the decode lanes only: Intel 06E** (Francis, Dec 18). Everything else on the tile, including fallback encode, stays on 14A-E as V1 says (MX-23 rejected). |
| 14A-E role "cost-optimal, reliable ancillary tiles", "reduces BOM" | [H] | Stands for the parts left on 14A-E. The decode lanes give it up by Francis's decision. |
| MFX QuickSync Low-Power, Intel sole partner, QuickSync lineage (Sandy Bridge → Lunar Lake / Panther Lake) | [T], [B] | Stands |
| Tile Class "Media Decode Engine", "Decode-First" | [T] | Stands |
| Partition: MFX takes routine decode, BionzXR takes encode and compute | [T], [H] | Stands |
| Decode H.264, H.265, AV1, AV2, VP9 (page); plus H.266/VVC, VP8 (hub) | [T], [H] | Stands (page/hub conflict open, see 7.4) |
| Fallback encode "H.264, H.265 (Limited)" (page) / "H.265, AV1, H.264" (hub) | [T], [H] | Stands (conflict open) |
| Max Resolution "8K @ 60fps"; codec rows up to 8K120 | [T] | Stands (conflict open) |
| Per-codec powers 0.6/0.8/1.0/1.2/0.7 W; Typical 0.8–1.2 W | [T] | Stands |
| −35% vs PTL QuickSync (1.85 W → 1.2 W); parity with BionzXR decode 1.15 W | [T], [H] | Stands |
| "Low-power, passive-friendly" thermal design | [T] | Stands |
| "LP Island" label | [H] | Stands (conflict open, see 7.6) |
| Use cases: streaming (+15–20% battery), calls (concurrent streams), background processing (camera preview, screen recording, media review) | [T] | Stands |
| Atom: "QuickSync MFX camera pipeline (2 cores, compact)"; Atom Ultra: "+ QuickSync MFX" | [H] | Stands (conflict with family pages open) |

## 7. Where the V2 work missed or contradicted V1

1. **"Intel — Sole Partner" was never quoted.** The V2 framing section skipped the eyebrow, and also skipped the QuickSync "since Sandy Bridge" lineage line on [B]. V2 therefore never recorded that MFX is Intel-only, with no Sony lineage.
2. **"Integration: Lunar Lake, Panther Lake" was overwritten.** V2's sheet replaced it with "Eventide, every family" (conflict 10). That rewrote V1 text instead of keeping it as lineage.
3. **The no-BionzXR families were missed.** Core 500 ("No BionzXR media cores"), Core i500 ("No BionzXR") and Atom 500 per the hub ("no BionzXR") have no BionzXR. V2 stated the BionzXR partition as if it held everywhere ("BionzXR stays free for encode and capture"). V2 never said that on these lines MFX is the only media block, and that its "(Limited)" fallback encode is the only hardware encode there, for calls and screen recording. [S] says the same thing ("the primary media block on this line"), and V2 quoted that line without drawing the consequence.
4. **Codec lists.** V2 added VVC and VP8 decode at chosen rates (MX-8), and ruled that "page wins" on encode (conflict 4). Both were my rulings on a real V1 page/hub conflict. They should have gone to Francis as open conflicts.
5. **V1 figures re-priced.** MX-25 and the V2 sheet replaced V1's per-codec powers, "Typical Power 0.8–1.2W" (conflict 9), and the "8K @ 60fps" top tier (conflict 2) with new numbers. V1's figures should have been carried in the docs, with V2 additions next to them.
6. **"LP Island" was treated as resolved by the 06E move.** Core i500 has "No Low Power Island" [F:CoreI500] yet is the one family page that names MFX. So the hub's "LP Island" label cannot simply mean "the tile sits on the LP Island". V2 missed that clash.
7. **Which families carry MFX.** Only [F:CoreI500] names MFX; the hub names it on Core 500, Core i500 and both Atoms. Neither the Ultra nor the Xeon family page or hub card mentions MFX: only [T], the 14A-E node card and the generated [S] put it there. V2 sized "9 cores, laptop families" for Ultra and Xeon without flagging this.
8. **MFX core counts were invented.** V1 gives one count: Atom "2 cores, compact" [H]. V2 turned that into 8-lane cores, and added "9 cores" for laptops and "4 cores" for Atom Ultra from its own throughput sizing. V1 has no lane or core structure for MFX.
9. **Atom wording was not read on the family pages.** [F:Atom500] and [F:AtomUltra500] say "BionzXR + QuickSync ISP camera pipeline", which does not name MFX and does name BionzXR on Atom 500. The hub says Atom 500 has "no BionzXR". V2 quoted only the hub line, read "camera pipeline" as "background capture review" (conflict 11), and never flagged the family-page wording.
10. **BionzXR core count on [T] was not flagged.** [T] says "BionzXR is a 06E tile with 8 high-performance cores"; Ultra has "up to 4" and Xeon 8 [F]. V2 never noted the clash.
11. **Background Processing was never covered.** V2 never addressed "Camera preview, screen recording". Screen recording is an encode job, which falls to MFX's fallback encode on the no-BionzXR lines.
12. **14A-E was not kept for the rest of the tile.** With MX-23 rejected, V1 keeps fallback encode (and everything but the decode lanes) on 14A-E. V2 assumed the whole tile moved (conflict 13: "Both move MFX to the 06E line"). Only the decode lanes moved. V2 also never quoted the 14A-E node card's role text.
13. **SKU-only lines were used as V1 facts.** The "LP Island active … MFX/IPU … wake on demand" line appears only on Atom SKUs (A and P). The "HDR via BionzXR tone-mapping" line (conflict 12) also appears on Atom 500 SKUs, which have 0 BionzXR cores. Both are generated lines, and V2 did not mark which lines they come from.
14. **No V1 technology inventory.** V2 never listed every V1 technology with its V2 status. That table is now section 6.

## 8. Open V1 conflicts for Francis (no defaults taken)

1. Max Resolution "8K @ 60fps" vs AV1/AV2 rows at 8K120 [T].
2. Decode list: page (5 codecs) vs hub (adds H.266/VVC, VP8) vs SKU (adds H.266, no VP8).
3. Encode: page "H.264, H.265 (Limited)" vs hub "H.265, AV1, H.264".
4. "LP Island" label [H] vs Core i500 carrying MFX with no LP Island.
5. Which families carry MFX: Ultra and Xeon pages are silent.
6. Atom: hub "QuickSync MFX camera pipeline (2 cores, compact)" vs family page "BionzXR + QuickSync ISP camera pipeline"; and hub "no BionzXR" vs family page "BionzXR +" on Atom 500.
7. "8 high-performance cores" for BionzXR [T] vs up to 4 (Ultra) / 8 (Xeon) [F].
8. SKU "~35% lower power than BionzXR" vs [T] "parity with BionzXR decode" (1.2 W vs 1.15 W).
9. Fallback encode node: V1 14A-E; the decode lanes are now on 06E, so the tile spans two nodes unless Francis moves encode too.
