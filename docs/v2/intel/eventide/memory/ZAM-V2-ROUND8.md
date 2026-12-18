# ZAM memory tile V2: round 8, does 06E-M keep its 10× retention margin at 85 °C? (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


Status: PROPOSED. This round is docs only, and nothing in it is decided. Francis decides.

The coordinator asked a question that round 7 §3 depends on. Round 7's 85 °C per-family idle (3.6–22 mW) assumes the decided 06E-M retention margin of ≥10× JEDEC still holds at 85 °C. This round checks the 06E docs. It then works out what each candidate access device would give, and proposes a route for Francis.

## 1. What the 06E docs say: not pinned
- **DEC16.md §5** (decided, Francis card, Dec 16): "Target: retention at least 10× the JEDEC requirement." Then: "The temperature for the 640 ms target is not yet stated; it is gated on a 85 to 105 °C retention measurement."
- **LOW-VOLTAGE-0.2V.md, post-lock:** "a retention measurement at 85 to 105 °C must exist before any hot retention figure is used."
- **ELECTRICAL.md §7d:** "The 85 to 125 °C retention measurement stays an open gate. No hot retention figure is cited."
- **RELIABILITY.md:** "Retention at 105 °C … The 85 °C figure is unverified."
- **The only 85 °C device figure** in the 06E docs is a model, not a source. It is logic-device Ioff of about **75 pA/µm at 0.30 V** (49–115 pA/µm), from ELECTRICAL.md §3, marked [C].
- **The docs never name the device** behind "06E's low-leak devices". It could be the silicon logic FET or 06E's IGZO device, which is already on 06E for the Kache tiers (DEC16.md §3).

**Answer:** the 06E docs do **not** establish the 10× margin at 85 °C. The temperature was left open on purpose, so round 7 §3's 85 °C row stays conditional.

## 2. What the margin needs: a leakage budget per cell
- **Basis (model):** storage capacitance C_s = 8 fF, with allowed decay ΔV = 0.2 V before sensing fails.
- **At 85 °C, 640 ms (10× JEDEC's 64 ms):** I_leak ≤ 8 fF × 0.2 V ÷ 0.64 s = **2.5 fA per cell**. This counts every path together: subthreshold, junction, GIDL and capacitor dielectric.
- **At 105 °C (the Tj cap):** JEDEC halves its window above 85 °C, so 10× JEDEC means 320 ms and **≤5 fA**.
- **Commodity reference:** commodity DRAM loses 39.2% of retention time per +10 °C in the common case, and 46.5% in the worst case ([Liu et al., ISCA 2013](https://www.pdl.cmu.edu/ftp/NVM/dram-retention_isca13.pdf)). From 45 °C to 85 °C that is 0.608⁴ ≈ **7.3× shorter** retention. Holding 10× at 85 °C therefore means cell leakage about 10× below commodity at the same temperature.

## 3. The two candidate access devices
| Access device (both are "06E low-leak devices") | Leakage at 85 °C (model) | Meets 2.5 fA? | What is unproven |
|---|---|---|---|
| **A. 06E silicon logic FET**, width 0.02 µm | Vgs = 0: 75 pA/µm × 0.02 µm = **1.5 pA** (600× over). With a −0.3 V negative wordline at SS 53.3 mV/dec (ELECTRICAL.md): ÷ 4.2 × 10⁵ → **3.6 fA**. Adding the decided buried-layer reverse bias (+100 mV Vt): ÷ 75 → **~0.05 fA** subthreshold | Subthreshold only | GIDL and junction leakage at the storage node are not in the repo. A negative wordline **raises** GIDL. The hot tail cannot be confirmed. |
| **B. 06E IGZO FET** (vertical, OCTRAM-style 1T1C) | Kioxia OCTRAM: **< 1 aA per cell** OFF and **> 15 µA per cell** ON ([Kioxia, Dec 2024](https://www.kioxia.com/en-jp/about/news/2024/20241210-1.html); temperature not stated). Allowing a 100× rise from room temperature to 85 °C: **~0.1 fA** | **Yes, 25× under budget** | The 85 °C OFF current is not published. IGZO PBTI over 30 years (06E RELIABILITY.md already sets the in-poor ≤17% In channel). Capacitor dielectric leakage becomes the limit. |

- **Retention with device B (model):** 8 fF × 0.2 V ÷ 0.1 fA ≈ **1.6 × 10⁴ s at 85 °C**. That is about **25,000×** the 640 ms target. The 10× margin then rests only on capacitor dielectric leakage staying ≤ 0.25 fA at 85 °C, which is unverified.
- **Timing with device B:** 15 µA charges 8 fF × 1 V in about 0.5 ns, so a 14 ns tRCD class is not threatened. This is a model and is not checked against ZAM's array timing.
- **Fit with decisions:**
  - Device B keeps V1's "DRAM dies" and the decided 1T1C cell (round 7 §1). It fits DEC16.md §5's words "06E's low-leak devices".
  - It reuses the IGZO device that is already decided on 06E, and is BEOL-stackable, which fits a stacked die.
  - The Hammer Shield stays as decided by the coordinator. An IGZO access device has no silicon substrate, which may weaken trap-assisted disturb, but that is not claimed here.

## 4. M1. IGZO Access Cell (proposal for Francis)
Build the 06E-M cell transistor on 06E's IGZO device, OCTRAM-style: a vertical IGZO FET over the storage capacitor.
- **What it settles:** it closes the 85 °C question by design, with a large margin, rather than waiting on a measurement. The remaining gate becomes a capacitor-leakage measurement at 85–105 °C.
- **What it changes in the figures:** refresh shrinks to a guard-band term. Refresh at 10³ s, 16× under the modelled retention, is 0.969 mW/GB × 0.64/1,000 ≈ 0.6 µW/GB. On X9 that is under 0.05 mW after Z7. ZAM idle at 85 °C then becomes floor plus scrub:

| SKU | Round 7 §3 at 85 °C (stretch, needs the 10× margin) | **With M1 at 85 °C (stretch)** |
|---|---|---|
| C3 / C9 | 3.6 mW | **1.6 mW** |
| U3 | 5.5 mW | **1.6 mW** |
| U7 | 7.2 mW | **3.3 mW** |
| U9 | 8.8 mW | **5.0 mW** |
| X7 | 20.5 mW | **5.0 mW** |
| X9 | 22.3 mW | **6.9 mW** |

- **What it leaves alone:**
  - Z6 bins become redundant for retention but stay useful as a weak-cell screen.
  - The scrub period stays as decided.
  - Kache, the timings and the Hammer Shield are unchanged.
- **Cost:** none to performance (ON current is ample, on the model) and no area (vertical device over the capacitor). Energy improves.
- **Precedent:** Kioxia and Nanya OCTRAM (IEDM 2024), with an IGZO vertical cell transistor on top of a high-aspect-ratio capacitor. The 06E IGZO 2T0C retention citations are in DEC16.md §3.

## 5. Recommendation for the hub now
- Until Francis picks, the hub keeps round 7 §3 as the **85 °C worst-case line, marked conditional on the 06E-M 85 °C measurement**, and ≤45 °C (1.7–7.3 mW) as typical.
- If Francis takes M1, the 85 °C line becomes 1.6–6.9 mW, nearly flat with temperature.

## 6. Open questions for Francis
1. Which device is the 06E-M access transistor: the silicon logic FET with negative wordline and reverse bias (A), or the IGZO FET, OCTRAM-style (B, recommended)?
2. If A: the 85–105 °C measurement must include GIDL under negative-wordline hold. Until then, no 10× margin claim at 85 °C.
3. If B: the gate becomes the capacitor dielectric leakage at 85–105 °C (≤0.25 fA per cell for 10×), plus IGZO 30-year PBTI (already covered by RELIABILITY.md's in-poor channel).
4. Side note, not changed here: nodes/06E/DECISIONS.md line 53 and FRANCIS-DECISIONS.md "Disturb" still group "ZAM 06E-M" with the isolated-node gain cells. They are Francis's records, so they are left for him. SECURITY.md was corrected in this PR.

## Sources
- nodes/06E/DEC16.md §3 and §5; LOW-VOLTAGE-0.2V.md (post-lock); ELECTRICAL.md §3 and §7d; RELIABILITY.md; SECURITY.md.
- Liu et al., "An Experimental Study of Data Retention Behavior in Modern DRAM Devices", ISCA 2013: −39.2% (common) and −46.5% (worst) retention per +10 °C. [Read]
- Kioxia, "Kioxia Develops OCTRAM", Dec 10 2024: OFF < 1 aA per cell, ON > 15 µA per cell, InGaZnO vertical transistor on a capacitor. [Read; no temperature stated]
- Rounds 5–7 of this series.
