# Round 187: PW1 second pass (dual-EPR input aggregation)

> **Update (round 239):** Third pass: still no laptop bonds two inputs (Engadget, Aug 2026). ASUS ROG Flux dock (Aug 2026) runs a 260 W shared budget with a 140 W Priority Mode, which gives ROG lineage for the dock-side rule. Complies with the Dec 16 reliability rule. No re-rank. See round239/267-PW1-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 38, value 1.00, conf 0.8 (cut from 0.9 in r126 because no shipping laptop aggregates two USB-C inputs).

## V1 re-check
- Grepped Intel/Eventide/** (style and script stripped) for USB-PD, Power Delivery, EPR, 240 W and dual input. 19 hits. All are on-die "PowerVia backside power delivery" (node tables) or the SKU "power-delivery dock" lines ("Dock power delivery only", "Liquid-assisted power-delivery dock required").
- **No USB PD / EPR input standard is named.** r126 stands. G.

## New evidence
- **Notebookcheck, "USB-C or barrel connector? Why some laptops in 2026 still rely on two charging ports"** (Jun 18 2026). USB-C PD "can theoretically deliver up to 240 W", but chargers that support it "are still rare and expensive". The article names no laptop that combines barrel + USB-C or two USB-C inputs at once. G (paraphrased by the fetch tool).
- A Razer Insider thread (Blade 18, 330 W brick with USB-C outputs) asks whether inputs combine. No answer, and the poster says the Blade's USB-C ports take 100 W max each. G (thread) / not evidence.

## What it changes
- r126's finding still holds in Dec 2026: **no shipping aggregation precedent found**.
- A new practical point: 240 W EPR bricks are themselves rare and expensive in 2026, so "two 240 W bricks" is a doubled premium accessory. This strengthens r126's simpler alternative: cap X9 Performance near ~150 W package while charging, which sends ~70 W (1C) to the pack. A.
- A third route fits V1 better: V1 already requires a "power-delivery dock" for the top modes, and a dock can feed the laptop through **two of its TB6 ports at once**. That makes aggregation a dock feature, not a two-brick feature: one dock, two cables, both bonded. S. This also matches the V1 Unleashed rule ("requires external PSU + cooler").
- **No re-rank.** Confidence stays 0.8. The dock framing changes the product story, not the mechanism.

## Rule (proposed)
PW1 ships as **dock-side dual-port aggregation**. The Eventide dock sources two TB6 EPR feeds, and the laptop's two sink paths current-share via ideal-diode OR-ing. On a single wall brick, the HWTD applies the cap-while-charging policy (PW3), so 1C charging still happens.

## Still open
Francis names an "ON ADAPTER" input standard (V1 names none).
