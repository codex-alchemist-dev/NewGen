# Family audit of the rejected pitches (Dec 18 2026)

> **ALL PROPOSALS REJECTED (Francis, Dec 18 2026, second ruling).** Every unapproved proposal in this folder is REJECTED. Decisions Francis picked himself (marked KEPT or DECIDED) still stand. No new rounds. The verbatim V1 audit is in [V1-AUDIT.md](V1-AUDIT.md).

Status: **REJECTED pitches, under audit.** Francis rejected all current V2 pitches because many figures assumed Atom SKUs use ZAM. This file checks every family assumption in PITCHES.md and HEADLINES.md against the V1 family and SKU pages (`Intel/Eventide/Family/*` and `Intel/Eventide/SKU/*` on main). The pitches will be rebuilt after the tile threads send corrected figures.

## 1. What each family has (V1)

Quotes come from the V1 family pages. Capacities and Kache sizes come from the V1 SKU pages (all 107 were read).

| Family | Memory | Kache Kore | NPU | GPU | LP Island |
|---|---|---|---|---|---|
| Atom 500 (A3–A9) | "LPDDR6X primary memory — no ZAM, no DDR6"; 8–48 GB | "no Kache Kore" (SKU pages: "no L4 bLLC on this line") | "LPNPU AI, 88 TOPS always-on — the phone tier's sole NPU"; "No HNPU" | Arc Druid + 2DKanvas; "no Elementalist" | Yes ("LP Island, Arc Druid, 2DKanvas, Thread Director") |
| Atom Ultra 500 (P3–P9) | "LPDDR6X primary memory, higher capacity than Atom 500"; 12–56 GB | "no Kache Kore" | "LPNPU AI, 88 TOPS always-on"; "No HNPU on this line" | Bigger Arc Druid class; "no Elementalist GPU" | Yes |
| Core 500 (C3–C9) | "Z-Angle Memory (ZAM), on-package, fanless"; 32–72 GB | 0.5–3 GB (SKU pages) | "LPNPU AI, 88 TOPS always-on"; "HNPU present in a low-power configuration" | Arc Druid; "no Elementalist" | "LP Island only", no Compute Tile |
| Core i500 (I3–I9) | "Conventional DDR6 — no Z-Angle Memory"; up to 256 GB DDR6 | 1–4 GB "shared LLC in front of DDR6" (SKU pages only; the family page does not mention it) | "No NPU — HNPU and LPNPU both disabled" | "Arc Druid iGPU only — no Elementalist" | "No Low Power Island — classic always-on design" |
| Core Ultra 500 (U3–U9) | "Z-Angle Memory + optional DDR6 expansion"; 64–512 GB | 2–4 GB | "HNPU up to 256 TOPS + LPNPU always-on" | Elementalist (V2: on every Core Ultra SKU) + Druid | "Full Low Power Island" |
| Core Xeon 500 (X7, X9) | ZAM, 1–2 TB | 3–4 GB | "HNPU 256 TOPS + LPNPU 88 TOPS" | "Up to 4× Arc® Elementalist E1080" + Druid | "Full Low Power Island" |

**V1 conflicts inside the V1 pages (flagged for Francis, not fixed here):**
- The Core i500 SKU pages give "5 TOPS AI (NPU)" (4–5 TOPS) and "Wake on Voice Yes (LPNPU-powered; always-on)". The family page says "No NPU — HNPU and LPNPU both disabled".
- The Core i500 SKU pages give Kache Kore at 1–4 GB. The family page lists no Kache Kore, and does not say it is absent.
- Every SKU page's memory tooltip reads "Z-Angle Memory — Intel's on-package…", including the Atom and i500 pages. The value next to it is correct ("no ZAM on this line"). A scraper that reads only the tooltip will get ZAM wrong.

The families thread already has these right: `families/DEFAULTS.md` row 1 says Atom has no ZAM, and `IDLE-LEDGER.md` books i500 DDR6 and Atom LPDDR6X self-refresh on the board side.

## 2. Findings per pitch

| # | Pitch | Family assumption found | Finding | Waits on |
|---|---|---|---|---|
| 1 | Xe-sync | None. These are display and link figures. | No family error found. | Nothing |
| 2 | Refresh on Demand | The keypress path X3b sends key events "to an LPE core". | Core i500 has no LP Island, so it has no LPE cores. The i500 keypress figure needs its own path through the Compute Tile. | I/O tile |
| 3 | Gaming | The low end (Druid round 13) says "the smallest Atom (A3, 3 W SoC base) runs real AAA games". Druid round 16 says "On Atom there is no Kache, so the refill comes from ZAM at 400 GB/s". | **Wrong for Atom:** Atom refills from LPDDR6X, not ZAM. The Druid round 3 memory energy (~2.1 W at 222 GB/s on ZAM at ~1.2 pJ/bit, against ~8 W on LPDDR-class memory) means the Atom watts and fps need re-running on LPDDR6X. The 512 MB L3 and the shading cache apply to Elementalist only (Core Ultra, Xeon). | Druid |
| 4 | Efficiency | The runtimes use a U7 (ZAM and Kache, correct). E2 says memory is the lever "on every SKU", and the floor "sets the idle total on every family". The deep-idle range starts at "4.6 mW (Atom 500, Core i500)". | **Wrong for Atom and i500:** they have no ZAM, so the ZAM floor sets nothing there. Their 4.6 mW leaves out LPDDR6X or DDR6 self-refresh, which the ledger books on the board. The range is therefore not like for like across families, so it must be split or must carry the board DRAM line. | Families, ZAM |
| 5 | Accelerator tile | DSA on every SKU (Francis, PR 396). | Fine. QAT and IAA on client SKUs remain a separate call. | Nothing |
| 6 | Sensor hub | The hub sits "in the LP Island". | Core i500 has no LP Island. The pitch must either name an i500 home or leave i500 out. The split with the LPNPU and GNA does not apply on i500, which has no NPU. | Hub, NPU per-tile reports |
| 7 | Memory tagging (parked) | Covers "all five core classes on every SKU". | No memory-type assumption. It stays parked. | Francis |
| 8 | LLM context engine | It is a peripheral on Kache Kore with HNPU decode, and the headline says "a laptop runs an 8B model… on the NPU alone". | **There is no HNPU on Atom, Atom Ultra or i500, and no Kache on Atom or Atom Ultra.** The claim holds only on Core Ultra and Xeon, and on Core 500 if its "low-power configuration" HNPU is sized. The LPNPU assistant does not exist on i500. The NPU figures also wait on the new per-tile NPU reports. | NPU per-tile reports, Kache |
| 9 | Vision/XR tile | Placed "next to the IPU and LPNPU". | Core i500 has no LPNPU. | Nothing yet |
| 10 | PQC engine | On the PSM. | No family error found. | Francis (cost item) |

## 3. Rebuild order

1. Druid: re-run the Atom low end on LPDDR6X, and fix round 16's Atom refill line, which reads ZAM.
2. Families and ZAM: report deep idle per family with the DRAM line stated on both sides (ZAM on chip, or LPDDR6X/DDR6 on the board).
3. NPU per-tile reports: give LLM and assistant figures per family, with none on Atom, Atom Ultra and i500, and with Core 500's low-power HNPU sized.
4. I/O tile: an i500 keypress path without LPE cores.
5. Hub: a sensor-hub home on i500, or an explicit exclusion.

The pitches will be rebuilt from these answers. Until then, every figure in PITCHES.md and HEADLINES.md is history.
