# TOP-10 #6 · Which core leads single-thread? Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: `CPU/SolarEclipse/`, `CPU/SunsetCove/`, overview core charts, SKU model `CORE_SPECS`. Derivations in cpu/07 (DN-1), cpu/09 (core story), cpu/12 (SM-1). Related: Q45, Q57.

## 1. The short version

V1 gives the UHP (Solar Eclipse) the **speed** story and the DP (Sunset Cove) the **IPC** story. Multiplying V1's own IPC and clock claims, the two land almost level at max turbo, with DP a hair ahead: **DP 1.41×, UHP 1.39× a Panther Lake P-core**. Both sit at roughly Apple M5 level. UHP's clear lead comes only from V8 HyperBOOST bursts (8–40 ms).

## 2. What V1 says (verbatim)

**UHP · Solar Eclipse**
- "The fastest-clocking x86 core Intel has ever committed to silicon."
- "Built wide for heat dispersion, it sacrifices peak IPC density in favor of raw frequency headroom."
- Badges: "8-Wide Decode Front-End" · "6.0 GHz Max Turbo (TBM 5.0)" · "No SMT — By Design" · "V8 HyperBOOST · Exclusive". Stat: "+67% Peak Clock vs PTL".
- IPC claim: +18% vs PTL P-core.

**DP · Sunset Cove**
- "The IPC workhorse"; "highest IPC in lineup"; "widest on-chip"; "deepest OOO window".
- 10-wide, ROB 720; IPC claim +38% vs PTL P-core; turbo 5.2 GHz; SMT.
- Overview chart IPC: DP 7.78, UHP 7.33, UHE 4.18, SPE 3.56, LPE 2.13.

## 3. The arithmetic (V1 numbers only)

| Core | IPC vs PTL P-core | Turbo | ST vs PTL P-core (IPC × clock / 5.1 GHz) | CB24 est. | vs Apple M5 (CB24 199) |
|---|---|---|---|---|---|
| UHP | 1.18 | 6.0 GHz | **1.39×** | ~180 | 0.90× |
| DP | 1.38 | 5.2 GHz | **1.41×** | ~183 | 0.92× |
| UHP + V8 (burst) | 1.18 | 10 GHz | 2.31× | ~300 | 1.5× (8–40 ms only) |

PTL P-core baseline: Cougar Cove 5.1 GHz (Core Ultra X9 388H, CB24 ST 129.8). V1's "+67% peak clock" assumes a 3.6 GHz baseline, not 5.1 GHz (cpu/07). GB6 lands at ~4,250 for both, about level with M5.

**What would move it** (same method):
- UHP at **6.5 GHz** (a figure in the coordinator's V2 notes for Solar Eclipse max turbo): 1.18 × 6.5 / 5.1 = **1.50×**, CB24 ~195. UHP leads DP; still ~0.98× M5 in CB24, ~1.07× in GB6.
- UHP leading M5 by 20% in CB24 (~239) needs **1.84×** PTL: IPC +56% at 6.0 GHz, or +45% at 6.5 GHz.
- In V1's 2028 launch year the Apple comparison is M7-class (skus/launch-landscape-2028.md), so any lead over M5 shrinks further.

## 4. Readings V1 supports

1. **Two leaders, two kinds of ST** (Backed). UHP "sacrifices peak IPC density in favor of raw frequency headroom"; DP is "the IPC workhorse". V1 designs DP to have more IPC, and V8 to give UHP the peaks.
2. **DP is the fastest sustained single thread** (Extend). V1's own numbers support "fastest non-burst single thread in the lineup" for DP; no page says it today.
3. **UHP is the fastest responsive thread** (Backed with a reading). V8's 8–40 ms bursts hit app launches, UI and compile bursts, where 2.31× is felt; benchmarks that run for seconds see 1.39×.

## 5. Points that need a call

- **Which core does Eventide market as its single-thread champion?**
- **Is "Apple M5 level" sustained ST acceptable** for a 2028 flagship, with the lead coming from V8, or should the core targets rise?
- **UHP: more IPC or more clock?** V1's UHP is a frequency design by its own words. Raising IPC changes its identity; raising clock keeps it.

## 6. Ways to settle it (options, not a ruling)

| Option | What it means | Result (V1 method) |
|---|---|---|
| **A. Keep both, name both** | UHP = burst/responsiveness lead (V8); DP = sustained ST lead. Say it on both pages. | No number changes |
| **B. Raise UHP clock** | Max turbo up (e.g. 6.5 GHz). Keeps UHP's frequency identity. | UHP 1.50× > DP 1.41×; ~M5 level |
| **C. Raise UHP IPC** | +30–56% IPC vs PTL. UHP becomes wide and fast. | UHP 1.7–1.84×; leads M5 class |
| **D. Make DP the ST lead** | UHP stays the burst core; DP gets the "fastest single thread" headline. | DP 1.41× (or more with a clock bump) |

## 7. Related

- cpu/01, cpu/02 (verbatim core pages), cpu/07 (DN-1), cpu/09 (core story), cpu/12 (SM-1, per-SKU ST/MT), FIRSTS-CHECK F1 (fastest-clocking claim backed on V8; plain 6.0 turbo is 0.2 GHz under the i9-14900KS).
