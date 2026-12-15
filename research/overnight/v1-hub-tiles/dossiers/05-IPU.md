# Dossier 05 — Intel IPU 8.2 (Image Processing Unit)

Source: `main` @ e240fba. `Tile_IPU.txt`, `HUB.txt:1114-1134`, catalog `ipu`.

## 1. What it is
Intel × Sony Semiconductor ISP tile on **Intel 14A-E**: 8-stage RAW pipeline up to 201 MP, native tethering of Sony α / Cinema Line cameras over USB-C/Thunderbolt, LPNPU scene AI, hand-off to BionzXR for encode.

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Eyebrow | "Image Processing Unit · IPU 8.2 · Intel × Sony · Intel 14A-E" |
| Headline | "201 Megapixels. Zero Compromise." |
| Sub | "Professional image acquisition, AI-assisted scene classification, and native Sony integration in a single tile." |
| Stats | "201 MP Max Resolution" · "Thunderbolt 5 Native Sony TB5" · "8 Stages ISP Pipeline Depth" · "AI-Assisted LPNPU Scene AI" |
| Partner | "Intel × Sony Semiconductor" |
| Hub (`HUB.txt:1115-1122`) | "Image Processing Unit · Intel × Sony · 14A-E" / "Intel IPU 8.2" / "201MP Camera Pipeline · Intel 14A-E · Sony Native Integration" / "Eventide's Image Processing Unit supports up to 201 megapixel camera input, with Sony α-series and Cinema Line plug-and-play via USB-C and Thunderbolt 5…" |
| Hub chips | "INTEL × SONY SEMICONDUCTOR" · "α-SERIES NATIVE" |
| Catalog | tagline "201 megapixels. Zero compromise."; "native USB-C/Thunderbolt camera ingestion — no external ISP required"; "Feeds directly into BionzXR for hardware encode of camera pipelines without round-tripping through system memory." |
| Competitive line | "Traditional USB3 capture cards are passive bridges. IPU 8.2 is an active processor" |

## 3. Specs (tile page table + text)
| Spec | Value |
|---|---|
| Max sensor | 201 MP (Bayer CFA, 16-bit RAW) |
| Output depth | 10/12/16-bit per component |
| Pipeline | 8 stages: RAW input · Demosaic & WB · Multi-frame HDR · Multi-band NR · Lens distortion · LPNPU scene classification · Colour grading & scaling (Rec. 2020) · Encode & output (H.265/VP9 or lossless) |
| AI | LPNPU, <40 ms inference |
| Interface | "Thunderbolt 5 native; USB 3.2 Gen 2x2 (20 Gbps) tunneling"; "enumerates as a USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode" |
| Latency | <85 ms (24 MP) → <120 ms (201 MP); video "Sub-40 ms video pipeline latency" |
| Codecs | H.265, VP9, "BionzXR (Sony native)", ProRes intermediate |
| Cameras | "α7 IV+ (USB-C), α1 II, α1R, FX3, FX6 MK II, α8R (Thunderbolt 5)" |
| Lenses | "Sony E-mount, RF-mount, PL-mount via LUT; 200+ factory profiles"; text: "Sony FE, RF, and third-party mount profiles" |
| Power | 8.5 W active / 0.3 W standby |
| Memory | 256 MB SRAM (frame buffers) + 1 GB eSRAM (LUT storage, AI models) |
| Node | "Intel 14A-E (Lunar Lake / Meteor Lake era)" |
| Protocols | "Sony's proprietary FCI (Fast Compact Interface) metadata"; "Single USIC (Universal Serial Interface Controller)" |
| Lens learning | profiles learned on first connection, persisted on APU |
| AI models | "burned into the IPU's on-die neural compute fabric at manufacture; Sony and Intel co-optimize these models annually" |
| Use cases | Professional Photography · Video Production & Monitoring · Machine Vision & Scientific Imaging |

## 4. Connections
LPNPU (stage 6), BionzXR (encode; BionzXR also claims "Sony USB-C / TB5 plug-and-play RAW ISP"), I/O tile (TB ports), Display (external monitor preview), Atom: no IPU listed in phone family cards (MFX acts as "camera pipeline", Atom Ultra has "Single BionzXR core (tiny)" as "phone camera ISP" per tile-sizes).

## 5. Lineage
Intel IPU line (IPU6 in Tiger/Alder Lake, IPU7 in Lunar Lake). V1 calls it 8.2 with no stated predecessor. Sony lineage via BIONZ/α. 

## 6. Inconsistencies & errors
1. **Bandwidth can't carry the headline**: 201 MP × 16 bit = 3.22 Gbit/frame; at 20 Gbps that's **6.2 fps** max, and 0.16 s per frame just to transfer — above the "<120 ms (201 MP)" latency.
2. **Interface naming**: USB 3.2 Gen 2x2 over "Thunderbolt 5 alt-mode" — TB5 is USB4 v2 (80/120 Gbps, real-world fact, Intel TB5 brief); a 20 Gbps USB 3.2 enumeration throws away 75 % of TB5.
3. **Node note is wrong in real-world terms**: Lunar Lake/Meteor Lake did not use 14A (14A is post-18A). Remove "(Lunar Lake / Meteor Lake era)".
4. **"RF-mount"** is Canon's mount; Sony is E/FE. Lists also differ (text: FE/RF/third-party; table: E/RF/PL).
5. **Fictional/uncertain camera models**: α1R, α8R, FX6 MK II are not real Sony products as of my knowledge; FX3 has no TB5. α7 IV "via USB-C hub adapter". Needs a decision whether V2 names future products.
6. **Memory size**: 1 GB eSRAM + 256 MB SRAM on a 14A-E tile. Bitcells alone at ~0.02 µm² ≈ 10.7 Gbit × 0.02 = **~215 mm²** (before periphery). Catalog box is 4.4×5.0×1.4² ≈ **43 mm²**. Off by ~5×.
7. **Where does the AI run?** Hub & page: LPNPU co-processing; page also: models "burned into the IPU's on-die neural compute fabric". Two engines.
8. **Latency trio**: <40 ms AI, <85 ms 24 MP, "Sub-40 ms video pipeline latency".
9. **Ingest duplication with BionzXR** ("Sony USB-C / TB5 plug-and-play RAW ISP" is a BionzXR spec on the hub).
10. Hub calls Sony support "USB-C and Thunderbolt 5" while the I/O tile is Thunderbolt **6**.
11. 8.5 W active is high for an ISP (phone ISPs are ~1 W).

## 7. Derived
- At TB5 80 Gbps: 201 MP 16-bit → 24.9 fps; at TB6 160 Gbps → 49.7 fps.
- 24 MP 14-bit frame = 336 Mbit → 16.8 ms at 20 Gbps, so <85 ms E2E at 24 MP is consistent.

## 8. Open questions
1. Should Sony tethering run over TB6/USB4 at full rate (not USB 3.2 Gen 2x2)?
2. Who owns camera RAW ingest: IPU or BionzXR?
3. IPU on Atom phones — does the phone ISP live in BionzXR (Atom Ultra) and MFX (Atom)?
4. Real or future Sony camera names?
5. Fix memory sizing (e.g. 256 MB in Kache instead of on-tile)?
