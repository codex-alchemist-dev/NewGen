# MFX QuickSync LP (Intel 14A-E): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "Streaming Without the Tax."
- "The always-on decode engine that handles the routine — so BionzXR stays free for the extraordinary."
- Badges: "Intel — Sole Partner", "LP Media Engine · MFX QuickSync · Intel 14A-E"
- Stats: "−35% Power vs PTL", "AV2 Decode Ready", "14A-E Process Node", "Decode-First Design Philosophy"
- "Intel QuickSync Low-Power on Intel 14A-E ... up to 35% lower power consumption than Panther Lake's previous-gen QuickSync"
- Comparison chart: "PTL QuickSync 1.85W", "MFX QuickSync LP 1.2W", "BionzXR (Decode) 1.15W"

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| M1 | −35% vs PTL | KEEP | 1.2 vs 1.85 W = −35%, arithmetic correct |
| M2 | "Battery life +15–20%" | PROPOSED (awaiting Francis) | No basis shown. Mark S or remove |
| M3 | "Max Resolution 8K @ 60fps" in property table | PROPOSED (awaiting Francis) | Codec table says AV1 8K 120 fps and AV2 8K 120 fps. Pick one: 8K120 |
| M4 | "Thermal Design: Low-power, passive-friendly" | KEEP (S) | |
| M5 | Decode table: H.264 4K60 0.6 W, H.265 8K60 0.8 W, AV1 8K120 1.0 W, AV2 8K120 1.2 W, VP9 4K60 0.7 W | KEEP (S) | Power numbers per codec: S until measured |
| M6 | "AV2 decode 8K120 ... Future codec" | KEEP | Note the BionzXR page calls AV2 "World-First" hardware. Both cannot be first. Pick one owner (MFX decode) |
| M7 | "Integration: Lunar Lake, Panther Lake" | KEEP | Real products, but the link is historical. Use V2 tile name only |
| M8 | "Efficiency parity with BionzXR decode" | KEEP | 1.2 vs 1.15 W |

## Kept decisions
- MFX stays on 14A-E and decode-first. The coordinator rule "BionzXR never smaller than MFX" sets a floor on BionzXR's area (35 mm2), not a size for MFX.

## Surpass list
1. AV2 decode at 8K120 in 1.2 W (S). Precedent: AV1 hardware decode on shipping chips is G at 8K, AV2 is not yet G in silicon.
2. Decode bandwidth from ZAM over the photonic link lowers memory energy per frame (S). Use ZAM's 1.2 pJ/bit figure from the kept ZAM decision as the basis, and show the calculation.
3. Lineage: Intel QuickSync (G, fixed-function decode since Sandy Bridge, per V1).

## Open items
- M3 and M6 need the coordinator to pick the owner of AV2.
