# Round 168: AUD2(+XB5) second pass (speaker-protection DSP in Klangkerne)

> **Update (round 221):** Third pass: Cirrus Logic also claims only "more bass and output" with no number; +3-6 dB stays A. Rank 17 unchanged (round221/242).

Research only; everything here is proposed. Francis decides. AUD2 is rank 17 (value 1.90, confidence 0.95, status N). The B&O wH105 page (NewGen canon) already credits Klangkerne with "Driver-Aware DSP … thermal state and excursion of each driver in real time" for headphones. AUD2 brings that to the device's own speakers.
- First audit: r111 (round111/116). It grounded the item on TI's TAS2563 and Apple's host-side model (speakersafetyd), and made OS independence the headline.
- Numbers were re-checked across r8, r14 and r111.

## V1 check (first)
- r111's grep stands. The Klangkerne tile, hub, Sonoral and every SKU page have no hits for speaker protection, excursion, voice-coil, smart amp or amplifier.
- Klangkerne lists headphone drive and line out only.
- Not a re-proposal. The wH105 Driver-Aware DSP is the lineage.

## A/S numbers still open
| # | Number | Label after r111 | Status |
|---|---|---|---|
| 5 | Klangkerne DSP has headroom | A | Kept. TI runs the same model on a small on-chip amp DSP; V1 Sonoral/SoRT budgets are ~100× larger |
| 6 | I/V-sense Class-D amps, not smart amps | A (design) | Kept |
| new | **The user-facing benefit (how much louder or deeper)** | Never quantified | **Weakest: checked this round** |

## Weakest number: what protection buys
- TI's smart-amp overview (SLYP715) lists the benefit as protection that **"doubles SPL from small speakers"**. Continuous speaker modelling **"allows extending the bass"**.
- TI gives no dB figure. "Double" reads as +3 dB (double acoustic power) or +6 dB (double pressure). **Proposed quote: ~+3-6 dB peak loudness and extended bass at the same driver (A on the reading; G that the gain exists).**
- The mechanism is standard. Without a live excursion and thermal model, the tuning must assume worst-case content and temperature and cap the drive conservatively. With the model, the drive runs near the real limit and backs off only when the coil gets hot or the cone reaches its excursion limit (speakersafetyd: "reduce the power going to it until it cools down").
- **Impact check:** +3-6 dB from the same thin-laptop drivers is the difference users hear between "quiet" and "fills a room". It is also the B&O voicing headroom that the wH105 lineage promises. Impact 1.5 is kept as a fair rating for a small but very visible gain. Raising it would need listening data that doesn't exist here.
- **Trade-off up front:** running near the limit means a wrong speaker model can damage drivers. That is exactly Asahi's risk. So the model parameters (per-driver T/S parameters, coil thermal time constants) must be **factory-calibrated per SKU and signed by the PSM**, and the OS must not be able to override them. This is the hardware form of AUD2's OS-independence headline. Proposed rule, cheap to add.

## Verdict
- Confidence stays at 0.95, value at 1.90 and rank at 17. The benefit is now quoted as ~+3-6 dB and extended bass (G-existence / A-magnitude). A new rule requires PSM-signed per-SKU speaker models.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- TI SLYP715 smart-amp overview: https://ti.com/lit/pdf/SLYP715 (fetched; "doubles SPL from small speakers", "allows extending the bass"; no dB, no MIPS).
- TI SSZT848 "Don't Limit Your Audio" (Dec 2017): https://ti.com/document-viewer/lit/html/SSZT848 (fetched; body not captured).
- TAS2563, speakersafetyd README, B&O wH105 page (via r111).
