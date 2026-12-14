# Elementalist V2: clocks (Dec 15)

V1 gap: the Elementalist page sets no clock target. The Eventide lineup lists sustained boost 2.5 GHz (E1080, 220 cores/tile) up to 3.3 GHz (E770). Process: Intel 04A (+38% max clock headroom vs 14A per V1).

## Kept (Francis, Dec 15)
- **Clock targets = V1 sustained + burst.** Lineup's 2.5-3.3 GHz stays as sustained boost; HyperBOOST burst and front-end clock targets are added on top. Sustained clocks on a 220-core tile are power-bound.
- **V8 HyperBOOST for Xe5 cores.** In low-occupancy phases (frame tail, barriers, small dispatches) the active cores burst to ~2x boost (E1080 ~5 GHz) in V8 firing order, with Thread Director/LPNPU pre-scheduled burst windows, at the same tile power. Physics: P ~ f*V^2, so ~2x clock costs ~3x per-core power; it fits the budget when about a third or fewer of the cores are busy (CPU-turbo logic). Speculative: Xe pipelines must be deepened to close timing at 5+ GHz.
- **Front-end clock domain.** Command processor, geometry front end and raster setup run in their own ~5-6 GHz domain on 04A (CPU-class), since they are small, serial and gate every core. Research (AMD already decouples front-end clocks).
- **Unleashed clocks are HW Thread Director-governed (Francis, Dec 15; replaces the fixed "+15% per SKU" rule).** No fixed tile count or fixed uplift. The V1 Thread Director tile already does thermal budget allocation and GPU escalation in hardware (<100 ns); V2 applies it to Elementalist clocks the way V1 does for the CPU:
  - Guaranteed floor: all four E1080 tiles at 2.5 GHz in Unleashed (efficiency route, see whole-chip.md).
  - GPU Turbo Boost: HWTD hands each tile, and each Xe5 core slice, its own clock from the live 2,000 W budget. A light CPU (~100 W) leaves ~1.6 kW for the GPU, so four tiles reach ~2.6-2.75 GHz; one or two busy tiles reach ~2.9 GHz+ (small SKUs ~+25%).
  - GPU Thermal Velocity Boost: +1-2 extra bins on any tile or slice running below its temperature threshold.
  - Turbo Boost Max-style favoured cores: the best-binned Xe5 cores on each tile get the top clocks for the heaviest waves.
  - GPU V8 HyperBOOST bursts (~5 GHz on low-occupancy phases) stay on top, pre-scheduled by HWTD like the CPU's V8 octets.
  - Tags: mechanism grounded (Turbo Boost, TVB, Turbo Boost Max, V1 HWTD); per-slice clock islands on a GPU are research; the clock figures are speculative (depend on the efficiency route).
