---
name: 04A round 3 proposals
description: Proposed 04A technologies from the content round (Dec 15 2026), awaiting Francis
---
# 04A round 3: proposed technologies (awaiting Francis)

Status: PROPOSED by coordinator request. Nothing here is decided. Items 1, 2, 4 and 5 were requested (item 3 of the original list, tier repair, was dropped by Francis); extras are E1 and E2.
Scope: documentation only. No page structure or section plans.

## V1 check
- V1 Eventide (Intel/Eventide/index.html and Technology/, GPU/, SKU/ pages) does not mention semimetal contacts, low-temperature 2D processing, tier repair, redundancy, or ageing and droop monitors. All five are new to V1.
- Overlap: item 11 "Backside signal routing" is already in TECH-ROSTER.md. Request 4 is therefore proposed as an extension of item 11, not a new item.

## 1. Semimetal contacts on 2D channels (proposed item 36)
- Mechanism: a bismuth semimetal contact on a monolayer semiconductor gives a zero Schottky barrier height, so charge injects without a barrier.
- Number: 123 ohm micrometres contact resistance for monolayer MoS2 (abstract, Shen et al. 2021). WSe2 value not stated in the paper.
- Fit: sets the contact of the 2D CFET n and p sheets. Antimony is studied only in DFT in that paper, so Bi is the base case.
- Based on: Shen et al., Nature 593, 211 (2021), "Ultralow contact resistance between semimetal and monolayer semiconductors".
- Open: the Intel 300 mm 2D contact flow (IEDM 2024 coverage) names no contact material and no resistance value.

## 2. Low-thermal-budget upper tiers (proposed item 37). AWAITING FRANCIS: trade-offs not yet ruled on.
- Mechanism: 2D channels grown at low temperature can sit above finished logic, so upper tiers do not disturb lower ones.
- Numbers: monolayer MoS2 grown below 300 C on 200 mm, electron mobility about 35.9 cm2/Vs, current variation below 0.5%, threshold shift below 20 mV (MIT, 2023).
- Limit: the MIT result is growth, not transfer. The transferred-channel case needs its own number, and the 450 C ceiling is a design limit, not a measured value.
- Fit: upper monolithic tiers on 04A, and Kache IGZO tiers (item 22).
- Based on: MIT Microsystems / RLE, "Low-thermal-budget synthesis of monolayer molybdenum disulfide for silicon back-end-of-line integration on a 200 mm platform" (2023).

## 3. Backside signal routing with backside power (extends item 11). AWAITING FRANCIS: trade-offs not yet ruled on.
- Mechanism: pins on both sides of a cell, so front and back routing run independently and need no transfer cells.
- Number: dual-sided routing cut a 32-bit RISC-V core's area by 6.8% and gave 5.9% EDP improvement (F3D, Peking University).
- Caveat: F3D is a Flip FET, not CFET. The number is a transfer estimate.
- Based on: Wu et al., "Flip FET to Flip 3D Integration (F3D)", arXiv 2411.00309.

## 4. Ageing and droop monitors guarding Frame-Time Lanes (proposed item 39)
- Mechanism: in-situ timing-error detectors on each lane's critical path. A rising error rate triggers a lane retime or a voltage step before a frame misses.
- Based on: Razor, timing-error detection and replay (Ernst et al., MICRO-36, 2003). Silicon odometers, in-situ aging sensors (Wang et al., IEEE Micro 2014, review; no numbers given).
- Fit: Frame-Time Lanes (item 33), which carry 5% of core cells. PowerVia (item 9) already cut worst droop about 10x on 18A.
- Open: monitor area and power are not estimated.

## 5. Extras (proposed; precedents not yet searched)
- E1. On-die deep-trench capacitance per tier, to cover the V8 HyperBOOST burst (about 2x base) without a droop. Precedent to verify.
- E2. Staggered tier wake-up, so the inrush of waking a tier does not hit one rail. Fits item 31 (per-tier gating). Precedent to verify.

## Sources
- Shen et al., Nature 593, 211 (2021).
- MIT RLE, 2023 (200 mm low-thermal-budget MoS2).
- Intel IEDM 2024 coverage (Tom's Hardware, 2D contacts 300 mm; 2D GAA 30 nm gate). No contact or temperature numbers stated.
- Wu et al., F3D, arXiv 2411.00309.
- Ernst et al., Razor, MICRO-36 (2003).
- Wang et al., Silicon odometers, IEEE Micro 34(6), 2014.
