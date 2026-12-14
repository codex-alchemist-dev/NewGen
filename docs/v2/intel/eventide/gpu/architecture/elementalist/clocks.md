# Elementalist V2: clocks (Dec 15)

V1 gap: the Elementalist page sets no clock target. The Eventide lineup lists sustained boost 2.5 GHz (E1080, 220 cores/tile) up to 3.3 GHz (E770). Process: Intel 04A (+38% max clock headroom vs 14A per V1).

## Kept (Francis, Dec 15)
- **Clock targets = V1 sustained + burst.** Lineup's 2.5-3.3 GHz stays as sustained boost; HyperBOOST burst and front-end clock targets are added on top. Sustained clocks on a 220-core tile are power-bound.
- **V8 HyperBOOST for Xe5 cores.** In low-occupancy phases (frame tail, barriers, small dispatches) the active cores burst to ~2x boost (E1080 ~5 GHz) in V8 firing order, with Thread Director/LPNPU pre-scheduled burst windows, at the same tile power. Physics: P ~ f*V^2, so ~2x clock costs ~3x per-core power; it fits the budget when about a third or fewer of the cores are busy (CPU-turbo logic). Speculative: Xe pipelines must be deepened to close timing at 5+ GHz.
- **Front-end clock domain.** Command processor, geometry front end and raster setup run in their own ~5-6 GHz domain on 04A (CPU-class), since they are small, serial and gate every core. Research (AMD already decouples front-end clocks).
- **Unleashed sustained tier, per SKU (Kept Dec 15).** Unleashed raises sustained boost: ~+15% on the power-bound E1080 (2.5 to ~2.9 GHz), up to ~+25% on small SKUs with power headroom, capped by 04A timing. Power ~ f^3, so +20% clock ~ 1.7x power. Bursts stack on top.
