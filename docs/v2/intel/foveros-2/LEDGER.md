# FOveros 2.0: per-bit energy ledger (Dec 16, post-lock)

Status: proposed working ledger for the comb-fed coherent receiver (DECISIONS N5). Numbers are fJ per bit. "Derived" means arithmetic on the stated inputs; "assumption" means not sourced. Nothing here is measured.

## Columns

- **32 G wide-slow lanes (A):** the column the earlier ledger (tile-tech C90) used. Kept for continuity.
- **200 G per wavelength (B):** the silicon-ring rate in P4.
- **512 G per wavelength (C):** the TFLN dual-polarisation rate in TECH-ROSTER row 10.

## 16-QAM comb-fed coherent receiver (primary format)

| Line | 32 G | 200 G | 512 G | Basis |
|---|---|---|---|---|
| Laser (QD comb 30%, 5.5 dB path, 16-QAM) | 0.9 | 0.9 | 0.9 | Derived: 0.4 × the PAM-8 coherent laser term (2.4). 16-QAM needs 4.25 dB less Eb/N0 than 8-PAM at BER 1e-3 (derived, AWGN formula, see below) |
| LO share from the shared comb | 1.0 | 1.0 | 1.0 | Coordinator estimate (Dec 16); not sourced |
| IQ modulator drive (two arms) | 1.9 | 1.9 | 1.9 | Derived: 1.25 (PAM-8, one arm) × 1.5, from two arms at 1/4 baud per bit vs one arm at 1/3 baud per bit, equal per-arm symbol drive (assumption) |
| Serialiser, deserialiser and clock | 0.7 | 2.4 | 5.5 | 32 G: 0.4 + 0.3. 112 G: 1.0 + 0.5 (C90). 200 G and 512 G are a linear extrapolation (assumption, beyond the two points) |
| Front end (receiverless line kept as placeholder) | 0.4 | 0.4 | 0.4 | Assumption. A coherent front end is not receiverless; this line is unverified |
| Ring trim | 0.06 | 0.01 | 0.004 | Derived from 1 µW per ring (R30 basis), 2 rings |
| **Total** | **5.0** | **6.6** | **9.7** | Sum of the lines |

Alternative for 512 G: split into four 128 G wide-slow lanes, holding the serialiser and clock at the 112 G point (1.5). Total about 5.7 (assumption).

## Comparison: PAM-8 coherent (earlier coordinator figure)

- 32 G total about 5.8: laser 2.4, LO 1.0, modulator 1.25, serialiser and clock 0.7, front end 0.4, trim 0.06.
- 16-QAM is lower by about 0.8 at 32 G. The laser term falls by 1.5; the modulator rises by 0.65.

## Required Eb/N0 at BER 1e-3 (derived, AWGN, Gray coding)

| Format | Eb/N0 (dB) |
|---|---|
| PAM-2 / QPSK | 6.8 |
| PAM-8 | 14.8 |
| 16-QAM | 10.5 |

16-QAM minus PAM-8 = −4.25 dB. Method: standard BER approximations for M-PAM and square M-QAM, solved numerically. Derived, not from a paper.

## Sensitivities (what breaks first)

1. **Silicon IQ modulation energy.** The only silicon IQ 16-QAM result read (arXiv 2509.20584) reports 10 fJ/bit for modulation alone. If that holds, the 32 G total becomes 5.0 − 1.9 + 10 ≈ 13.1, and 512 G becomes about 17.8. The 1.9 line is a model, not a measurement. TFLN is the lower-energy option if its driver figure holds (PAM-8 precedent at 0.69 fJ/bit, arXiv 2411.15037 via a summary page; not 16-QAM).
2. **Comb wall-plug at 90–100 °C.** Proposal (PROPOSED-TECHNOLOGIES item 11): a comb on the cool edge. If WPE falls from 30% to about 20% when hot, the laser term rises 1.5×: 32 G total 5.0 → about 5.4.
3. **Serialiser and clock slope.** 512 G on one serialiser is about 9.7, close to 10. A wide-slow split is needed to keep margin.
4. **Front end.** The receiverless 0.4 line is a placeholder. Coherent detection needs balanced detection and an LO; its energy is not in the sources read.

## Fabric count (derived)

16-QAM at the same baud carries 4/3 the bits of PAM-8 per wavelength. For 1 Pbps on 16 wavelengths, fibres fall from about 312 (200 G, P4) to about 234 (derived, same baud). Rate per wavelength is the binding figure, so this needs the baud to be checked.

## Precedents for this ledger (read or unread)

Read (abstract or summary):
- arXiv 2509.20584, comb-driven coherent optical transmitter (Si/SiN, O-band): 400 Gb/s per polarisation, 16-QAM, 120 GBd; 10 fJ/bit for modulation; 4 Tb/s/mm; six 100 GHz QD-comb channels, 1.08 Tb/s over 5 km. Read: abstract.
- arXiv 2611.19254, coherent-lite on-chip interconnect with self-homodyne detection; LO co-transmitted in one silicon waveguide. Read: abstract (LO from a shared waveguide, not a comb; the same principle).
- Sci. Rep. 2024 QD comb (PMC10879486): 30% peak ex-facet conversion at 25 °C and 200 mA; 89 lines; 75% coupling to PM fibre. Read: abstract. No data above room temperature.
- arXiv 2411.15037, dual-band TFLN modulator: 390 Gb/s PAM-8 at 0.69 fJ/bit. Read: summary page only (pith.science), not the paper.

Unread (title or snippet only):
- Nature Communications 2024 s41467-024-51682-2: 12.1 Tb/s O-band coherent data-centre interconnect with QD-MLL combs.
- Nature Communications 2020 s41467-020-17806-0: high-performance coherent IQ modulators on TFLN.
- arXiv 2312.16746: photonic-crystal-cavity IQ modulators in TFLN.
- Silicon-organic hybrid IQ modulator, 16-QAM at 112 Gb/s (ResearchGate title).
- KIT, coherent modulation up to 100 GBd 16-QAM.
- IEEE 10852313: dual-polarisation optical Costas loop, DSP-free homodyne short reach.
- Self-homodyne intra-datacenter system (ResearchGate title).

Not found: a silicon microring IQ 16-QAM result with a read energy figure other than 2509.20584.
