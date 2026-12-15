# XeSS 5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+ (V2 notes)

Source: Eventide index, "XeSS 5.0 / AI upscaling & frame gen" section (V1 copy, quoted as written), plus the Druid page's XMX4E section and the Elementalist frame-gen notes (api-feature-audit.md, kept decisions). The XeSS model work is owned by the XeSS thread; this file covers the Eventide-side hardware, placement and claims.

## V1 framing (verbatim)
- Section lede: "Eventide's Xe5 architecture and 256-TOPS HNPU combine to deliver Intel's most advanced AI rendering suite yet — XeSS 5.0 upscaling, XeFG 3.0 frame generation, Xe-MFG 2.0 multi-frame generation, and the new XeLL Pro+ latency compensation system. Together they transform raw GPU performance into the highest-quality, lowest-latency gaming experience on any mobile platform."
- Tags: "HNPU-Accelerated", "Xe5 Architecture", "4× Frame Multiplier", "NEXT IN AI RENDERING".
- XeSS 5.0: "5th-gen AI upscaler powered by HNPU XMX5. Near-native image quality at Performance preset. Temporal stability improvements rival native rendering in motion clarity and fine detail." Table: "Quality mode: Near-native IQ", "Perf uplift: Up to 3.5× framerate", "Acceleration: HNPU XMX5 units", "SDK: OpenXeSS 5.0 API".
- XeFG 3.0: "AI frame interpolation generating synthetic frames between rendered frames. 3rd-gen model improves motion handling and ghosting elimination by 60% vs XeFG 2.0." Table: "Multiplier: Up to 2× per frame", "w/ XeSS combined: Up to 7× effective fps", "Motion quality: +60% vs XeFG 2.0", "API: DX12 / Vulkan".
- Xe-MFG 2.0: "Generates multiple AI frames per single rendered output. Combined with XeSS 5.0, achieves up to 4× frame multiplication — the most aggressive frame gen Intel has shipped." Table: "Max multiplier: 4× (with XeSS 5.0)", "AI engine: HNPU + Xe5 XMX5", "Min native fps: 30 fps for quality", "Frames generated: 2–4 per render".
- XeLL Pro+: "Anti-latency system with hardware frame warp. Reads mouse and controller input at the hardware level, shifts the completed frame in the direction of motion before it reaches the display, then runs an HNPU edge-regeneration pass to AI-inpaint the newly revealed screen borders — eliminating the perceptual lag introduced by frame generation entirely." Table: "Effective latency: ≤ native w/ 4× MFG", "Works with XeFG 3.0 + Xe-MFG 2.0".

## Claims ledger

| # | V1 claim | Gap | Label |
|---|---|---|---|
| X1 | XeSS "Up to 3.5× framerate" at Performance preset | A vendor figure with no basis in the repo. Internally consistent: 3.5 × 2 = 7 for XeSS + XeFG | S |
| X2 | Frame multipliers defined three ways: XeFG "up to 2× per frame"; Xe-MFG "2–4 generated per render"; Xe-MFG "up to 4× frame multiplication" | "2–4 generated per render" plus the rendered frame is 3× to 5× total, not 4×. The XeSS page mixes "per frame", "generated" and "total" | P (one definition) |
| X3 | Xe-MFG 2.0 "4×" with XeSS 5.0 | 3.5× upscale times 4× generated would be 14×, and V1 does not say which multiplier the 7× or 4× is. Needs one stated chain | P |
| X4 | "Motion quality +60% vs XeFG 2.0" | Relative to an unnamed baseline in the repo | S |
| X5 | XeSS acceleration on "HNPU XMX5 units" | The HNPU is a separate 256-TOPS NPU. XMX5 units sit in the Elementalist Xe5 cores, not in the HNPU. Naming error | P (fix the unit name) |
| X6 | Where XeSS runs on a Druid-only system: the Eventide index says HNPU; the Druid page says XMX4E handles "real-time image upscaling ... per-pixel super-resolution" | Two engines named for one job. A Druid-only laptop may have no HNPU | P (Q3 in OPEN-QUESTIONS.md) |
| X7 | "XeLL Pro+ ... Effective latency ≤ native w/ 4× MFG" | Interpolation needs the next rendered frame, which adds at least one base frame of latency. Frame warp reduces display latency, but it cannot remove the buffering that interpolation needs. "≤ native" holds only with extrapolation (no added latency, as kept). Coordinator physics check | S (coordinator physics) |
| X8 | HNPU "AI-inpaint the newly revealed screen borders" after warp | Warp-plus-inpaint on the border is research-stage, not shipping | S |
| X9 | XeFG 3.0 generates "between rendered frames" only | Kept decision is extrapolation and interpolation, selectable. V1 lists only interpolation | P (add extrapolation mode) |
| X10 | "Min native fps 30 fps for quality" | A design floor. Needs a test basis | S |
| X11 | "Near-native image quality at Performance preset" | Vendor claim | S |

## Surpass list
| # | Tech | Precedent | Numbers it buys | Label |
|---|---|---|---|---|
| T1 | **Extrapolation-mode multi-frame generation** (no added buffering) | Intel ExtraSS and GFFE (per the Elementalist api-feature-audit.md notes) | The honest route to "latency ≤ native" for MFG. Interpolation stays selectable for quality | G (precedent) / S (with 4× count) |
| T2 | **Late-warp on the display tile** (kept), fed by direct input | Frame warp in shipping low-latency stacks (Reflex 2 Frame Warp; the Elementalist notes cite 56 to 14 ms in one title, vendor-reported) | Lowers displayed latency. Warp lives on the display tile, so Druid and Elementalist both get it | G (precedent) / S (Eventide number) |
| T3 | **Beam-raced band warp** on the display tile | Research (beam-racing patents) | Warp per scan band, not per frame | S |
| T4 | **Counted multiplier**: one definition, "output frames per rendered frame", stated per mode | None needed | Removes X2 and X3 | P |
| T5 | **Frame-count budget from display Hz**: generate only as many frames as the panel needs | Display-rate matching is standard | Fewer generated frames at low power, same smoothness (est.) | P |
| T6 | **Druid-hosted XeSS on XMX4E** for Druid-only systems, with HNPU or XMX5 taking the big models when present | XMX INT4 path on the Druid page | Makes XeSS available on every Eventide SKU with an XMX4E or XMX5 engine (one runtime, two engines) | P (Q3) |
| T7 | **Border-only inpaint** after warp, sized to the revealed area | Warp-and-fill is research | Keeps the HNPU pass small: work scales with revealed border, not the full frame (est.) | S |
| T8 | **Per-generated-frame energy budget** on the page, measured on the display tile | None | A number the page can state once silicon exists | P |

## Notes
- The ledger items X7 and X8 are the physics items. X2 and X5 are naming and definition fixes.
- Page copy must not state a multiplier that the counted-multiplier rule (T4) does not produce.
