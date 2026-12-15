# AcoustX (open acoustic ray-tracing spec, v1.2): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "The open, royalty-free API for hardware acoustic ray tracing. AcoustX defines what acoustic propagation hardware must do — not how any vendor builds it."
- "The layering you already trust: DirectX Raytracing defines the contract, RTX implements it."
- "Recompile first. Believe later."
- "Zero watts, from the API's side of the fence."
- "Read the second row twice: the shim isn't a degraded mode, it's the same output for a twentieth of the power."
- Badges: "Open Industry Specification · v1.2", "acx.dll / libacx.so", "Royalty-free", "acoustx/listener.h", "acoustx/compat.h"

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| X1 | "Recompile first. Believe later." | KEEP | |
| X2 | compat shim "identical audible output at 94% lower power" | KEEP (S) | 118 / 1,840 = 6.4%, so −94% is right. Same number as Sonoral |
| X3 | "+9% power over compat" for native | KEEP (S) | |
| X4 | "a twentieth of the power" | FLAG | 118 / 1,840 = 6.4%, about 1/16 not 1/20. Say "about a sixteenth" |
| X5 | headRadiusM = 0.0875 | KEEP | Use this number to fix the Klangkerne ITD readout (A6) |
| X6 | "+ DirectX Raytracing / RTX" analogy | KEEP | Analogy only; do not imply a licence |
| X7 | "Steam-Audio-era title" compat | PROPOSED (awaiting Francis) | Naming a real product (Steam Audio, Valve). Keep only if compatibility is real. Check the licence before publishing |
| X8 | "Traversal semantics, resolver behavior, IR delivery" | KEEP | |
| X9 | Feature matrix: listener.h native, compat.h source-out | KEEP | Table is internally consistent |

## Surpass list
1. Royalty-free open spec for hardware acoustic ray tracing (S). Precedent: DirectX Raytracing is the contract model (G).
2. Two headers for two integration paths: migration with no audio-engine rewrite (S).
3. Power as the selling point: "absence of a caller is the power switch" (S, same as Sonoral's 0-mW gate).

## Open items
- X4 wording (fixed to a sixteenth in the page copy) and X7 licence check.

## V1 verbatim additions (audit item 4)
- "Material coefficient fetch .ablx 48-preset library"
- "Competitive titles that want the 2.9 ms raw path simply don't make the call."
