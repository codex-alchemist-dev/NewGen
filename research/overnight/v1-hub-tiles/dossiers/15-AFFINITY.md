# Dossier 15 — AFFINITY™ System (power identities) + the Dock

Source: `main` @ e240fba. Hub "Intelligent Power Management · The AFFINITY™ System" (`HUB.txt:1518-1626`), TD page AFFINITY chapters (`Technology_ThreadDirector.txt:268-380`), catalog glossary `AFFINITY`/`HyperBOOST`, `HUB.txt:513-518`, Core Xeon family page.

## 1. What it is
Eventide's platform-wide power-profile system. Five (hub) or six (TD page) profiles across three power contexts (battery / adapter / dock), generated live by the Thread Director + LPNPU, user-pinnable on NewGen's OS, enforced in silicon (wake vetoes, envelope caps, sub-ms transitions). Smoothness-first, "not a TDP throttle". Spans 0.5 W → 2,000 W on the same chip; the top end needs a cooling + power-delivery dock.

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Hub eyebrow/title | "Intelligent Power Management" / "The AFFINITY™ System" |
| Hub lede | "Eventide's AFFINITY™ System is dynamic and user-choosable at the same time — the AI and the human share the wheel. Profiles are generated in real-time by the Hardware Thread Director working in tandem with the system AI (LPNPU co-pilot model); on NewGen's custom OS, users can pin, tailor, or hand-tune any profile and the HW-TD + LPNPU keep refining it at runtime. Enforcement happens in silicon — sub-millisecond transitions, wake vetoes, envelope caps." |
| Hub para 2 | "AFFINITY is also context-aware… And it is not a TDP throttle — profiles optimize for smoothness first… 2D Kanvas keeps scrolling silky while GPUs sleep, FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing), the display drops below the industry 1Hz floor to true refresh-on-demand, and the OS itself stops ticking until the next event. Even the monstrous Core™ Xeon® 9 can AFFINITY down to 0.5–5W — then wake up in its dock as a 2,000W machine." |
| Hub TD section | "System AFFINITY™ — Eventide's hardware power identities. The same physical chip glides at 0.5W on battery and, on high-end SKUs, scales to a 2,000W monster in its dock, with the Thread Director holding smoothness constant across the entire range." |
| TD page headlines | "One Chip. Every Identity." · "Three Power Contexts. Three Profile Sets." · "The 4,000× Envelope — Same Physical Silicon" · "Not A Throttle. A Philosophy." · "A Day In The Life · Core™ Xeon® 9 599HKX" |
| TD key lines | "what kind of machine are we right now?" · "The AI proposes, observes, and adapts; the human overrides, pins, and tailors. Both hands on the wheel." · "Unplug, and the ceiling drops silently. Dock, and an entirely new tier of the chip unlocks." · "it optimizes for how the machine feels, not just what it draws" · "input latency is a budget line the Thread Director refuses to cut — at 0.5W or 2,000W." |
| Pillars | "🔌 True Tile Power-Cut" ("Off means off.") · "🖥️ Refresh On Demand" · "⏸️ The OS Stops Ticking" · "🎨 Smoothness-First Arbitration" |
| Banners | Hub: "⚡ COOLING + POWER-DELIVERY DOCK REQUIRED · TOP CORE™ XEON® 9 REACHES FULL 2,000W"; TD: "⚡ HIGH-END SKUs · DOCK PROVIDES POWER + LIQUID-ASSISTED COOLING · X9-599HKX REACHES FULL 2,000W" |

## 3. Contexts and profiles — side by side
| Context | Hub | TD page |
|---|---|---|
| 🔋 Battery | 0.5–45 W: "Supersaver + Efficiency first; Balanced capped. LP Island leads, compute and GPU tiles power-cut." | ON BATTERY 0.5–45 W: SUPERSAVER 0.5–5 W · **CASUAL** 1–12 W · BALANCED (capped) 15–45 W |
| 🔌 Adapter | 15–175 W: "Balanced and Performance unlock full turbo residency and sustained all-core work." | ON ADAPTER 15–175 W: BALANCED 15–45 · PERFORMANCE **55–175** · Efficiency set "Still available" |
| 🧊 Dock | "Up to 2,000W… V8 HyperBOOST, all 4× E1080 tiles, All-Cores Unleashed" | IN THE DOCK: **PERFORMANCE+ 175–300 W** · UNLEASHED up to 2,000 W · V8 HyperBOOST Enabled |

Hub profile cards (verbatim values):
- **SUPERSAVER** "Battery · maximum quiescence" — LPNPU + GNA managed; Active silicon "LPE cores only"; All other tiles "Full power-cut"; Display "0Hz refresh-on-demand"; OS kernel "Fully tickless (event-driven)"; 2DKR "Sole display renderer"; Typical 0.5–5 W.
- **EFFICIENCY** "Battery · casual daily use" — LPNPU solo managed; Compute Tile "Full shutdown"; UHE + LPE "Primary; background tasks"; Arc E1080 "Full shutdown"; Arc Druid "Ultra-low standby"; 2DKR "Primary display renderer"; 1–12 W.
- **BALANCED** "Intelligent AI-driven arbitration" — HW-TD + LPNPU; UHP "Boost on-demand only"; V8 "Disabled"; LP Island "UHE primary; LPE overflow"; E1080 "1 tile; others sleep"; HNPU "Shared HNPU + LPNPU"; 15–45 W.
- **PERFORMANCE** "Max throughput · plugged in" — UHP "All active; max turbo"; V8 "Off on battery; dock unlocks"; DP + SPE "All active; full SMT"; E1080 "1–2 tiles; scalable"; HNPU "Full 256 TOPS"; **55–95 W**.
- **UNLEASHED** "Docked · all cores · all GPUs" — "HW-TD + System AI profile"; UHP "All active; V8 HyperBOOST"; DP + SPE "All active; full SMT"; E1080 "All 4 tiles; 20× RTX 5090"; LP Island "Active (assist)"; HNPU + LPNPU "Full 344 TOPS"; Envelope "Up to 2,000W (X9 · dock)".

Day in the life (TD, X9-599HKX): Supersaver **0.8 W** "Reading on the train" → Casual **6 W** "Video call + notes" (UHE, MFX, IPU, Klangkerne) → Performance **120 W** "Full workstation build" → Unleashed **1,850 W** "Overnight path-traced render — All 372 cores. All four E1080 tiles. V8 HyperBOOST sequencing at 10 GHz."

V8 HyperBOOST gating (catalog glossary): "UHP-exclusive, Unleashed AFFINITY™ only, requires external PSU + cooler, auto-disabled on battery."

## 4. Connections
Thread Director (generator + enforcer), LPNPU (co-pilot), GNA (Supersaver watch), PSM (catalog: "Owns platform-wide power sequencing for AFFINITY™ profile transitions"; hub PSM "Platform PUNIT"), 2DKR (display path), Display (0 Hz), FOveros 2.0 (tile power-cut), NewGen OS (tickless), every tile.

## 5. Lineage
Intel's real power plans / DTT / Intel APO; Lunar Lake "LP island first" philosophy.

## 6. Inconsistencies
1. **Profile names**: "EFFICIENCY" (hub) vs "CASUAL" (TD). "PERFORMANCE+" exists only on the TD page (Francis has kept V1's Performance+ — memory note #9).
2. **Performance range**: hub 55–95 W typical vs TD 55–175 W.
3. **Who owns power sequencing**: TD (hub + TD page) vs PSM (catalog) vs PSM PUNIT (hub PSM card).
4. **Day-in-the-life "All 372 cores"** vs X9 data 376.
5. **Supersaver "LPE cores only"** but the TD is ~2–3 W typical (see TD dossier), and Klangkerne/GNA/LPNPU must stay up; 0.8 W reading-on-the-train leaves ~no budget for the display, ZAM refresh, Wi-Fi.
6. **Battery ceiling 45 W** for a chip with 4 E1080s: fine (they're dark), but Balanced "1 tile; others sleep" on battery up to 45 W puts a 220-Xe5-core tile under ~25 W.
7. Hub says V8 "Off on battery; dock unlocks" under Performance (adapter profile) — i.e. V8 is also off on adapter; the TD page only enables it in the dock. Consistent, but wording implies adapter might allow it.

## 7. Derived
- 4,000× envelope; 2,000 W / 376 cores ≈ 5.3 W/core average if all CPU; with 4 E1080 at (V2 Francis) 275 W each = 1,100 W GPU, CPU ~476 W.
- Dock power: 2,000 W at 12 V = 167 A; at 48 V = 42 A. A dock connector carrying 2 kW is in the class of server PSUs / USB-PD EPR (240 W max) ×8. V1 never names the dock connector.
- Heat flux: 2,000 W over a ~4,000 mm² package (V2 B3 ≈ 4,179 mm²) ≈ 48 W/cm² average.

## 8. Open questions
1. Five or six profiles (keep Performance+)? EFFICIENCY or CASUAL?
2. Performance ceiling 95 W or 175 W?
3. Dock: connector, voltage, cooling type (TD says "liquid-assisted").
4. Which SKUs can use the dock and up to what wattage (only X9 reaches 2,000 W)?
5. HWTD always-on slice power budget so Supersaver closes.
