# Atom Ultra 500: V1 family fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Family/AtomUltra500/`, the hub family card, `Intel/Eventide/SKU/skus.json`.

## Family page (verbatim, in page order)

> Product Family · Phone · Flagship
> Two radios.
> One phone.
> Atom's flagship tier adds a bigger Arc Druid class, UHE clocks up to 5.0GHz, and the signature DX suffix: dual Killer S1 controllers running independent quad-band WiFi 7 MLO stacks — 8 bands total.
> 5.0
> GHz peak (P9 flagship)
> 7
> cores on P7 (foldable)
> 8
> WiFi 7 bands, DX suffix
> Tile Composition
> No Compute Tile, no Elementalist GPU, no Kache Kore
> 2× Lunar Eclipse (UHE, 4.3-5.0GHz) + 5-8× Darkmont (LPE)
> P7 is a dedicated 7-core config (2 UHE + 5 LPE) tuned for foldables
> Bigger Arc® Druid class than Atom 500 + 2DKanvas
> LPNPU AI, 88 TOPS always-on
> No HNPU on this line
> LPDDR6X primary memory, higher capacity than Atom 500
> BionzXR + QuickSync ISP camera pipeline
> DX suffix: 2× Killer S1 controllers, independent quad-band MLO — 8 bands total, phone appears as two devices
> Built From
> Killer S1
> Arc Druid
> 2DKanvas
> Thread Director
> Darkmont (LPE)
> The top phone tier — dual-ISP WiFi bonding is the signature, headline feature.

## Hub family card (verbatim)

> Atom Ultra 500
> Flagship Phone
> No Compute Tile, no Elementalist GPU
> 2× Lunar Eclipse (UHE, 4.3-5.0 GHz) + 5-8× Darkmont (LPE)
> P7: 7-core foldable config (2 UHE + 5 LPE)
> Bigger LPiGPU (Arc Druid) class + 2DKR
> LPNPU AI (88 TOPS, always-on)
> No HNPU, no Kache Kore
> LPDDR6X primary memory (12-28 GB)
> Single BionzXR core (tiny) + QuickSync MFX
> DX suffix: full-size dual Killer S1 (8 bands)
> Signature dual-ISP WiFi bonding; the top phone tier.

## What `skus.json` carries for this family (computed from the data)

| Field | Value |
|---|---|
| SKUs | 25 |
| Series | 3, 5, 7, 9 |
| Suffixes (count) | DX (4), DXL (4), DXXL (4), H (4), HF (1), HL (4), HXL (4) |
| MSRP (USD) | $543–$994 |
| UHE (Lunar Eclipse) cores | 2–4 (on 25 of 25 SKUs) |
| LPE (Darkmont) cores | 5–8 (on 25 of 25 SKUs) |
| Total CPU cores | 7–10 |
| `cache.l3MB` values | 8 |
| `cache.bllcGB` values | 0 |
| Kache Kore present | 0 of 25 |
| ZAM in `ram` text | 0 of 25 |
| V8 HyperBOOST | 0 of 25 |
| GPU strings (count) | Intel® Arc® Druid D390 (13)<br>Intel® Arc® Druid D330 (6)<br>Intel® Arc® Druid D360 (6) |
| Memory strings (count) | Up to 20 GB on-package LPDDR6X (no ZAM, no DDR6) (4)<br>Up to 24 GB on-package LPDDR6X (no ZAM, no DDR6) (4)<br>Up to 32 GB on-package LPDDR6X (no ZAM, no DDR6) (4)<br>Up to 28 GB on-package LPDDR6X (no ZAM, no DDR6) (3)<br>Up to 12 GB on-package LPDDR6X (no ZAM, no DDR6) (2)<br>Up to 16 GB on-package LPDDR6X (no ZAM, no DDR6) (2)<br>Up to 40 GB on-package LPDDR6X (no ZAM, no DDR6) (2)<br>Up to 44 GB on-package LPDDR6X (no ZAM, no DDR6) (2) … |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"Atom memory"**.
- NUMBERS-TABLE row **"Wi-Fi"**.
- sibling H5 (P7 foldable 7-core vs data), M6, M7
