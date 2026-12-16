# FOveros 2.0: operating range (Dec 16)

Status: operating range set by Francis (card, Dec 16 20:42 PH, refined 12:43 UTC, relayed by the coordinator), for all four nodes, FOveros 2.0 included. Logged as DECISIONS N9. This file records what the photonic layer needs to meet that range. Items marked OPEN are not verified.

## Stated range (refined)

- Self-heating limit: Tj ≤ 105 °C, enforced by HWTD thermal control. This is what the chip mitigates to when it generates its own heat.
- External environment: the junction can be driven across −55 °C to 125 °C by ambient conditions (space-grade cold end; auto and space hot end). The photonics must work across that full span.
- Grade: auto.

## Earlier stated range (superseded by the refinement above)

- Junction range: −40 °C to 125 °C (auto grade), from the 20:42 PH card.
- The docs elsewhere still say the photonics run 0 to 105 °C (FOVEROS-2-V2.md, TECH-ROSTER row 9, and the Lightmatter M1000 thermal range). Those lines predate this card and are NOT yet updated. Editing them is open, pending the coordinator's call. The 105 °C figure is M1000's stated range with feedback (Lightmatter deck, slide 16), which is a vendor spec, not a limit on this design.

## 1. Ring modulators: BTO and the Curie point (OPEN)

- Risk: bulk BaTiO₃ loses its ferroelectric phase, and with it the Pockels effect, near its Curie point. The ledger records that point as near 120 °C (LEDGER.md, sensitivity 2). That is an assumption; the Curie figure has not been read from a source.
- Route: strained thin-film BTO. Strain raises the Curie point well above the bulk value. Precedent: Choi et al., "Enhancement of ferroelectricity in strained BaTiO₃ thin films", Science 2004 (DOI 10.1126/science.1103218). Title and bibliographic record only, read as titles; the Curie shift is NOT verified here.
- What the docs need to say: the design runs at 125 °C only if the strained film keeps its Pockels coefficient at that temperature. Until a source gives r(T) and Tc for the strained film, this is OPEN.
- Current demo modulator line (0.55 fJ/bit) is for the cool edge. At 125 °C, r is unknown, so the 0.55 point cannot be claimed in this range.

## 2. Comb laser (partly read)

- Read (abstract, arXiv 2506.02402): QD comb operates to 140 °C and is stable at 85 °C (LEDGER.md, comb stress point). That is above 125 °C junction, so the comb is inside the range on the read figure, subject to wall-plug efficiency falling with temperature.
- Wall-plug at high temperature is OPEN: the ledger's 30% WPE is a 25 °C figure, and the hot-comb case (1.5× laser term at about 20% WPE) is in LEDGER sensitivity 3.
- Press headline (not read as a paper): a 1.3 µm QD laser emitting above 200 °C (Cardiff / Fujitsu, 2011). Headline only; the paper's figures are not read.
- The cooled photonic edge (DECISIONS N6) limits the comb's own temperature in normal use. The −40 to 125 °C range is the outer bound, not the cooled-edge operating point.

## 3. Athermal rings and Sb₂Se₃ trim

- Athermal rings (no heater power) keep their resonance over the range only if the athermal design holds across it. The TiO₂-clad athermal precedent (Columbia, 2013) is abstract-checked only (DECISIONS N4).
- Uncompensated silicon ring drift is about 0.09 nm/K (PROPOSED-TECHNOLOGIES item 9, derived).  The athermal design must cut that by a large factor, and the NV trim must cover the residual. The residual is OPEN.
- Sb₂Se₃ crystallisation: about 460 K, about 187 °C, as recorded in the earlier read of Nature Communications 2024 (s41467-024-47206-7). That is above 125 °C, so the trim states should not crystallise in range. Retention near 125 °C is unread (LEDGER and DECISIONS N4 note the retention is open). OPEN.
- Cold (−55 °C): the trim is written electrically, and the Sb₂Se₃ states are not expected to change with cold. Whether the trim range covers −55 °C depends on the residual drift above. Across −55 to 125 °C the span is 180 K, so the uncompensated silicon drift is about 0.09 × 180 ≈ 16 nm (derived). The trim range at −55 °C is NOT confirmed.

## Open items

1. BTO Curie point and r(T) for strained thin film at 125 °C (Choi 2004 needs a full read).
2. QD comb wall-plug at 110–125 °C (the 140 °C operation is read as an abstract figure only).
3. Athermal residual across −55 to 125 °C and the trim range needed (derived about 16 nm uncompensated, athermal reduction not quantified).
4. Sb₂Se₃ retention near 125 °C.
5. Updating the 0 to 105 °C lines in FOVEROS-2-V2.md and TECH-ROSTER row 9 to the new range (not done here; the coordinator's call).
