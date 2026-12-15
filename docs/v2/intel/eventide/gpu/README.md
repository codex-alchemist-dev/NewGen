# Eventide GPU V2: Druid, 2D Kanvas, XeSS, Arc 1000 (working notes)

Working notes from the "Design Druid, 2D Kanvas and XeSS V2" thread (Dec 15 2026).
Branch `claude/project-thread-kpy79g`, backed up by PR into `v2-docs`. Internal only:
page copy carries one TRL note at the bottom, never per-spec labels.

Labels used in these files:
- **G**: grounded in shipping precedent, or pure arithmetic on V1 numbers.
- **S**: speculative. Needs a mechanism and a physics check.
- **P**: proposal from this thread, waiting for the coordinator.

## Sources read (in depth)
- V1 pages on main: `Intel/Eventide/GPU/Druid/index.html`, `Intel/Eventide/GPU/2DKanvas/index.html`, and from `Intel/Eventide/index.html` the XeSS 5.0 section, the Arc 1000 tier section and the GPU lineup (E-series and D-series).
- V2 notes already on `v2-docs`: Elementalist (README, headlines, clocks, xmx5, xve, shader-compile, api-feature-audit, multi-tile, ai-pf-target), `packaging/floorplan-x9.md`, `intel/nodes/14A-E/README.md`, `FUTURE-V2-PAGES.md`.

## Decisions honoured (kept by the coordinator or Francis)
- One ISA for Druid and Elementalist, with ISA-keyed caches.
- Neither GPU has a display engine. Display is its own tile, shared by Elementalist, Druid and 2DKR.
- Frame generation offers extrapolation and interpolation, selectable. The model work belongs to XeSS.
- 2DKR no scan-out (kept). Area 9.6 mm² vs V1 "~4 mm²" is a proposal awaiting Francis (see OPEN-QUESTIONS).
- Eventide uses the NewGen driver. Driver ideas go to the coordinator.

## Files
| File | What it holds |
|---|---|
| [druid/v1-framing.md](druid/v1-framing.md) | Verbatim V1 framing for Druid (Xe4E, 06E) |
| [druid/claims-ledger.md](druid/claims-ledger.md) | Druid V1 claims: mechanism, precedent, gap, label |
| [druid/surpass-list.md](druid/surpass-list.md) | Druid V2 tech: precedent, numbers it buys, label |
| [2d-kanvas/v1-framing.md](2d-kanvas/v1-framing.md) | Verbatim V1 framing for 2DKR (14A-E) |
| [2d-kanvas/claims-ledger.md](2d-kanvas/claims-ledger.md) | 2DKR V1 claims, including the 8K power arithmetic |
| [2d-kanvas/surpass-list.md](2d-kanvas/surpass-list.md) | 2DKR V2 tech |
| [xess.md](xess.md) | XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+: framing, ledger, surpass list |
| [arc-1000-lineup.md](arc-1000-lineup.md) | Arc 1000 tiers, E-series and D-series arithmetic and ledger |
| [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) | Questions for the coordinator, each with options and a pick |

## Headline findings (short)
1. The 2DKR "under a watt at 8K60, 16 layers, HDR" claim does not close on arithmetic unless composition is damage-limited and compressed. See 2d-kanvas/claims-ledger.md, rows K2 and K3.
2. V1 has the XeSS engine in two places (HNPU on the Eventide index, XMX4E on the Druid page). Druid-only systems need a clear answer. See xess.md.
3. Frame-gen multipliers are defined three different ways on the XeSS page. Pick one definition before the page is written.
4. Interpolation cannot meet "latency ≤ native". Extrapolation can. Coordinator physics check needed.
5. Druid's "3 W active floor" is used for a single EU, for whole-GPU light 3D, and for desktop UI compositing. Desktop UI belongs to 2DKR, so the floor should be redefined.
6. Several V1 numbers are internally consistent, and the E-series arithmetic checks out (see arc-1000-lineup.md).
