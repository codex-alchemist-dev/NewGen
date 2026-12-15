# Display (Intel 14A-E): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "One Controller. Six Displays. No Limits."
- "A unified display architecture that decouples rendering from presentation. Any GPU can output to any display simultaneously—without MUX switching, without latency, without compromise."
- Badges: "6 Simultaneous Displays", "16K@1200Hz Max Resolution (iDP)", "96-bit Color Depth (MCY)", "∞ No MUX Required"
- "The Unified Display Engine decouples the display controller from the GPU render pipeline."
- "iDP 1.0 ... Intel Display Protocol 1.0 is an evolution of the eDP standard"
- "Sony XCDLED (Direct In-Array Color micro-LED) represents the first commercial device targeting iDP 2× bandwidth and HDR capabilities."

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| D1 | "16K×9600@1200Hz, 96-bit ... ~4.7 Terabits per second" | FLAG | Arithmetic: 16384 × 9600 × 1200 × 96 = 1.81e13 bit/s = 18.1 Tbps. Page says 4.7 Tbps. Fix to 18.1 Tbps raw |
| D2 | "PCIe 6.0 ×16×3 theoretical peak: ~786 Gbps" | FLAG | PCIe 6.0 x16 is 64 GT/s x 16 lanes = 1,024 Gb/s per direction (about 128 GB/s). Three x16 = ~3.07 Tb/s per direction. The page's 786 Gbps is wrong |
| D3 | "~256 GB/s per ×16 lane" | FLAG | PCIe 6.0 x16 is ~128 GB/s per direction (256 GB/s bidirectional). Say which |
| D4 | "Three lanes sum to ~768 Gbps raw" | FLAG | Mixes GB/s and Gb/s. Redo from D2 |
| D5 | "96-bit color: 32-bit RGB + 16-bit C + 16-bit Y" | FLAG | That is 32×3 + 16×2 = 128 bits. Also the badge says "RGB + MCY" but the page lists only C and Y, no M. My pick: 96 bits = six primaries at 16 bits each (R, G, B, M, C, Y), which matches the 6-primary model. Coordinator to confirm (Q6) |
| D6 | "Sony XCDLED ... native RGB with independent cyan and yellow subpixels" | PROPOSED (awaiting Francis) | XCD-LED is 6-primary (RGBMCY, PureTone) on the NewGen page. This page says C and Y only. Align with XCD-LED page |
| D7 | Protocol table: iDP 16K 1200 Hz 96-bit; DP 2.1b UHBR20 16K 480 Hz 32-bit | KEEP (S) | |
| D8 | "LPiGPU" and "HPiGPU" names | CHANGED | Use Druid (06E, Xe4E) and Elementalist (04A, Xe5) |
| D9 | "PCIe 6.0 ×16×3" as the display fabric | CHANGED | Kept decision: tile-to-tile is photonic. Fabric becomes photonic, edge outputs stay electrical (Q1) |
| D10 | HDR10+ Ultra 10,000 nits; Dolby Vision 2 | KEEP (S) | Format names must be checked against licence status |
| D11 | "Dual high-refresh (1200 Hz) stereo output ... per-eye 8K@1200Hz" | FLAG | 8K × 4320 × 1200 × 2 eyes × 96 bit ≈ 8.0 Tbps. Same fabric problem |

## New engines (kept decision, not in V1)
- Late-warp engine, beam-raced slice warp, HW XeLL, flip metering. These are new. Each needs its own ledger entry once the spec exists.

## Surpass list
1. No-MUX multi-GPU output: any GPU to any display, zero switch cost (G as a design, several shipping laptops use MUX today; S for V2).
2. Photonic display fabric, so 16K-class bandwidth is not limited by electrical PCIe (S).
3. 96-bit transport for 6-primary panels (S). Lineage: Sony XCD-LED and CRT-VR's PureTone 6-primary principle (NewGen internal).
4. Late-warp and beam-raced slice warp in the display tile: cuts motion-to-photon for VR output (S). Lineage: CRT-VR's motion-adaptive rendering (NewGen internal).

## V1 verbatim additions (audit item 4)
- Output row: "HDMI 2.2 | 10K (10240×4320) | 120 Hz | 32-bit (RGB) | Dolby Vision, HDR10+ | HDMI VRR".
- "iDP 1.0 over PCIe 6.0 ×16×3 is the native path; DP 2.1b UHBR20 and HDMI 2.2 serve as fallback bridges to legacy display ecosystems."
