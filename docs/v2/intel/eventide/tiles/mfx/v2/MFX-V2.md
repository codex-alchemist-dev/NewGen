**REJECTED (Francis, Dec 18 2026): every proposal in this report is rejected. Only Francis's own decision stands: the decode lanes move to Intel 06E. See `../V1-AUDIT.md`.**

# MFX QuickSync Low-Power · V2 (per-tile report)

Status: **PROPOSED throughout**, Dec 18 2026. One item is decided: **the decode lanes move to Intel 06E** (Francis, card, Dec 18). Everything else is proposed. Questions that are not node decisions carry a default, marked "default (proposed)", and sit on Francis's list (section 9). Work never waits on that list.

Scope: the MFX tile only. This report starts from the earlier MFX work (the combined-thread rounds 1–5 in `../README.md`, `../ROUND3-DECODE.md`, `../ROUND4-MX2-SIZING.md`, `../ROUND5-4K60-CUT.md`, and the handoff calc `round6_calc.py`). Every item there is kept (MX-1 to MX-12, M1, M2, M4) and re-checked for 06E. The rejected combined pitch is `../REPORT.md`.

Visual report (slide deck): https://claude.ai/artifact/9ic4qV9keJtfHBuSqudnMz (sources in `deck/`).

Numbers: `mfx_v2_calc.py` prints every figure here; its output is `mfx_v2_calc.out.txt`. Tags: **[V1]** page value, **[R]** repo V2 figure, **[S]** sourced, **[C]** computed here, **[A]** assumption.

## 0. Current baseline: V1 restored (Dec 18)

Every MFX fact below is V1 as written, quoted in `../V1-AUDIT.md` with page references. The one change is Francis's own decision. Sections 2–8 are the rejected V2 history and do not override this section.

| Item | Baseline |
|---|---|
| Partner | "Intel — Sole Partner" (tile page eyebrow). QuickSync lineage: "Intel's QuickSync video pipeline has delivered fixed-function hardware encode/decode since Sandy Bridge" (BionzXR page). Spec row kept as V1 wrote it: "Integration: Lunar Lake, Panther Lake". |
| Node | **Decode lanes: Intel 06E** (Francis, Dec 18). **Fallback encode and the rest of the tile stay on Intel 14A-E**, as V1 says ("Process Node: Intel 14A-E"; hub 14A-E card: "Battle-proven 14A for cost-optimal, reliable ancillary tiles"). The tile therefore spans two nodes. |
| Tile class | "Media Decode Engine"; "Decode-First" design philosophy; "AV2 Decode Ready". |
| Decode | Page: "H.264, H.265, AV1, AV2" plus VP9 (codec table). Hub: "AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8". The difference is open (Francis's list). |
| Fallback encode | Page: "H.264, H.265 (Limited)". Hub: "H.265, AV1, H.264". Open. |
| Max resolution | "8K @ 60fps" (spec row); the codec table lists AV1 and AV2 at 8K 120 fps. Open. |
| Power | V1 figures stand: H.264 4K60 0.6 W, H.265 8K60 0.8 W, AV1 8K120 1.0 W, AV2 8K120 1.2 W, VP9 4K60 0.7 W; "Typical Power 0.8–1.2W (streaming)"; "up to 35% lower power consumption than Panther Lake's previous-gen QuickSync" (1.85 W → 1.2 W); "efficiency parity with BionzXR decode" (1.15 W). |
| Thermal | "Low-power, passive-friendly". |
| Core counts | V1 gives one: Atom 500 "QuickSync MFX camera pipeline (2 cores, compact)" (hub). No other family has a V1 MFX core count, and V2 sets none. |
| Families that carry MFX | Family page: Core i500 ("2DKanvas, MFX QuickSync, IPU camera pipeline"). Hub cards: Core 500 ("2DKR, MFX QuickSync"), Core i500, Atom 500, Atom Ultra 500 ("Single BionzXR core (tiny) + QuickSync MFX"). The Ultra and Xeon family pages and hub cards do not mention MFX (open). |
| Families without BionzXR | Core 500 ("No BionzXR media cores"), Core i500 ("No BionzXR"), Atom 500 on the hub ("no BionzXR"). On these lines MFX is the only media block, as the SKU pages also say ("the primary media block on this line — decode-focused"), and its "(Limited)" fallback encode is the only hardware encode on the package. That covers call encode and screen recording. Atom 500's family page says "BionzXR + QuickSync ISP camera pipeline", which conflicts (open). |
| Use cases | Streaming playback ("→ Battery life +15–20%"); video calls ("Multiple concurrent streams remain smooth"); background processing ("Camera preview, screen recording, and media review run independently"). |
| LP Island | Hub label "Low-Power Decode Engine · Intel 14A-E · LP Island". It conflicts with Core i500, which has "No Low Power Island" and carries MFX (open). |
| SKU-only lines | Generated; never used as V1 facts. "LP Island active … MFX/IPU and the LPNPU wake on demand" appears on Atom SKUs only. "via BionzXR tone-mapping" appears on SKUs with 0 BionzXR cores. |

## 1. V1 framing (verbatim, for reference)

Read in full: `Intel/Eventide/Tile/MFX`. Read in context: hub `Intel/Eventide/index.html` (node cards, "Media & Codec Tiles", family cards), `Tile/BionzXR`, `Tile/IPU`, all six `Family/*` pages, and the MFX, memory and Kache rows of all 107 `SKU/*` pages.

V1 headline and identity lines (reference only; V2 headlines are Francis's to set):
- "Streaming Without the Tax."
- "The always-on decode engine that handles the routine — so BionzXR stays free for the extraordinary."
- "MFX QuickSync Low-Power on Intel 14A-E is the architectural heart of efficient media consumption, routing Netflix decode, video calls, and background capture review through purpose-built silicon while BionzXR focuses on what it does best: encode intensity and computational complexity."
- "It's not a compromise; it's a partition: let each tile do what it was built for."
- "The result is a system that can sustain high-resolution, low-latency streaming indefinitely while keeping BionzXR fresh for the moments when encode performance or AI complexity matters most."
- Eyebrow: "LP Media Engine · MFX QuickSync · Intel 14A-E". Stats: "−35% Power vs PTL", "AV2 Decode Ready", "14A-E Process Node", "Decode-First Design Philosophy".
- Hub card: "Low-Power Decode Engine · Intel 14A-E · LP Island" / "Always-on low-power decode for streaming, playback, and background media tasks." / "Offloads BionzXR from routine decode work, freeing the full codec engine for encode and capture pipelines. Runs the entire video decode stack at up to 35% lower power than the previous-generation QuickSync on Panther Lake." / Decode "AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8" / Encode (limited) "H.265, AV1, H.264".
- Hub node card (14A-E): "Tiles built on 14A-E MFX QuickSync, IPU 8.2, 2DKR, …".

Spec table: Tile Class "Media Decode Engine"; Primary Decode "H.264, H.265, AV1, AV2"; Encode (Fallback) "H.264, H.265 (Limited)"; Max Resolution "8K @ 60fps"; Typical Power "0.8–1.2W (streaming)"; Thermal Design "Low-power, passive-friendly"; Integration "Lunar Lake, Panther Lake".

Codec table: H.264 4K 60 fps 0.6 W; H.265 8K 60 fps 0.8 W; AV1 8K 120 fps 1.0 W; AV2 8K 120 fps 1.2 W; VP9 4K 60 fps 0.7 W.

Chart: "1.85W PTL QuickSync (Previous Generation)", "1.2W MFX QuickSync LP (Intel 14A-E)", "1.15W BionzXR (Decode) (Decode-only workload)". Text: "maintains efficiency parity with BionzXR decode—without consuming a high-performance encode tile for routine video consumption."

Use cases: "Streaming Playback … → Battery life +15–20%"; "Video Calls … Multiple concurrent streams remain smooth without hogging computational resources. → Thermal headroom for encoding"; "Background Processing … → Stable frame rates, zero stutter".

SKU and family words (SKU pages were generated; where they conflict with a family page, the family page wins, Francis Dec 18):
- 51 SKUs: "AV2, AV1, H.266, H.265, H.264, VP9 decode · ~35% lower power than BionzXR for sustained playback".
- 56 SKUs (no BionzXR): "… VP9 decode · the primary media block on this line — decode-focused".
- 49 SKUs: "LP Island active for everyday light use — MFX/IPU and the LPNPU wake on demand under Thread Director."
- All SKUs: lithography row "Intel 14A-E · MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA".
- Atom 500: "QuickSync MFX camera pipeline (2 cores, compact)". Atom Ultra 500: "Single BionzXR core (tiny) + QuickSync MFX".
- Core i500: "2DKanvas, MFX QuickSync, IPU camera pipeline".

**Memory per family (V1 family pages; Kache presence from the Kache Kore V2 decision; this sets where MFX references live):**

| Family | Primary memory | Kache Kore | Source line |
|---|---|---|---|
| Atom 500, Atom Ultra 500 | LPDDR6X | **None** | Family: "No Compute Tile, no Elementalist GPU, no Kache Kore"; "LPDDR6X primary memory — no ZAM, no DDR6" |
| Core 500 | ZAM | Yes (Kache Kore V2: all non-Atom families) | Family: "Z-Angle Memory (ZAM), on-package, fanless" |
| Core i500 | **Conventional DDR6**, no ZAM | Yes (Kache Kore V2: all non-Atom families) | Family: "Conventional DDR6 — no Z-Angle Memory" |
| Core Ultra 500, Core Xeon 500 | ZAM (Ultra: "+ optional DDR6 expansion") | Yes | Family pages |

## 2. What V2 does to the tile — REJECTED

The tile's role follows V1: MFX takes the routine decode, BionzXR stays free for encode and capture. Headline and tagline wording for V2 is not proposed here.

On 06E, MFX becomes an array of small, slow, identical decode lanes grouped into **MFX cores**. Thread Director lights only the lanes a stream needs, on the lowest voltage rung that keeps up. A 4K60 stream drops from a 125 mW job to a **10 mW** job; an 8K120 peak drops from 1.0 W to **0.41 W**. Built to the efficiency of shipping 2021 silicon (M2), those halve again.

## 3. Decided: decode lanes on 06E (Francis, Dec 18)

What the move gives, from the 06E node record:
- 06E core rails run **0.20–0.45 V** normally [R: 06E DECISIONS, voltage rating ladder]. The Vmin Ladder sets hot arrays at 0.20, 0.25 or 0.30 V per island [R].
- Logic density 60× vs 22 nm, against 16× for 14A-E [R: tiles_x9.json]. A lane takes **0.54 mm² on 06E vs 2.03 mm² on 14A-E** [C].
- Signature-cell SRAM, 9.2× vs 22 nm, on the 0.45 V large-array rail [R]. V1's 4 MB on-tile buffer shrinks from 0.98 to **0.47 mm²** [C].
- Standby leakage ≤1 pA/µm at 0.30 V, 25 °C [R]; retention flip-flops hold state through sleep [R: 06E TECH-STACK].
- V1 conflict 1 ("LP Island" on a 14A-E tile) **resolves itself**: on 06E, MFX sits on the LP Island node in fact.

The cost of the move is speed per lane. At low voltage a 06E lane is slower than a 14A-E lane, so the tile buys throughput with more lanes:

| Rung | Lane rate (repo Ion model) | With Inversa gain | Energy vs V1 (E ∝ V²) | AV1 nJ/px | M2 nJ/px |
|---|---|---|---|---|---|
| 0.20 V | 19.9 Mpx/s | 29.0 | ×0.082 | 0.0205 | 0.0098 |
| 0.25 V | 30.0 | 43.6 | ×0.128 | 0.0320 | 0.0153 |
| 0.30 V | 38.1 | 55.4 | ×0.184 | 0.0461 | 0.0220 |
| 0.45 V | 55.9 | 81.3 | ×0.413 | 0.1038 | 0.0496 |

Basis: lane rate = 0.5 Gpx/s (a V1-design lane on 14A-E at 0.70 V, MX-4) × (Ion/V on 06E) ÷ (855 µA/µm ÷ 0.70 V on 14A-E). 06E Ion = 220·((V−0.12)/0.88)^1.3 [R: 06E ELECTRICAL §4], which **excludes Inversa's gain**. The "with Inversa" column applies the 1.33× internal gate gain that the 06E sheet assumes (C_d/|C_fe| = 0.25) [R/A]. Energy scales from V1's 0.70 V reference with equal capacitance, which is conservative: 06E's smaller devices switch less charge. If V1's figure was at 0.75 V, every 06E figure here falls another 13%.

## 4. Technologies

### 4a. Carried from the earlier MFX work — REJECTED (kept, re-checked for 06E)

| ID | Technology | Status in V2 |
|---|---|---|
| MX-1 | **Energy per pixel per codec.** AV1 0.25, AV2 0.30, H.265 0.40, H.264 1.21, VP9 1.41 nJ/px from the V1 table [C]. The older codecs cost 3–5× more per pixel than AV1. | Kept. On 06E every row scales by the rung factor above. |
| MX-2 | **AV2 at AV1's energy per pixel.** | Re-priced on 06E: needs 0.411 V and **77 lanes (+5)** at 8K120. Default (proposed): not taken at the peak; AV2 8K120 runs at 0.45 V on 72 lanes, **0.50 W against V1's 1.2 W**. Below 8K120 the array has spare lanes, so AV2 already runs on a low rung (4K60 AV2 **12.2 mW**). |
| MX-3 | **Concurrent-stream budget.** 4 × 1080p60 + 1 × 4K60 = 1.0 Gpx/s. | Kept. On 06E: 50 lanes at 0.20 V, **20 mW** (V1 rate: 250 mW). |
| MX-4 | **Identical lanes, scaled by count.** | Kept and grown: see MX-13. |
| MX-5 | **Lane stall counters to Thread Director.** | Kept. Joined by per-lane ageing monitors and bitstream-size telemetry (MX-15). Counter logic only. |
| MX-6 | **Battery line computed, not claimed.** 0.65 W saving vs PTL: +15% at a 5 W platform, +28% at 3 W, +48% at 2 W. | Kept for the V1 comparison. The 06E family figures are in section 6. |
| MX-7 | **Decode latency ≤ one frame** (8.3 ms at 120 fps). | Kept. Lanes are sized to finish a frame inside its interval on the chosen rung. |
| MX-8 | **VVC and VP8 on the page.** VVC 8K60 as HEVC's row, VP8 4K60 as VP9's row (neighbouring V1 rows). | Kept (coordinator ruling, Dec 17). |
| MX-9 | **Higher top tier.** | Re-priced on 06E as MX-22. |
| MX-10 | **AV2 trade.** AV2 spends +20% decode energy per pixel for **~30% fewer bits** than AV1. | Kept. Source now the AV2 1.0 release: "approximately 30% better compression efficiency compared to AV1" (AOMedia, 2026). |
| MX-11 | **Bitstream read traffic** falls with the AV2 bit saving. | Kept. |
| MX-12 | **Decode in the camera-to-display chain** (≤ one frame). | Kept. |
| M1 | Light-load point at 0.65 V on 14A-E (93 mW at 4K60). | Superseded by the 06E rungs (10–23 mW). |
| M2 | **Lanes built to the 0.12 nJ/px class.** Samsung's ISSCC 2021 paper 4.8, "An Area and Energy Efficient 0.12nJ/Pixel 8K 30fps AV1 Video Decoder in 5nm CMOS Process" [S], beat V1's 0.25 nJ/px five years earlier on an older node. | **Default (proposed): taken as the lane design target.** On 06E it gives 4K60 at **4.9 mW** and AV1 8K120 at **0.20 W**. The V1-basis figures stay beside it as the floor. |
| M4 | **Reference frames in Kache, compressed** (5.8 mW at 4K60, against 29 mW from ZAM). | Kept, **for Kache families only** (Core 500, i500, Ultra, Xeon). Atom has no Kache: see MX-24. |

### 4b. New in V2 (all PROPOSED) — REJECTED

**MX-13. MFX Cores: 8-lane clusters on 06E.** The decode engine is built from one block, the lane, eight to a core, so MFX scales by count like every Eventide block. A V1-design MFX was eight lanes; one MFX core now carries the same eight lanes on a quarter of the silicon.
- Laptop families: **9 cores, 72 lanes, 39.0 mm²**. Sized so V1's top tier, AV1/AV2 8K120 (3.98 Gpx/s), runs on the 0.45 V top rung [C].
- Against V1's eight-lane decode logic on 14A-E (16.2 mm²), that is **2.4× the area**. With Inversa's gain counted, 49 lanes do the job: **26.5 mm², 1.6×** [C]. The array is sized on the conservative model until Inversa's drive gain is measured.
- At V1's area (16.2 mm²), only 30 lanes fit: 1.68 Gpx/s at 0.45 V, which misses even 8K60. Holding V1's tier is what costs the area. Default (proposed): 9 cores; on Francis's list.
- Atom 500: **2 cores** (V1's "2 cores, compact"), 16 lanes, 8.7 mm², 0.89 Gpx/s top: 4K60 on 14 lanes at 0.30 V. Atom Ultra 500: **4 cores** (default, proposed), 32 lanes, 17.3 mm², 1.79 Gpx/s top: 8K30 and 4K120.

**MX-14. Lowest-Rung Decode.** For each stream, Thread Director picks the lowest Vmin Ladder rung whose lane count fits in the array, and power-cuts every other lane. With 72 lanes, everything up to 4K120 and the call gallery runs on the 0.20 V rung. 4K60 AV1 by rung: 0.20 V **10.2 mW** (25 lanes), 0.25 V 15.9 mW, 0.30 V 23.0 mW, 0.45 V 51.7 mW [C]. The headline holds on any rung the ladder settles on: worst case 23 mW, still **5.4× below V1's rate** (125 mW). Based on wide-and-slow, the second of HWTD's two power levers (06E ELECTRICAL §7g) [R].

**MX-15. Bits-Ahead Pacing.** A frame's compressed size is known before its first pixel is decoded, and entropy-decode work tracks bits. Lanes read the next frames' sizes from the bitstream buffer and hand Thread Director the work ahead, so the rung and lane count are set before each frame, never after a stall. Frame-level DVFS for video decode from workload prediction is published practice (Choi, Pedram et al., MPEG decoder DVFS, ICCAD 2002 / DAC 2004) [S]. Telemetry only; zero area beyond counters.

**MX-16. Lane-per-Stream Calls.** Every incoming call stream owns its own lanes, with no context switching between participants. A 49-tile gallery (7 × 7, 360p30 each) is 0.34 Gpx/s: **17 lanes at 0.20 V, 6.9 mW** (3.3 mW with M2), against 85 mW at V1's rate [C]. One 1080p30 call stream: 4 lanes, **1.3 mW** (V1 rate 15.6 mW). This puts numbers behind V1's "Multiple concurrent streams remain smooth".

**MX-17. Skip-Map Damage Hints.** Blocks a codec marks as skipped (zero residual, zero motion) are pixels that did not change. MFX already knows them, so it hands the Display tile and 2D Kanvas a per-frame damage map at no extra cost, and the panel rewrites only what moved. At the Display tile's drive figure (373 µJ per full 4K frame [R: Display/2DKR agreed basis]), 4K60 drive falls from 22.4 mW to **15.7 / 9.0 / 2.2 mW** at 30 / 60 / 90% skip [C; skip share is content-dependent, A]. Cross-tile: needs Display and 2D Kanvas to accept the map (through the coordinator).

**MX-18. Grain at Scanout.** AV1 and AV2 film grain is a decoder-side synthesis applied to output frames only; it never enters a reference frame (AV1 spec) [S]. MFX writes the clean frame and passes the grain parameters with it; 2D Kanvas adds the grain while composing. The stored frame stays smooth, so it compresses better and skips more (MX-17). Cross-tile with 2D Kanvas.

**MX-19. Protected Lanes.** Premium 4K and HDR streams require a hardware-protected decode path. Each lane decrypts at its input (AES, CENC/CBCS), keys arrive from the PSM security tile, and references and output frames live in a TME-MK-encrypted region (V1: TME-MK on every SKU) [R]. Nothing in the clear leaves the tile. This is what lets "Netflix, YouTube, Disney+ … run at native resolution" hold for protected 4K. Area: one small AES block per lane (not sized).

**MX-20. Self-Fencing Lanes.** Any stream below 8K120 leaves lanes idle, so a lane that fails its ageing monitor is fenced by Thread Director and the stream moves to a neighbour. This follows the 30-year rule (fence on real failure only, no spare cores, no runtime derating) [R: FRANCIS-DECISIONS]. Zero cost.

**MX-21. Codec-Tiered Lanes.** Only AV1 and AV2 need all 72 lanes (8K120). H.265 and VVC need 67 lanes for 8K60 at 0.25 V or 36 at 0.45 V; H.264, VP9 and VP8 need 9 lanes for 4K60 at 0.45 V. The shared reconstruction path (inverse transform, motion compensation, loop filters) is common to every lane; the legacy entropy front-ends sit on a subset of lanes. Saves area; not sized (no per-codec area split read yet).

**MX-22. Reach tier: 16K60 or 8K240 at under V1's 8K120 power.** 7.96 Gpx/s needs **143 lanes** (98 with Inversa), **77.5 mm²** (53.1 mm²), and draws **0.83 W** AV1 (**0.40 W** with M2), below V1's 1.0 W for 8K120 [C]. 16K60 matches NewGen's own 16K display line (Display tile, XCD-LED); 8K240 would overlap BionzXR's V1 AV1 8K240 decode. Option for Francis; not the default.

**MX-23. Fallback encode moves with the lanes.** V1's "Encode (Fallback): H.264, H.265 (Limited)" stays on the tile and moves to 06E with the lanes, so MFX remains one tile on one node. **Node question: on Francis's list.** Default (proposed): moves.

**MX-24. Ref-Resident 1080p (Atom).** Atom has no ZAM and no Kache, so references would go to LPDDR6X: at 4K60 that is 24 Gb/s, **72 mW** raw or 43 mW compressed (at 3.0 pJ/bit [A]: ~4 pJ/bit LPDDR5X class, −20–30% for LPDDR6 per SK hynix and Synopsys [S]). For the phone's everyday 1080p, all eight compressed reference slots fit on the tile: 18.7 MB in **2.2 mm²** of 06E SRAM. Cell: the **0.010 µm² signature cell** on the 0.45 V large-array rail (not the 0.013–0.014 µm² assist cell). 149.6 Mbit of bitcells is 1.50 mm²; at about **68% array efficiency** (the CACTI-based 9.2× model's periphery share) that is 2.2 mm², about 68 Mbit/mm² overall. On the assist cell it would be about 3.0 mm². Reference reads from LPDDR6X then fall to zero, with spill only when compression misses. 1440p would need 3.9 mm². Default (proposed): Atom and Atom Ultra carry it; laptop families use Kache (M4) instead.

**MX-25. Per-codec peak table on 06E (V1 rows re-priced).** At the lowest rung that fits in 72 lanes, V1 basis: H.264 4K60 **0.049 W** (V1 0.6 W); VP9 4K60 **0.057 W** (0.7 W); H.265 8K60 **0.102 W** (0.8 W); AV1 8K120 **0.413 W** (1.0 W); AV2 8K120 **0.496 W** (1.2 W) [C].

## 5. V2 spec sheet (V1 → V2, proposed) — REJECTED

| Spec | V1 | V2 |
|---|---|---|
| Node | Intel 14A-E | **Intel 06E** (decided) |
| Structure | — | MFX cores of 8 lanes; 9 cores laptop, 4 Atom Ultra, 2 Atom |
| Top tier | "8K @ 60fps" header; AV1/AV2 8K120 in the codec table | **8K120 AV1/AV2, 8K60 H.265/VVC** (default); 16K60 or 8K240 as a reach option |
| 4K60 AV1 decode | 125 mW at V1's rate | **10.2 mW** (0.20 V); 4.9 mW with M2; ≤23 mW on any rung |
| 8K120 AV1 peak | 1.0 W | **0.41 W**; 0.20 W with M2 |
| Typical power | "0.8–1.2W (streaming)" | 8K streaming 0.10–0.50 W; 4K streaming 5–23 mW |
| vs PTL QuickSync, V1's chart point (1.2 W) | −35% (1.85 → 1.2 W) | **0.50 W, −73%** (the AV2 8K120 row, 0.45 V) |
| vs BionzXR decode (V1 1.15 W) | "parity" (page) | **−57%** at the same row |
| Call gallery 7 × 7 | — | 6.9 mW |
| References | — | Kache families: Kache, compressed (5.8 mW at 4K60). Atom: on-tile at 1080p (0 mW) |
| Panel | — | Skip-map damage hints; grain at scanout |
| Protection | — | Protected Lanes (PSM keys, TME-MK frames) |

## 6. Battery effect — REJECTED (families ledger round 4h basis, Kache families)

Taking the 4h ledger's MFX lines (4K video 93 mW, call 11.7 mW) down to the 06E figures, draw = loads ÷ 0.9:

| Laptop | 4K video, V1 basis (−82.8 mW) | 4K video, M2 (−88.1 mW) | Call (−10.4 / −11.1 mW) |
|---|---|---|---|
| 16" / 70 Wh | 109 → **127 h** | 129 h | 88 → 89 h |
| 14" / 70 Wh | 126 → 151 h | 153 h | 101 → 103 h |
| 16" / 99 Wh | 154 → 180 h | 182 h | 124 → 126 h |
| 14" / 99 Wh | 178 → **213 h** | 216 h | 142 → 145 h |

Video gains a sixth of its runtime. Calls barely move, because decode was already small there; the call's levers are encode and the camera (BionzXR and IPU threads). These hours are the families thread's ledger with only the MFX line changed; that thread owns the ledger.

## 7. V1 conflicts and the defaults taken — REJECTED

| # | Conflict | Default (proposed) |
|---|---|---|
| 1 | "LP Island" on a 14A-E tile | **Resolved by the 06E move** |
| 2 | Header "8K @ 60fps" vs codec table 8K120 | 8K120 for AV1/AV2, 8K60 for H.265/VVC |
| 3 | Hub decode list has VVC and VP8; page does not | Added (MX-8) |
| 4 | Hub encode "H.265, AV1, H.264" vs page "H.264, H.265 (Limited)" | Page wins; AV1 encode belongs to BionzXR |
| 5 | "Battery life +15–20%" has no method | MX-6 line, plus section 6 hours |
| 6 | "Up to 35%" vs Intel's own 14A-vs-18A 35% | Kept apart by wording; V2 adds the −73% figure |
| 7 | AV2 costs 20% more per pixel than AV1 | Stated as a trade (MX-10) |
| 8 | SKU "~35% lower power than BionzXR" vs page "parity" | The SKU line is generated, so the page and hub basis wins: the 35% is against PTL QuickSync. On 06E MFX is also −57% against V1's BionzXR decode figure, stated as a fact, not as the SKU line |
| 9 | "Typical Power 0.8–1.2W (streaming)" matches only the 8K rows | Restated as 8K and 4K figures (section 5) |
| 10 | Spec row "Integration: Lunar Lake, Panther Lake" on an Eventide tile | Read as QuickSync lineage; V2 sheet says "Eventide, every family" (the IPU retired its similar line) |
| 11 | Atom calls MFX a "camera pipeline (2 cores, compact)" | Kept: 2 MFX cores; "camera" read as V1's "background capture review" |
| 12 | SKU "HDR10+ Ultra, Dolby Vision 2 (via BionzXR tone-mapping)" means HDR playback wakes BionzXR, against the partition | Flag only. Default: V1 kept; MFX passes HDR metadata with each frame |
| 13 | Hub node card lists MFX under 14A-E; SKU lithography row lists "Intel 14A-E · MFX, …" | Both move MFX to the 06E line (follows the decision) |

## 8. What has to come true — REJECTED

- **Lane speed at low voltage.** The sizing uses the 06E Ion model without Inversa. A measured Inversa drive gain shrinks the array by a third; a slower device than the model grows it.
- **Energy basis.** E ∝ V² from a 0.70 V reference with equal capacitance. Smaller 06E devices make this conservative.
- **M2.** The Samsung figure is a title figure; voltage, area and clock were not found in this pass.
- **Large buffers.** Line and reference buffers sit on the 0.45 V large-array rail, not the 0.20 V rung. Their share of decode energy is not split out here.
- **LPDDR6X pJ/bit** is an assumption (no absolute figure found).
- **Skip share** for MX-17 is content-dependent.

## 9. Francis's list: open V1 conflicts (no proposed answers)

1. Max resolution: "8K @ 60fps" spec row vs AV1/AV2 at 8K 120 fps in the codec table (tile page).
2. Decode list: tile page (H.264, H.265, AV1, AV2, VP9) vs hub (adds H.266/VVC, VP8) vs SKU pages (H.266, no VP8).
3. Fallback encode: tile page "H.264, H.265 (Limited)" vs hub "H.265, AV1, H.264".
4. "LP Island" on the hub card vs Core i500, which has no LP Island and carries MFX.
5. Which families carry MFX: the Ultra and Xeon family pages and hub cards do not mention it.
6. Atom: hub "QuickSync MFX camera pipeline (2 cores, compact)" vs family page "BionzXR + QuickSync ISP camera pipeline"; hub "no BionzXR" vs family page "BionzXR +" on Atom 500.
7. BionzXR "8 high-performance cores" (MFX tile page) vs "up to 4" (Ultra) and "8×" (Xeon) on the family pages.
8. SKU "~35% lower power than BionzXR" vs tile page "efficiency parity with BionzXR decode" (1.2 W vs 1.15 W).
9. Fallback encode node: V1 puts it on 14A-E, while the decode lanes are now on 06E, so the tile spans two nodes.

## Sources

- V1: `Intel/Eventide/Tile/MFX`, hub, `Tile/BionzXR`, `Tile/IPU`, `Family/*`, 107 `SKU/*` pages.
- V2 repo: `docs/v2/intel/nodes/06E/{ELECTRICAL,DECISIONS,TECH-STACK,LOW-VOLTAGE-0.2V}.md`, `nodes/14A-E/ELECTRICAL.md`, `nodes/NODE-COMPARISON.md`, `eventide/FRANCIS-DECISIONS.md`, `eventide/floorplan/tiles_x9.json`, `eventide/families/ACTIVE-LEDGER.md`, earlier MFX rounds in `../`.
- Samsung, ISSCC 2021 paper 4.8: [isscc-kb entry](https://isscc-kb.pages.dev/years/2021_p4.html), [AMiner](https://www.aminer.cn/pub/604b418891e0117f82f3dd5c/an-area-and-energy-efficient-nj-pixel-k-fps-av-video-decoder).
- AV2 1.0: [AOMedia, "AV2: What the Final Specification Means for Implementers"](https://aomedia.org/blog%20posts/AV2-What-the-Final-Specification-Means-for-Implementers/); [AOMedia release](https://aomedia.org/press%20releases/Alliance-for-Open-Media-Releases-AV2-Codec/).
- Decoder DVFS: [Choi, Pedram et al., MPEG decoder DVFS (ICCAD 2002)](https://coldflux.usc.edu/~massoud/Papers/mpeg2-dvfs-iccad02.pdf).
- Decode energy history: [arXiv 2402.09001](https://arxiv.org/abs/2402.09001). Reference caching: [MIT 4K HEVC decoder](https://mtlsites.mit.edu/annual_reports/2013/people/mehul-tikekar).
- LPDDR6 vs LPDDR5X power: [Tom's Hardware, SK hynix LPDDR6](https://www.tomshardware.com/pc-components/dram/sk-hynix-introduces-turbocharged-lpddr6-33-percent-faster-and-20-percent-more-power-efficient-than-lpddr5x-16gb-chips-deliver-10-7-gbps-uses-10nm-node); [Synopsys](https://www.synopsys.com/blogs/chip-design/lpddr6-vs-lpddr5x-lpddr5-differences.html).
