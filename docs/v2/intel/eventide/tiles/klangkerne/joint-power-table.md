# Klangkerne + SoRT joint power table (draft for Sonoral to confirm, Dec 17 2026)

Status: **every figure is Proposed**, and these are estimates. Klangkerne rows come from Klangkerne rounds 2–13. SoRT rows are copied from Sonoral `audio/FIGURES.md` (PR 597) and SoRT round 4 (PR 612). **Sonoral and SoRT own their rows and must confirm them.** Scope: Core 500, one SoRT die, the V1 reference scene (64 sources, one listener) unless a row says otherwise.

V1 splits the tile into four power domains ("mixer/DSP · TE+DU · BDU+IRA · Hallraum"), and the V1 tile page gives figures per domain (from the gating demo): D1 82 / 22, D2 238 / 0, D3 54 / 0, D4 38 / 9 mW (full / raw). These add to 412 and 31 mW. The table keeps V1's four domains.

## 1. By state

| State | D1 mixer/DSP (Klangkerne) | D2 + D3 SoRT | D4 Hallraum (digital + analog bias) | Leakage | **Total** | V1 |
|---|---|---|---|---|---|---|
| Idle (nothing addressed) | cut (K23) | cut | cut | ≈0.2 (always-on control + retained memory) | **≈0.2 mW** | 1.8 mW |
| Trickle, headphones (K22/K23) | cut | cut | ≈0.7 (Stream Lane, ASRC, PLL, bias, modulator) | ≈0.5 | **≈1.2–1.3 mW** | — (V1 raw 31) |
| Raw mode, game mix without SoRT (estimate) | ≈4–6 (2–3 Klang Cores) | cut | ≈1.5–7 (analog at normal listening) | ≈1.0 | **≈7–14 mW** | 31 mW |
| Full reference scene | ≈28: Klang Cores and FDN ~25, K4 1.8, K15 0.8, K16 0.3, K19 0.11 | **6.0** (FIGURES r5, case E). Add **≈6.8** if S7's 2,048 late 32-bounce paths are on (SoRT r4) | ≈6–12: Hallraum digital ≤5, Stream Lane 0.41, analog ~1–7 | ≤1.8 | **≈42–48 mW**, ≈49–55 with S7 late paths | (V1 states SoRT "118 mW" for the scene) |
| Peak, one die | ≤≈42 to fit (see §2) | **346** (SoRT r2: TE + DU + BDU + IRA) | ≈24 (digital ≈5.4 + full-volume front-end bias ≈18, round 4) | — | **≈412 mW if D1 ≤ 42** | 412 mW |

**Headphone drive is outside these totals,** as in V1. V1's D4 is 38 mW, which cannot include 200 mW into 32 Ω. The drive draws about 280 mW at the 200 mW peak (round 4) and about 0.01–1 mW at normal listening.

## 2. Checking the peak against V1's 412 mW
- SoRT's peak (346 mW) is above V1's D2 + D3 (292 mW). To keep V1's 412 mW combined peak, Klangkerne's D1 + D4 must stay ≤66 mW at the same moment. Klangkerne's D4 peak is about 24 mW, which leaves D1 ≤ about 42 mW. That is below V1's D1 of 82 mW.
- Whether 8 Klang Cores at full load fit inside 42 mW is not yet sized. If they do not, there are three options: (a) HWTD keeps the sum under 412 mW (the TE and the cores rarely peak together), (b) the peak line rises above V1's 412 mW, or (c) SoRT trims its peak. **This is for Sonoral and the coordinator; Francis decides if V1's 412 mW changes.** Recommendation: (a). The peak is a design maximum, not a sustained load, and HWTD already owns it.
- This links to V1 conflict #6 (412 mW against 2 × 210 mW TE), which the SoRT thread holds.

## 3. Per extra listener and per tier (Klangkerne side)
- Each extra listener adds ≈2.6 mW on Klangkerne (round 10). SoRT's per-listener cost is in Sonoral's table.
- SoRT per tier (FIGURES r5): 6.0 / 19 / 75 mW at 6,144 / 24,576 / 100k paths. Klangkerne's D1 grows with sources and listeners, not with ray-path count.

## 4. Agreed (coordinator, Dec 17)
HWTD keeps the coincident Klangkerne + SoRT sum under V1's 412 mW. This goes to Francis only if 412 changes.

## 5. Open for Sonoral
1. Confirm the SoRT rows (6.0, +6.8 with S7, 346 peak).
2. The FIGURES.md latency rows still show the per-sample Hallraum "ask" at ≈0.6 ms. Klangkerne round 8 answered it at **≈0.36 ms** wired (≈0.53 ms with an 8-tap look-ahead). The "blocking stage: Hallraum output 0.95 ms" row no longer applies to the Stream profile.
3. Sonoral's "≈46 mW whole chain" agrees with this table's ≈42–48 mW. Klangkerne's own Tiefton line is now 0.11 mW (K19 multirate) instead of 0.9, and its analog line depends on listening level.
4. The peak question in §2 (coordinator has ruled; see §4).
