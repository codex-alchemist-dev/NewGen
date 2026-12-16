# TOP-10 #2 · What does each SKU deliver undocked vs docked? Evidence brief

Research only (V1 analysis, not V2). No ruling: this lays out what V1 says so Francis can decide quickly. Sources: overview `Intel/Eventide/index.html` (AFFINITY™ System block, ~L4200–4300), the SKU model (`scripts/eventide-sku-model.js`, `tdp{}` fields), SKU pages (power rows), `GPU/Elementalist/`, `CPU/SolarEclipse/`. Related: Q55, Q56, GX-2, SM-2 (gpu/14, cpu/12).

## 1. The short version

V1 **already defines three power contexts** and says which silicon runs in each. The headline numbers (x4 E1080 "~20× RTX 5090", ~67,830 TOPS, V8 HyperBOOST) are stated by V1 itself as **docked-only**. What V1 does not do is put per-context numbers on the SKU spec sheets: the SKU pages list full totals (e.g. 880 Xe5 cores, 67,584 TOPS) without saying they need the dock.

## 2. What V1 says, verbatim

**Contexts (overview, AFFINITY block):**
- "🔋 On Battery · 0.5W – 45W envelope · Supersaver + Efficiency first; Balanced capped. LP Island leads, compute and GPU tiles power-cut."
- "🔌 On Adapter · 15W – 175W envelope · Balanced and Performance unlock full turbo residency and sustained all-core work."
- "🧊 Docked · Up to 2,000W envelope · Specialized cooling + power-delivery dock: V8 HyperBOOST, all 4× E1080 tiles, All-Cores Unleashed — up to 2,000W on the top Core™ Xeon® 9."
- "Even the monstrous Core™ Xeon® 9 can AFFINITY down to 0.5–5W — then wake up in its dock as a 2,000W machine."

**Profiles (same block), with the GPU tile count V1 gives each:**

| Profile | Context | Arc E1080 | CPU | Typical TDP |
|---|---|---|---|---|
| Supersaver | Battery | power-cut | LPE only | 0.5–5 W |
| Efficiency | Battery | "Full shutdown" | UHE + LPE, Compute Tile off | 1–12 W |
| Balanced | AI-arbitrated | "1 tile; others sleep" | UHP boost on demand, V8 disabled | 15–45 W |
| Performance | Plugged in | "1–2 tiles; scalable" | all UHP/DP/SPE, max turbo; V8 "Off on battery; dock unlocks" | 55–95 W |
| Unleashed | Docked | "All 4 tiles; 20× RTX 5090" | all cores, V8 HyperBOOST | up to 2,000 W (X9 · dock) |

Footer: "⚡ COOLING + POWER-DELIVERY DOCK REQUIRED · TOP CORE™ XEON® 9 REACHES FULL 2,000W".

**SKU page (X9-599HKX) power table:** Balanced 55 W "Adapter · Sustained cTDP with Compute Tiles and iGPU active"; Performance 176 W "Adapter · Sustained Max Turbo across all active … Active laptop cooling, fans audible"; Unleashed 2000 W "Docked · Dock-fed ceiling with liquid-assisted cooling … requires a compatible power-delivery dock".

**V8 (Solar Eclipse page and SKU rows):** "V8 HyperBOOST is a Unleashed-profile feature only"; "requires external PSU + cooler, auto-disabled the instant the system goes on battery".

**Elementalist page:** "from one tile in a thin-and-light to four E1080 tiles in a 2,000 W workstation".

## 3. What the SKU model adds

Only **12 of 107 SKUs** have an Unleashed (dock) figure at all:

| Dock watts | SKUs (E1080 tiles) |
|---|---|
| 2,000 W | X9-599HKX (4) |
| 1,300 W | X9-598HK (2) |
| 1,100 W | X7-579HKX (2) |
| 750 W | X7-578HK (1) |
| 300 W | I3/I5/I7/I9-x5HK and U3/U5/U7/U9-x6HK (all 0 tiles) |

The other 95 SKUs are defined by their adapter Performance figure (Max Turbo Power) as their ceiling.

## 4. Readings V1 supports

1. **The product is three-context by design** (Backed). V1 names the contexts, gives each an envelope and a tile count, and ties the headline GPU/V8 claims to the dock. Per-SKU numbers per context would make the spec sheets match what the overview already says.
2. **The laptop headline is the Performance profile** (Backed with a reading). "Plugged in, 1–2 E1080 tiles, 55–95 W typical, 175–176 W ceiling" is what the laptop does on its own cooling. The coordinator's GX-2 numbers (X9 ~90–100 TFLOPS undocked) fit this row.
3. **The flagship headline is the Unleashed profile** (Backed). "20× RTX 5090", all 4 tiles and V8 are dock claims in V1's own words. The ~2.2 PFLOPS and ~28k CB24-class figures (GX-2, SM-2) belong here.

## 5. Points that need a call

- **Is the SKU spec sheet "full silicon" or "per context"?** Today the SKU pages list 880 Xe5 cores and 67,584 TOPS for X9-599HKX with no context, while the overview says only Unleashed reaches all 4 tiles.
- **Four-tile parts without a dock mode.** X9-597HX ships 4 E1080 tiles but has no Unleashed figure (Max Turbo 146 W). By V1's profile table (Performance = 1–2 tiles), it never lights all 4 tiles. Same question at smaller scale for X7-577HX (2 tiles, no Unleashed, 95 W). Options: give them a dock figure, cut their tile count, or say "all 4 tiles at reduced clocks on adapter".
- **Typical vs ceiling on adapter.** The overview says Performance is 55–95 W typical in a 15–175 W adapter envelope; the X9 SKU page says Performance is 176 W sustained. Both can stand (typical vs ceiling), but 175 vs 176 W should be one number.
- **Dock watts by SKU.** 300 W docks on GPU-less HK parts (I and U) vs 750–2,000 W on X. Is the dock one product with one rating, or does each SKU's dock rating differ? (Pairs with TOP-10 #5.)
- **"Workstation" vs "laptop in a dock".** The Elementalist page says "2,000 W workstation"; the overview, SKU pages and the locked V2 cooling canon say a laptop in a dock. One phrase should win.

## 6. Ways to settle it (options, not a ruling)

| Option | What it means |
|---|---|
| **A. Per-context spec sheets** | Every SKU lists Battery / Adapter / Docked numbers (tiles, clocks, TFLOPS, CB-class MT). Headlines quote the context they belong to. Matches V1's AFFINITY structure most closely. |
| **B. Docked-peak product** | Headlines and spec totals stay as full silicon; one line on every page says peak figures need the dock. Closest to today's SKU pages. |
| **C. Undocked-sustained product** | Spec totals become adapter numbers; the dock is sold as an upgrade with its own figures. Most conservative; shrinks the headline. |

## 7. Related

- gpu/14-sku-gpu-vs-rtx50-laptop.md (GX-2 per-mode table), cpu/12-st-mt-vs-real.md (SM-2 condition), power/tdp-vs-chassis.md (TS-1..4), efficiency/backing-routes.md §2.
- TOP-10 #5 (Unleashed + GPU), #8 (V8 scope).
