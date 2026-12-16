# Round 24: display energy from the SoC side (panel tech untouched)

Research only, not V2. Everything here is **proposed**; Francis decides. Model: `display_model.py` / `.out`.
Labels: (G) grounded/published, (A) my assumption, (S) speculative.

## V1 grep first: what Eventide already does
- **Refresh On Demand:** "The display pipeline drops below the industry's 1Hz floor — to zero. The panel simply does not refresh until content changes."
- **Thread Director:** "Display Refresh-On-Demand Coordination".
- **2DKR:** 16-layer hardware overlay compositor, "each independently scrollable, alpha-blendable"; "the display controller reads directly from the overlay compositor's output buffer"; <1 W full desktop composition, <100 mW static desktop.
- **Links and formats:** full VRR, DSC 1.2a, iDP 1.0, eDP 1.6, HDR10+ Ultra and Dolby Vision 2 tone-mapping on BionzXR.
- **Already proposed elsewhere (not re-proposed):** floorplan 2DKR sizing includes "FB compression" (awaiting Francis); tile-tech R5-1 Event Overlay on the decided direct-scanout plane; tile-tech C25 MFX display-direct decode; my round 8 DSP1 (one-lane iDP Lite) and DSP3 (pipe scaler/colour engine); C10 attention blanking.

So static screens already cost almost nothing on the SoC side. What is left is the **"active but slow"** time (typing, reading with a cursor, token streaming, slow map pans) and the **emitted light** itself.

## The four items

| ID | Item | Status vs V1/V2 | What it does |
|---|---|---|---|
| D1 | Content-adaptive refresh governor | **E** (extends V1 ROD + TD coordination) | 2DKR knows each layer's scroll velocity and update cadence; HWTD picks the lowest smooth rate (30-48 Hz while typing or streaming tokens, cadence-locked 24/25/30 for windowed video) instead of 60-120 Hz. Complements ROD, which only covers "nothing changed". |
| D2 | Compressed layer surfaces | **E** (extends floorplan 2DKR "FB compression") | Lossless ~2x compression of app UI surfaces that 2DKR reads. 2DKR composes inline (V1), so there is no full-frame write-back to save; only layer reads. |
| D3 | Damage-region composition + selective update on iDP | **Mostly covered** (eDP 1.6 includes Panel Replay / selective update) | Addition: 2DKR tracks dirty rectangles and composes only those, and iDP carries the same selective-update packets as eDP 1.6. |
| D4 | Luminance-only perceptual budgeting | **N** (S) | HNPU/LPNPU saliency map scales luminance down outside the area being read, within perceptually lossless limits. **Luminance only, no hue moves**, so pure tones stay pure (Puretone-safe). Off in camera viewfinder and creator/reference modes; user opt-in. Runs on the 95 % of screen-on time C10 doesn't already blank. |

## Results (Wh saved per day)

| Day | Display Wh | D1 | D2 | D3 | D4 | All 4 | % of day |
|---|---|---|---|---|---|---|---|
| Phone typical (18.5 Wh) | 6.85 | 0.31 | 0.06 | 0.06 | 0.41 | **0.85** | 6.7 % |
| Phone heavy | 11.57 | 0.41 | 0.08 | 0.07 | 0.61 | **1.17** | 4.2 % |
| 594H work day (70 Wh) | 27.75 | 1.12 | 0.03 | 0.12 | 1.61 | **2.87** | 4.6 % |
| 594H heavy day | 33.75 | 1.35 | 0.03 | 0.14 | 2.00 | **3.53** | 4.0 % |
| X9 battery day (70 Wh) | 28.50 | 1.21 | 0.03 | 0.12 | 1.69 | **3.04** | 3.3 % |

All four together cut display energy about **10-12 %**, which buys roughly 25-35 extra minutes of light use on the phone and 594H, and about 18 minutes on the X9.

## What the numbers say
1. **D4 and D1 carry it.** Both act on panel watts through what the SoC sends, which is where the energy is. D2 and D3 act on SoC memory and link watts, which V1 has already made small.
2. **D2 is nearly worthless on ZAM laptops** (0.03 Wh/day), because ZAM reads cost 1.28 pJ/bit and 2DKR has no write-back. It matters a little more on the LPDDR6X phone (0.06-0.08 Wh). It is still worth keeping in the floorplan's 2DKR item for bandwidth headroom on multi-monitor and 8K, not for battery.
3. **D3 is mostly covered** by V1's eDP 1.6. The real addition is damage-tracked composition plus iDP parity, worth ~0.1 Wh/day.
4. **None of this rivals memory.** Round 22's levers (H2 on the phone, PH1-Z on laptops) are larger on every battery day. Display stays the largest item because the panel itself dominates, and panel tech is out of scope here.

## Trade-offs, up front
- **D4** changes what the user sees. The literature's "perceptually lossless" figures (~10-25 %) come from user studies on phone content; I took the low end (5-10 % luminance). It must be opt-in and must never touch colour-critical modes. Speculative.
- **D1** risks visible judder if the governor guesses late. The answer is the 2DKR layer velocity hint (hardware-known, not inferred), with an instant jump to full rate on input. Its saving depends on the panel's refresh-dependent share, which varies by panel (Samsung's "up to 22 %" is a vendor maximum vs fixed 120 Hz).
- **D2** costs encoder/decoder area in 2DKR and the GPU/app surface allocators for a tiny battery gain.
- No item needs a new tile. D1, D2 and D3 live in 2DKR and the display tile; D4 uses the existing NPU and the BionzXR tone-map stage.

## Assumptions to check
Panel watts per activity are the rounds 19-21 assumptions (1.3 W phone, 3-3.5 W 594H, 4-4.5 W X9). Emission share 70 % of OLED power (A). Changed-frame rates 15-40 Hz on "active" content (A). Link power 40-100 mW (A), half of selective-update savings credited to V1's eDP 1.6.

Sources: [Samsung Display variable refresh, Note20](https://news.samsung.com/us/samsung-display-commercializes-new-variable-refresh-rate-technology-for-increasing-smartphone-power-savings-galaxy-note20/); PARVAI / ShutPix-class perceptual OLED dimming studies (found in search, numbers taken at the low end); VESA eDP 1.5 Panel Replay announcement.

> **Update (round 112):** The D1 governor concept ships: Windows 11 DRR (60 Hz for writing, a seamless 120 Hz jump for inking and scrolling) and Android setFrameRate (cadence-matched video). D1's addition is the hardware 2DKR signal (S). Condition: step only within VRR, with no mode switches. Confidence 0.7 -> 0.75. See round112/117.
