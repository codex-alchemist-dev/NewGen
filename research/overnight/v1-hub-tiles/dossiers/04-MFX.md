# Dossier 04 — MFX QuickSync (Low-Power media decode tile)

Source: `main` @ e240fba. `Tile_MFX.txt`, `HUB.txt:1099-1113`, catalog `mfx`, `tile-sizes.js` (`MFX_ANCHOR_CORES = 6`).

## 1. What it is
A decode-first, always-on media tile on **Intel 14A-E** that takes routine playback/calls off the 8-core BionzXR encode tile. "Not a compromise; it's a partition."

## 2. V1 framing — verbatim
| Where | Exact text |
|---|---|
| Partner line | "Intel — Sole Partner" |
| Eyebrow | "LP Media Engine · MFX QuickSync · Intel 14A-E" |
| Headline | "Streaming Without the Tax." |
| Lede | "The always-on decode engine that handles the routine — so BionzXR stays free for the extraordinary. MFX QuickSync Low-Power on Intel 14A-E is the architectural heart of efficient media consumption, routing Netflix decode, video calls, and background capture review through purpose-built silicon while BionzXR focuses on what it does best: encode intensity and computational complexity." |
| Stats | "−35% Power vs PTL" · "AV2 Decode Ready" · "14A-E Process Node" · "Decode-First Design Philosophy" |
| Key lines | "streaming decode—the routine work that runs 24/7 in the background—is the architectural anti-pattern for a tile of that caliber." / "It's not a compromise; it's a partition: let each tile do what it was built for." |
| Hub (`HUB.txt:1099-1105`) | "LP Media Engine · Intel 14A-E" / "MFX QuickSync" / "Low-Power Decode Engine · Intel 14A-E · LP Island" / "Always-on low-power decode for streaming, playback, and background media tasks. Offloads BionzXR from routine decode work, freeing the full codec engine for encode and capture pipelines. Runs the entire video decode stack at up to 35% lower power than the previous-generation QuickSync on Panther Lake." |
| Catalog tagline | "Streaming, without the power tax." |

## 3. Specs
| Spec | Tile page | Hub | Catalog |
|---|---|---|---|
| Decode | H.264, H.265, AV1, AV2 (+VP9 in table) | AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8 | AV2, AV1, H.266/VVC, H.265, H.264, VP9 |
| Encode | "H.264, H.265 (Limited)" fallback | "H.265, AV1, H.264" (limited) | — |
| Max res | 8K @ 60fps (property table) | — | — |
| Typical power | 0.8–1.2 W streaming | — | — |
| Power vs PTL | 1.85 W PTL → 1.2 W MFX (−35 %); BionzXR decode 1.15 W | −35 % vs PTL QuickSync | "roughly 35% lower" |
| Thermal | "Low-power, passive-friendly" | | |
| "Integration" | "Lunar Lake, Panther Lake" | | |
| Codec table | H.264 4K60 0.6 W · H.265 8K60 0.8 W · AV1 8K120 1.0 W · AV2 8K120 1.2 W · VP9 4K60 0.7 W | | |
| Use-case outcomes | Streaming "→ Battery life +15–20%"; Calls "→ Thermal headroom for encoding"; Background "→ Stable frame rates, zero stutter" | | |
| Cores | not stated on page; `tile-sizes.js` anchors MFX at **6 cores** on Core lines; Atom 500 "QuickSync MFX camera pipeline (2 cores, compact)" | | |

## 4. Connections
BionzXR (partition partner; "Feeds directly from the IPU tile… works alongside the lower-power MFX tile"), LP cluster / AFFINITY (playback without waking Compute/BionzXR), Atom (MFX doubles as the **camera pipeline** on Atom 500 since there is no BionzXR).

## 5. Lineage
Previous-gen comparison: Panther Lake QuickSync. "Integration: Lunar Lake, Panther Lake" reads as lineage.

## 6. Inconsistencies
1. **The premise undercuts itself**: BionzXR decode (1.15 W) is *lower* than MFX (1.2 W). Page says "maintains efficiency parity with BionzXR decode", but the selling point is power. The real argument (keep a big tile gated) is in the text but not in the numbers.
2. **"Max Resolution 8K @ 60fps"** vs table AV1/AV2 **8K120**.
3. **Encode list**: tile page H.264/H.265 only; hub adds AV1.
4. **Decode list**: tile page misses VVC and VP8 that hub and catalog list.
5. **"LP Island" label** in the hub on a 14A-E tile; LP Island is the 06E UHE+LPE tile.
6. **"Most power-efficient silicon in the package"** on the mature 14A-E node while 06E is the "Efficiency-First Node" (+54 % PPW vs 14A).
7. **"Integration: Lunar Lake, Panther Lake"** — meaningless as an Eventide spec.
8. Atom 500 uses MFX as a "camera pipeline" — the MFX page never mentions camera/ISP work.
9. Footer says "Intel (Sole)"/"Intel — Sole Partner"; fine but contrasts with BionzXR's Sony co-dev.

## 7. Derived
- Catalog box 4.8×5.4 mm ×1.4² → 6.72×7.56 ≈ **50.8 mm²** rendered for a ~1 W decode block — oversized vs a real media engine (~10–20 mm² on older nodes).
- 8K120 AV2 at 1.2 W ≈ 3.98 Gpx/s → ~0.30 nJ/px.

## 8. Open questions
1. Keep AV1 encode in MFX?
2. 8K60 or 8K120 ceiling?
3. Give MFX its own core count on Core lines (6, per tile-sizes)?
4. Make the power argument "BionzXR stays power-gated" instead of per-codec watts?
5. Add VVC + VP8 to the tile page?
