# Round 30: ring-resonator trim power (proposed, research only; not V2)

Follows R29. After the QD comb (~6.6 fJ/bit) and ~1 fJ/bit ring drive, ring trim gets ~2.4 fJ/bit of the decided 10 fJ/bit. That is <=~134 uW per ring at 2 rings per wavelength (modulator + drop) and 112 Gbps.

## Result (C88, sims/round30_ring_trim.*)
Tuning efficiencies are typical literature ranges (assumption): plain heater ~25 mW/FSR, undercut ~3 mW/FSR, 10 nm FSR.
- Plain heaters, 1 nm to correct: 2.5 mW/ring = 45 fJ/bit. Unleashed 143k rings = 357 W. (Contrast only: 4.5x the whole budget, which is why the decided EO rings need F1.)
- Undercut heaters, 1 nm: 0.3 mW/ring = 5.4 fJ/bit (43 W Unleashed). Still over.
- Athermal cladding + undercut heater for 0.2 nm residual: 60 uW/ring = 1.1 fJ/bit (8.6 W Unleashed, 0.1 W battery). Fits.
- Non-volatile trim (PCM such as Sb2S3/Sb2Se3, or ferroelectric) + athermal + electro-optic hold: ~1 uW leak/ring = 0.02 fJ/bit (0.14 W Unleashed). Fits with room.

## Sizing of existing F1 (athermal rings + NV trim; dossier 20). NOT a new item
- One-time non-volatile trim at test for fab offset (PCM; precedent: Sb2S3 trimming of SiN rings, PMC9592623; MIT Hu-group transparent PCM phase shifters).
- Athermal ring cladding to shrink thermal drift; any residual followed by capacitive electro-optic bias (near-zero static power), not heaters.
- Fits the dark-link mode: NV trim holds while lasers are dark, so links wake with no re-tuning. A heater-held ring must stay warm while dark or re-lock on wake.
- Requirement it exposes: the 10 fJ/bit fabric must not use thermal ring heaters as the main tuning. With heaters the fabric would cost ~45-55 fJ/bit.

Coverage: this is F1 (already top 10, dossier 20, C30/C40), re-sized against the R29 laser share. New fact: with the laser at ~6.6 fJ/bit, F1 is not optional. It is the only tuning option that leaves the decided 10 fJ/bit intact at every rung (heaters: 45 fJ/bit; undercut: 5.4). F1's own figure (0.2 fJ/bit) and this round's (0.02-1.1) agree.
