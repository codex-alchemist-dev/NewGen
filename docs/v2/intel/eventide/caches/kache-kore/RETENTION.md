# Kache Kore idle retention (round 1, PROPOSED)

Status: PROPOSED, Dec 17 2026. Nothing here is decided. Kache Kore V2 owns Kache retention; this doc takes over open item 7 of `../../families/IDLE-LEDGER.md`. Docs only, product voice, no page plan. `kache_retention.py` (same folder) prints every number here.

## V1 framing kept

- V1: "HW Thread Director dynamically routes hot data" (hub, Kache Kore row). Every option below is picked by HWTD at runtime, so this stays true.
- V1: Kache "masks ZAM latency" (hub memory table). Retention options keep the hot set close so the first access after idle still avoids ZAM where it can.
- Francis rule (ledger standing rules): memory holds its data by default. Every option keeps the data in Kache (SRAM or IGZO) or in ZAM. None throws data away.

## Inputs

Tags follow the ledger: `F` Francis, `C` coordinator, `U` tile doc not checked, `A` assumption made here.

| Input | Value | Tag |
|---|---|---|
| SRAM retention at the 0.45 V park rail | 0.62 / 1.81 / 43.8 µW per MB at 25 / 40 / 85 °C, doubling about every 9.8 °C | Druid r3 rate via the ledger `U` |
| Hot tier share of Kache | 1/3.5 of capacity | ledger `A` |
| IGZO hold | 0.25 nW per MB at 40 °C, 8 nW per MB at 85 °C | ledger `A` |
| Kache move energy | 0.4 pJ/bit (3.4 µJ per MB) | `C` |
| ZAM energy | 1.2 pJ/bit decided (10.1 µJ per MB); 0.57 rated (4.8 µJ per MB) | `F` / `U` |
| Kache sizes | Core 500 2–12 GB, Core i500 4–12, Core Ultra 500 8–12, Xeon X7 12, X9 16, Atom none | `SIZES-PROPOSAL.md` `F` |

## Option A: retention voltage on the hot tier

The whole hot tier stays in SRAM. In idle, HWTD drops its rail and adds reverse back-gate bias. Both use hardware 04A already has: the Vmin Ladder step at 0.30 V and the dynamic back gate (decided Dec 16).

| Step | Effect | Tag |
|---|---|---|
| Rail 0.45 → 0.30 V | Power falls 2.25× (0.67× rail, and leakage current 1.5× lower) | `A` |
| Reverse back gate, +60 mV Vt | Subthreshold leakage falls 8.4× at 65 mV/dec | `A` |
| Combined | About 19× lower: 0.096 µW per MB at 40 °C, 2.3 µW per MB at 85 °C | `A` |

- Wake: rail and back-gate restore in under 1 µs `A`, then normal hot-tier access. No data moves.
- Break-even: nearly immediate. Entry and exit cost only the rail and back-gate swing, in the nJ class (compare the 2D Kanvas rail recharge of about 20 nJ `U`).
- Gate to check: the hot-tier cell must hold data at 0.30 V with the raised Vt (data retention voltage). Range if the assumptions move: about 10–30×.

## Option B: 64 MB retained tier, the rest moved down

HWTD keeps a 64 MB idle working set in SRAM retention. The rest of the hot tier leaves SRAM, and that SRAM is cut.

- B1, to IGZO: hot lines move down into the IGZO tiers, so the data stays in Kache. Lines touched after wake cost IGZO latency (about 10–14 ns, coordinator estimate) once and are promoted back. Moving lines down displaces the coldest IGZO lines; clean ones are dropped (ZAM holds them) and dirty ones are written back.
- B2, to ZAM: clean hot lines are dropped, because ZAM already holds them. Dirty lines are written back first. A line touched after wake costs the ZAM path (≤1.5 µs wake, then the fetch).
- Combined with A: the 64 MB kept set also sits at retention voltage.
- 64 MB is a starting size `A`. HWTD sizes it from the measured idle hit pattern. For scale, one 4K 8-bit frame is about 33 MB.

### Break-even per MB

`t_be = transfer energy / power saved`, with power saved against SRAM retention.

| Move | Energy per MB | vs 0.45 V retention: 25 / 40 / 85 °C | vs option A: 40 / 85 °C |
|---|---|---|---|
| To IGZO, one way (ledger figure) | 3.4 µJ | 5.4 s / 1.9 s / 77 ms | 35 s / 1.5 s |
| To IGZO, round trip (down, then promoted back) | 6.7 µJ | 10.7 s / 3.7 s / 153 ms | 70 s / 2.9 s |
| To ZAM, clean line, restore at 1.2 pJ/bit | 10.1 µJ | 16 s / 5.6 s / 230 ms | 105 s / 4.4 s |
| To ZAM, clean line, restore at 0.57 pJ/bit | 4.8 µJ | 7.7 s / 2.6 s / 109 ms | 50 s / 2.1 s |
| To ZAM, dirty line, write back and restore | 20.1 µJ | 32 s / 11 s / 460 ms | 210 s / 8.7 s |

Read: the round trip is the honest figure, since promoted lines come back. Against option A, a move only pays on long idles at 40 °C (over a minute). At 85 °C it pays within about 3 s.

## Per-family Kache idle (mW)

Kache line only: hot tier plus IGZO hold. Ranges run from the smallest to the largest part in each family.

| Family | Today (0.45 V retention) 40 / 85 °C | A: retention voltage 40 / 85 °C | B: 64 MB kept, rest in IGZO or ZAM 40 / 85 °C | A + B 40 / 85 °C |
|---|---|---|---|---|
| Core 500 (2–12 GB) | 1.1–6.4 / 26–154 | 0.06–0.34 / 1.4–8.2 | 0.12 / 2.8–2.9 | 0.01 / 0.16–0.25 |
| Core i500 (4–12 GB) | 2.1–6.4 / 51–154 | 0.11–0.34 / 2.7–8.2 | 0.12 / 2.8–2.9 | 0.01 / 0.18–0.25 |
| Core Ultra 500 (8–12 GB) | 4.2–6.4 / 102–154 | 0.23–0.34 / 5.5–8.2 | 0.12 / 2.9 | 0.01 / 0.21–0.25 |
| Core Xeon 500, X7 (12 GB) | 6.4 / 154 | 0.34 / 8.2 | 0.12 / 2.9 | 0.01 / 0.25 |
| Core Xeon 500, X9 (16 GB) | 8.5 / 205 | 0.45 / 11.0 | 0.12 / 2.9 | 0.01 / 0.28 |
| Atom 500, Atom Ultra 500 | none | none | none | none |

### Family idle totals (ledger "now" with the Kache line replaced, mW, 40 / 85 °C)

| Family (top part) | Today | A | B | A + B |
|---|---|---|---|---|
| Core 500 (C9, 12 GB) | 132 / 283 | 126 / 138 | 126 / 132 | 126 / 130 |
| Core i500 (I9, 12 GB) | 107 / 257 | 101 / 112 | 101 / 106 | 101 / 104 |
| Core Ultra 500 (U7, 12 GB) | 146 / 299 | 140 / 154 | 140 / 148 | 140 / 146 |
| Core Ultra 500 (U9, 12 GB) | 156 / 309 | 150 / 164 | 150 / 158 | 150 / 156 |
| Core Xeon 500 (X7, 12 GB) | 162 / 321 | 156 / 175 | 156 / 170 | 156 / 167 |
| Core Xeon 500 (X9, 16 GB) | 218 / 428 | 210 / 234 | 210 / 226 | 210 / 223 |

Read: option A alone removes about 95% of the Kache idle at 85 °C with no data movement. A + B brings Kache below 0.3 mW on every family at 85 °C. After either, Kache is no longer the largest idle item at 85 °C; ZAM, I/O and Killer are.

## Proposed HWTD ladder (awaiting the coordinator and Francis)

1. Idle starts: hot tier to option A (retention voltage and back gate). Exit under 1 µs.
2. Idle past the break-even for the measured temperature (about 70 s at 40 °C, about 3 s at 85 °C, round trip): keep 64 MB at retention voltage; move dirty hot lines to IGZO; drop clean hot lines that ZAM holds, or move them to IGZO where IGZO has clean victims.
3. HWTD reads temperature from Island Sense Mesh and idle-time prediction from the LPNPU, as in the ledger's break-even rule.

## Conflicts and checks

1. The ledger counts X7 at 16 GB. The decided cap puts X7 at 12 GB (`SIZES-PROPOSAL.md`). This doc uses 12 GB, so X7 today is 162 / 321 mW, not 164 / 372.
2. The per-MB SRAM rate is the Druid L2 rate. A 04A hot-tier cell figure would replace it.
3. Data retention voltage of the hot-tier cell at 0.30 V with +60 mV Vt is unchecked.
4. Back-gate Vt shift and 65 mV/dec slope on 04A are assumptions.
5. IGZO retention above 85 °C is still an open gate (README).
6. Hot-tier share of 1/3.5 is the ledger's assumption.
