# LPNPU — V2 round 3: open inputs closed from merged docs

Status: PROPOSED, docs only. Sources: `nodes/06E/ELECTRICAL.md`, `nodes/06E/LOW-VOLTAGE-0.2V.md`, `cpu/architecture/darkmont/v2-notes.md`.

## 1. Leakage, from 06E Ioff

06E Ioff (ELECTRICAL.md §3, model): **0.77 pA/µm at 0.2 V, 25 °C**; about 75 pA/µm at 0.30 V, 85 °C (estimate).
The LPNPU's 8 MB SRAM is 67 Mbit. Assuming about 0.3 µm of leaking width per bit (an assumption, not in the 06E docs):

| Condition | Leakage current | Power |
|---|---|---|
| 0.2 V, 25 °C | about 16 µA | **about 3 µW** |
| 85 °C (using the 0.30 V estimate) | about 1.5 mA | **about 0.3 mW** at 0.2 V |

- The **5 mW sentinel target holds**, even hot. Round 2's "200 TOPS/W leakage-inclusive" also holds at 25 °C, since leakage is microwatts against milliwatts of dynamic power at full rate.
- Hot retention above 85 °C needs the measurement the 06E docs already list as a gate.

## 2. Wake-on-voice chain, with V1's LPE figure

The Darkmont V2 notes quote V1's LPE page: "<1 ns power gating" and sub-µW cluster idle. My round-2 "under 50 µs" LPE resume was a guess and is replaced by V1's own figure.
- Keyword decision: under 20 ms after the keyword ends (unchanged).
- LPNPU to HWTD: under 1 µs.
- LPE cluster ungating: under 1 ns (V1).
- Total: **about 20 ms**, set by the keyword decision.

## 3. Still open
- 06E clock at 0.2 V: the 06E docs say a frequency-voltage curve is still needed (LOW-VOLTAGE-0.2V.md). So always-on throughput at 0.2 V stays unstated.
- Wake-on-voice owner: with Francis.
