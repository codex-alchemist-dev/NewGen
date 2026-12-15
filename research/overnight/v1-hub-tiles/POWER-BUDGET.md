# V1 Eventide: low-power budget check (Supersaver)

Overnight research (not V2). The question: do the per-tile power figures V1 prints fit inside the envelope V1 promises for its lowest profile? This adds up V1's own numbers only. No new physics.

## The promise
- Hub: "glides at 0.5W on battery", "On Battery 0.5W – 45W envelope".
- Thread Director: "SUPERSAVER 0.5 – 5W". Day-in-the-life: "Battery · Supersaver **0.8W** · Reading on the train · LPE cores only. Screen at 0Hz between page turns. Compute tile, E1080s, and **Druid all power-cut**. The OS ticks only when you do."
- Darkmont: "This is what sub-5W total system draw looks like in practice."

## Always-on floor, using V1's own lowest figures

| Block | V1 figure (page) | Must it stay on while reading? | W |
|---|---|---|---|
| 1 LPE core active | "Min power / core 0.18W" (Darkmont) | yes | 0.18 |
| LPNPU | "<0.3W Idle" (LPNPU), "never sleeps" | yes (always-on) | 0.30 |
| Thread Director | "Real-Time Power Draw ~2-3W Typical" (TD) | yes. It enforces the profile. | **2–3** |
| IPU | "0.3 W (standby)" (IPU) | unclear. Standby still draws. | 0.30 |
| Killer S1 | "Power Draw (Idle) <50 mW" (Killer) | yes, for connectivity | 0.05 |
| SONAR | "<10 mW continuous" (Killer) | if enabled | 0.01 |
| Klangkerne | "Idle leakage 1.8 mW" (Klangkerne) | yes | 0.002 |
| GNA | "<1 mW (always-on standby)" (GNA) | yes | 0.001 |
| Druid LP iGPU | hub: "3W floor", "Standby · low-activity · full (**no shutdown**)", "Always-on in Eventide" · TD: "power-cut" | **CONFLICT** | 0 (TD) or 3 (hub) |
| Display engine / 2DKR | 2DKR "<0.5W" (120 Hz scroll smoothing) | refresh is 0 Hz, so near 0 | ~0 |
| Memory self-refresh | not stated anywhere in V1 | yes | ? |
| **Sum without TD and Druid** | | | **≈ 0.84 W** |
| **Sum with TD (2 W)** | | | **≈ 2.8 W** |
| **Sum with TD and the hub's Druid floor** | | | **≈ 5.8 W** |

## Findings
1. **The 0.8 W "reading on the train" figure is exceeded by V1's own always-on blocks** (≈0.84 W) before the Thread Director, memory refresh or the panel are counted. It only works if LPNPU and IPU drop well below their printed idle figures, and the IPU is plainly gated off while reading.
2. **The Thread Director's "~2–3 W typical" alone breaks the 0.5–5 W Supersaver floor's lower half.** This is the same tension as dossier 14 §6.5. A V2 HWTD needs a µW-to-mW always-on slice. (Francis's later "director cores" decision, with one core per tile and one root, gives a natural path: only the root stays awake.)
3. **Druid: always-on or power-cut?** The hub says "no shutdown" and "3W floor". The TD page cuts it in Supersaver. If the hub is right, Druid alone is ~4× the 0.8 W figure.
4. **Wake-on-voice costs three different amounts**: "~0.5W" on Darkmont LPE (Darkmont workload map), 45 mW on GNA (GNA page), and LPNPU's share of <1.4 W. The same task differs by about 10× depending on the engine. V1 never says which one the TD actually chooses.
5. **Music playback "~0.4W" on LPE cores** (Darkmont) vs Klangkerne raw mode 31 mW (Klangkerne). If Klangkerne plays audio, LPE playback power is mostly decode and I/O. The two pages read as if each owns playback.
6. **"Clock / Timers ~0.18W"** equals one whole LPE core at minimum power. Real always-on timer blocks are µW-class. V1 assigns a full core.
7. **Memory self-refresh isn't budgeted anywhere in V1.** (V2 floorplan work assumes ZAM self-refresh of 0.161 W per stack, which on an 8-stack X9 is ~1.3 W, already above 0.8 W. That's a V2 note, recorded here only as context.)

## What would have to be true for V1's 0.8 W (no decisions, just conditions)
- TD root logic ≤ ~50 mW, with the rest of the director fabric gated.
- LPNPU idle ≤ ~0.1 W, or LPNPU gated with GNA covering wake-word (GNA is the 45 mW option).
- IPU and Druid fully power-gated (TD page wording).
- Memory in deep self-refresh or partial-array self-refresh, with only the working set retained.
- Panel: 0 Hz with a self-refresh panel (the "Screen at 0Hz" line already implies a PSR-style panel).
