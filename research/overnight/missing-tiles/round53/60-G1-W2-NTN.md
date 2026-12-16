# Round 53: G1 GNSS with tile-tech W2 Sky Link (NTN) on the phone day

Research only, not V2. Everything is **proposed**; Francis decides. Script: `ntn_day.py` / `.out`. W2 is tile-tech's item (dossier 17-18: "3GPP NTN in the S1's 5G modem"); this round only sizes how G1 feeds it.

## Real-world anchors (G)
- **Measured NB-IoT NTN over GEO** ([arXiv 2609.06280](https://arxiv.org/pdf/2609.06280)):
  - Skylo end-to-end ~9 s median for messages under 32 B.
  - 10-packet traces use 0.0101-0.0262 Wh, which is ~3.6-9.4 J per packet including access (my division).
  - Power model: 1,679 mW uplink transmit, 259.4 mW active, 59.8 mW deep PSM sleep.
  - Energy split: MSG3 retransmissions ~56 %, NAS signalling ~28 %, the data itself ~5 %.
- **GSMA NB-NTN device guidelines** ([GSMA, Nov 2026](https://www.gsma.com/solutions-and-impact/technologies/internet-of-things/wp-content/uploads/2026/11/Implementation-Guidelines-for-NB-NTN-3GPP-Devices-whitepaper.pdf)):
  - Power Class 3 (23 dBm).
  - SIB19/SIB31 carry ephemeris, common timing advance and validity.
  - The UE uses "the GNSS location of the UE" to find its next satellite.
  - Rel-19 lists "Reduced GNSS dependence".

## Who owns what
- **G1 (mine):** the UE's position and time. A2 batches the fixes (round 43), so one is always hot when NTN starts.
- **W2 (tile-tech):** the NTN modem in Killer S1. It computes timing-advance and Doppler pre-compensation from the broadcast ephemeris plus G1's position.
- **The split is clean.** G1 never does the pre-compensation maths, and W2 never runs its own GNSS. This settles round 31's "G1 is W2's prerequisite" into a defined interface: position + time + fix age.

## Cost on the phone typical day (18.5 Wh)
| Case | Energy | Share of the pack |
|---|---|---|
| One NTN text | 4-9 J | ~0.01 % |
| Ten texts | 36-94 J | 0.05-0.14 % |
| Short session: 20 texts + 10 min attached | 228-344 J | 0.34-0.52 % |
| Waiting attached for 1 h, nothing sent | 934 J | **1.4 % per hour** |
| GNSS fix per text | hot 0.015 J (≤0.4 %); cold 0.9 J (10-25 % of a text) | (A) |

## Findings
1. **Texts are cheap; waiting is not.** Sending is ~0.01 % of the pack per text, but sitting attached costs ~1.4 % an hour. Even the module's deep sleep (59.8 mW) is ~6× PH1's whole ~10 mW standby budget. So W2 should attach only on demand: when the user opens satellite messaging, or when the HWTD sees no Wi-Fi or cell for a set time. It should never stay attached in the background. That is a rule for W2's owner (S).
2. **A hot fix makes GNSS nearly free.** With A2's batched fixes, GNSS adds ≤0.4 % to a text. A cold fix adds 10-25 %, which is the case for keeping a fix warm (round 43: 1.5 mW while navigating, near zero otherwise).
3. **G1 may cut NTN's biggest cost (S).** MSG3 retransmissions are ~56 % of the measured energy. A fresh, precise position and time sharpen W2's timing-advance pre-compensation, which is the step MSG3 depends on. If that removed half the retransmissions, energy per text would fall ~28 %. That figure is unmeasured (S); it would need a W2 link simulation.
4. **Caveat: these are GEO measurements.** LEO NTN has shorter paths but more Doppler and handovers, so the per-text energy may differ. The ordering (waiting ≫ sending ≫ GNSS) should still hold.

## Net effect
- No status changes. G1 and W2 now have a defined interface (position, time, fix age).
- One rule proposed for W2: attach on demand only.
- One speculative upside: a fresh G1 fix could cut MSG3 retransmissions.
