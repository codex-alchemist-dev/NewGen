# Round 109: TH4 assumption audit (ambient-masked fan control via GNA)

Research only; everything here is proposed. Source: round12/21 (TH4), extended to the dock in round 33. A2 feed cost is in round 43 (1.1 mW). Script: `th4_margin.py` / `.out`.

## V1 check first (re-grepped every Intel/Eventide page)
- The SKU pages say "Active laptop cooling, fans audible" for Performance.
- Darkmont says "thermal silence … no fan activation … no audible noise" on LPE.
- The GNA tile lists "Acoustic Context Awareness: Classify audio environment (office, car, outdoors, music playback) to tune processing parameters dynamically".
- **V1 has no fan control tied to room noise. TH4 stays N** and builds on V1's GNA acoustic context.

## In short
- **The core idea is prior art, not new.** HP's US 11,720,154 B2 (priority 2019) describes "a microphone … to determine a volume of ambient noise" and allowing more fan noise when the room is louder. US 9,311,909 ("Sensed sound level based fan speed adjustment"), US 8,295,504 and US 6,591,198 are older relatives.
- That makes TH4 **grounded (G-pattern), but no longer "the most inventive item"** in round 12. What NewGen adds is on top of it:
  - GNA scene classification, already in V1;
  - a fan-aware noise estimate;
  - a tonality margin;
  - per-AFFINITY dBA budgets;
  - HWTD pre-spin;
  - the dock extension.
- **One number was optimistic.** Round 12's "+45 % heat removal in a 40 dBA room" assumes the fan is masked right up to the room level. Fan blade-pass tones stay audible below broadband room noise; ECMA-74 and ECMA-418 rate tonality separately for this reason. With a 3-6 dB tonal margin the 40 dBA case is **+16-29 %**. It reaches +39-56 % only in a 45 dBA room.
- **Verdict:** holds. Confidence goes from 0.8 to 0.85 (prior art shows it is practical), and impact 2.5 is kept. Value goes from 2.00 to 2.12, and the order is unchanged.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Fan sound power changes by 50·log10(rpm ratio) | **G** | Fan affinity / sound law. +10 dB gives ×1.58 rpm. |
| 2 | Heat removal ∝ airflow^0.8 | **A** | Forced-convection fin correlation. Kept. |
| 3 | Fan noise up to the room level stays masked | **A, optimistic (fixed)** | Tones are audible below broadband levels; ECMA-74 / ECMA-418 assess tonality separately. A 3-6 dB margin cuts the 40 dBA gain to +16-29 %. |
| 4 | The mic measures room noise, not the fan | **A, new requirement** | The fan's own noise contaminates the reading. Fix: subtract the known fan spectrum at the current rpm, or sample during brief low-rpm windows. Same idea as AUD1's reference tap. |
| 5 | Ambient-noise fan control is practical | **G-pattern** | HP US 11,720,154 B2 (2019); US 9,311,909; US 8,295,504; US 6,591,198. |
| 6 | GNA scene classes refine the cap (e.g. library vs café) | **E (V1)** | GNA tile: "Classify audio environment (office, car, outdoors, music playback)". |
| 7 | Mic used for level only, on-device | **A (privacy rule)** | Matches V1's always-on GNA, which processes audio locally. State that no audio leaves GNA. |
| 8 | Pre-spin is acoustic, not thermal (~45 s sink time constant) | **A** | Unchanged. |
| 9 | Feed cost 1.1 mW via A2 | **A (r43)** | Unchanged. |

## Re-rank
TH4 confidence goes from 0.8 to 0.85 (reason: patents show ambient-noise fan control is a practical, known pattern). Impact stays 2.5 because the gain is still large in louder rooms and on the dock. Value 2.00 → 2.12; order unchanged.

## Sources
- Google Patents US11720154B2 (HP, priority 2019-05-21). Description fetched; claims not read.
- USPTO search results: US 9,311,909, US 8,295,504, US 6,591,198 (titles only).
- ECMA-74 and ECMA-418 (titles only; used to show that tonality is assessed separately).
- V1 pages: SKU Performance rows, Darkmont, GNA tile.

> **Update (round 163):** #3 is re-anchored on the ECMA-74/418-1 prominence criteria (TNR < 8 dB, PR < 9 dB at ≥1 kHz, measured against room + fan). The gain now depends on the fan's own tonality. With a low-tonality fan (Noctua lineage), ~+29-45 % at 40 dBA is back in reach; with a typical blower, +16-29 % holds. See round163/168.
