# Round 131: B4=U1+T1+F1 assumption audit (UWB 802.15.4ab + Thread + NFC on the Killer S1)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Items (round9/18 lines 40-45; = round 1's B4), rank 39: U1 UWB 802.15.4ab radio on the S1 (~1.5 mm2 14A-E), sensing framed as an extension of V1 SONAR; T1 Thread 1.4 radio sharing the 2.4 GHz front-end (~0.2 mm2); F1 NFC controller with the payment secure element in the PSM.
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- Grep of Intel/Eventide/** (incl. SKU pages, Tile/KillerS1) for UWB, Ultra-Wideband, SONAR, Thread (not Director), Matter, NFC, 802.15, Bluetooth:
  - **UWB, NFC, 802.15.x: no hits.** G.
  - **Thread/Matter as networking: no hits** ("Thread" hits are Thread Director; "Matter" hits are "Why MLO Matters", "Why MCY Matters"). G.
  - V1 S1: "Killer SignalBoost S1 wireless tile — Wi-Fi 7, Bluetooth 6.2 and 5G cellular with SONAR presence sensing"; hub "Bluetooth Core 6.2", "SONAR Presence WiFi-signal proximity detection · LPNPU-powered". G (verbatim).
- Consequence: all three are real gaps; U1 sensing is an extension of SONAR, not a replacement. Not a re-proposal. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| IEEE TG4ab scope: high-integrity ranging improvements, "sensing capabilities to support presence detection and environment mapping", and "tightly coupled hybrid operation with narrowband signaling to assist UWB" | G | IEEE 802.15 TG4ab page |
| A P802.15.4ab **PAR extension** was filed in 2025, i.e. the standard was not finished on its original schedule | G (document exists) / A (current ballot stage unknown) | IEEE mentor 15-25-0378 |
| iPhone 15 Pro and later ship a Thread radio | G (titles: MacRumors 2023, 9to5Mac 2025) | macrumors.com, 9to5mac.com |
| M3/M4-era MacBook Pro/Air, iMac, iPad Pro/Air carry Thread radios found in FCC filings, possibly inactive; Apple doesn't list them | G | MacRumors Jun 2024 |
| Apple puts Thread on its N1 wireless chip (iPhone 18 Pro claim) | A (title only) | macobserver.com |

**Consequence:** Thread in phones **and laptops** is shipping practice (Apple). UWB 802.15.4ab is real but late, which changes U1's framing.

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| U1 ~1.5 mm2 14A-E with AoA chains | A | No die-area source; node rule (RF on 14A-E) G |
| Ranging 0.5 mW at 1 Hz, 5 mW at 10 Hz | A | Order of magnitude consistent with narrowband-assisted wake (the 4ab NBA mode exists for this) |
| T1 shares the 2.4 GHz front-end, ~0.2 mm2 | A | Apple's integration on one wireless chip supports sharing (A) |
| T1 border router ~9 mW listening, so only on charger/laptops | A | Matches Apple's choice to keep Mac radios dormant |
| F1 payment SE inside the PSM | A | Fits V1 PSM isolation; payment certification (EMVCo/CC EAL5+) is a separate burden (A, cf. B5 iSIM TRE in r119) |

## 4. Trade-offs (up front)
- **U1 should ship as 802.15.4z (FiRa-certifiable) with a 4ab upgrade path**, not "4ab only": 4ab is still in extension. A.
- U1 sensing overlaps SONAR; it must be pitched as centimetre-level near-field next to SONAR's room-scale Doppler, never as a SONAR fix. G (rule: never imply V1 flawed).
- F1 payment SE needs EMVCo-class certification of the PSM, the same burden as B5's iSIM TRE. A.
- Thread on a laptop is low value unless it acts as a border router on charger. A.

## 5. Ranking
Kept at **0.94** (rank 39). Apple's Thread practice raises confidence in T1; 4ab's delay lowers U1's; they cancel. No change to rank_all.py.

## 6. What would have to come true
1. 802.15.4ab publishes before Eventide ships, or U1 ships 4z first. A.
2. PSM achieves payment-SE certification (F1) and TRE (B5) together. A.
3. Atom 12 x 10 mm package fits the ~3-4 mm2 of S1 additions (open since round 9). Open.

> **Update (round 188):** FiRa (Oct 2025) is building 4ab features on its 4z base "to ensure backward compatibility" and calls 4ab "forthcoming". The 4z-first rule is now G. No re-rank. See round188/197-B4-SECOND-PASS.md.
