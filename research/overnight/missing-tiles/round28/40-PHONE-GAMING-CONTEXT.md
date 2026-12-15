# Round 28: phone gaming energy, context for brief question 14

Research only, not V2. **No Druid design proposals:** Druid V2 is a topic Francis will start himself. This round only collects V1's own numbers and does energy arithmetic. Model: `gaming_context.py` / `.out`.

## What V1 says (verbatim)
- **599HF SKU, D390:** "Power Envelope Min 0.3W standby, max ~3W active"; 14 Xe4E cores, 3,584 shaders, 1.87 GHz boost, DirectX 12 Ultimate.
- **Druid page:**
  - "Min active 3W (single EU)", "Max active 22W (D390, full load)".
  - "Power gating Per-shader EU (not per-core)", "Clock stepping 32-step adaptive ladder".
  - "a GPU that sustains a 3W active power floor for lightweight 3D workloads".
  - XMX4E "~553 TOPS at the D390's 14-core configuration".
- **599HF profiles:** Balanced 6 W and Performance 10 W are "Charger" contexts. The battery profiles are Supersaver 0.05 W and Efficiency 0.3 W. So V1 gives no on-battery gaming power for the phone. That gap is question 14.
- **Thread Director:** "Five 2D-only frames in a row? 2D Kanvas is pre-warmed and Druid stays dark. Complex shaders detected last frame? Druid DVFS is pre-scaled before the next command buffer arrives."
- **AI rendering:**
  - V1 presents XeSS 5.0, XeFG 3.0, Xe-MFG 2.0 and XeLL Pro+ as "Powered by HNPU + Xe5".
  - The Druid page says the HNPU handles "XeSS acceleration".
  - Atom Ultra has "No HNPU" and no Elementalist. **V1 doesn't say where, or whether, XeSS runs on the phone.**

Observation for Francis (not a correction): the phone SKU's "~3W active" maximum for the D390 equals the Druid page's "Min active 3W (single EU)" floor. He may want to say how the phone D390 sits on that ladder.

## Energy arithmetic (heavy phone day, all proposals on, from round 27)
- The day is **24.1 Wh** against the **18.5 Wh** pack, which is **5.6 Wh over**. Gaming is 10.4 Wh of it: 1.5 h × 6.9 W (SoC 5 W assumed, display 1.5 W, Wi-Fi + streaming 0.4 W).
- To fit 1.5 h of gaming, the SoC would need about **1.3 W** while gaming, 74 % below the assumed 5 W.
- At 5 W SoC, the heavy day fits about **42 min** of gaming. At V1's ~3 W D390 cap plus ~1 W for the rest of the SoC, it fits about **49 min**.

## The levers that exist (illustrative multipliers, A)

| Levers | SoC W | Minutes of gaming that fit |
|---|---|---|
| Baseline (Druid at ~3 W) | 5.0 | 42 |
| Frame cap 90 -> 60 fps (V1 VRR and TD DVFS pre-scale exist) | 3.7 | 51 |
| ~0.5× render pixels + temporal upscale (upscaler home on Atom unstated in V1) | 3.9 | 50 |
| Both | 3.0 | 59 |
| Both + 2× frame generation | 2.4 | 67 |

## What this tells question 14
1. **No combination of SoC-side levers fits 1.5 h of gaming into the heavy day on 18.5 Wh.** The best stack gets to about 67 minutes. The display alone is 2.25 Wh of the gaming block.
2. So the honest answers to question 14 are about **framing**, not silicon:
   - an on-battery gaming profile with a stated watt figure and session length (for example "~1 h of 3D gaming on a heavy day");
   - charger gaming at V1's Balanced/Performance 6-10 W;
   - or a larger pack than 18.5 Wh.
   Each is Francis's call.
3. Two V1 facts would sharpen this: the D390's on-battery gaming watts on the phone, and where XeSS runs on a phone with no HNPU (XMX4E or LPNPU are the candidates the page names as existing silicon).

Basis: V1 SKU/P9-599HF, GPU/Druid, Technology/ThreadDirector and hub AI-rendering sections. All multipliers are (A).
