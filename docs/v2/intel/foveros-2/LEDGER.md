# FOveros 2.0: per-bit energy ledger (Dec 16, post-lock)

Status: proposed working ledger for the comb-fed coherent receiver (DECISIONS N5). Modulator line updated Dec 16 (see Modulator line and Correction). Numbers are fJ per bit. "Derived" means arithmetic on the stated inputs; "assumption" means not sourced. Nothing here is measured.

## Columns

- **32 G wide-slow lanes (A):** the column the earlier ledger (tile-tech C90) used. Kept for continuity.
- **200 G per wavelength (B):** the silicon-ring rate in P4.
- **512 G per wavelength (C):** the TFLN dual-polarisation rate in TECH-ROSTER row 10.

## 16-QAM comb-fed coherent receiver (primary format)

| Line | 32 G | 200 G | 512 G | Basis |
|---|---|---|---|---|
| Laser (QD comb 30%, 5.5 dB path, 16-QAM) | 0.9 | 0.9 | 0.9 | Derived: 0.4 × the PAM-8 coherent laser term (2.4). 16-QAM needs 4.25 dB less Eb/N0 than 8-PAM at BER 1e-3 (derived, AWGN formula, see below) |
| LO share from the shared comb | 1.0 | 1.0 | 1.0 | Coordinator estimate (Dec 16); not sourced |
| IQ modulator drive (junction only, BTO-on-silicon, 7 fF, 0.5 V, cool edge) | 0.3 | 0.3 | 0.3 | Derived: 2 arms × 1.25 × C·V²/4 ÷ 4 bits = 0.27 (see Modulator line below). Withdrawn 1.9 (see Correction) |
| Serialiser, deserialiser and clock | 0.7 | 2.4 | 5.5 | 32 G: 0.4 + 0.3. 112 G: 1.0 + 0.5 (C90). 200 G and 512 G are a linear extrapolation (assumption, beyond the two points) |
| Front end (receiverless line kept as placeholder) | 0.4 | 0.4 | 0.4 | Assumption. A coherent front end is not receiverless; this line is unverified |
| Ring trim | 0.06 | 0.01 | 0.004 | Derived from 1 µW per ring (R30 basis), 2 rings |
| **Total** | **3.4** | **5.0** | **8.1** | Sum of the lines |

Alternative for 512 G: split into four 128 G wide-slow lanes, holding the serialiser and clock at the 112 G point (1.5). Total about 4.1 (assumption).

## Comparison: PAM-8 coherent (earlier coordinator figure)

- 32 G total about 5.0 on the corrected modulator line (laser 2.4, LO 1.0, modulator about 0.3, serialiser and clock 0.7, front end 0.4, trim 0.06). Earlier 5.8 used the withdrawn PAM-8 modulator line (1.25).
- 16-QAM is lower at 32 G, mainly through the laser term (2.4 → 0.9).

## Required Eb/N0 at BER 1e-3 (derived, AWGN, Gray coding)

| Format | Eb/N0 (dB) |
|---|---|
| PAM-2 / QPSK | 6.8 |
| PAM-8 | 14.8 |
| 16-QAM | 10.5 |

16-QAM minus PAM-8 = −4.25 dB. Method: standard BER approximations for M-PAM and square M-QAM, solved numerically. Derived, not from a paper.

## Modulator line (demo value)

Model (coordinator, checked here): per bit = 2 arms × 1.25 × C·V²/4 ÷ 4 bits (16-QAM, 4 bits per symbol, two arms).

| Case | C | V | Temperature | Per bit |
|---|---|---|---|---|
| Demo (BTO, cool edge) | 7 fF | 0.5 V | cool edge | **0.3** (0.27) |
| Demo, smaller junction | 5 fF | 0.5 V | cool edge | 0.2 |
| BTO, hot edge (r assumed to halve) | 7 fF | 1.0 V | about 100 °C | 1.1 |
| TFLN fallback | 10 fF | 1.0 V | any | 1.6 |

Choices: 7 fF is the LSB junction capacitance of the read Z-shape array (6.6 fF). 0.5 V is the swing of the read 0.9 fJ/bit modulator. The demo value is junction-only: no driver amplifier and no electrical DAC (driverless segmented drive, PROPOSED item 13).

## Correction (Dec 16)

The earlier modulator line of 1.9 fJ/bit (and the 5.0 total built on it) assumed one transition per symbol per arm at PAM-8's energy, and did not divide by bits per symbol. The per-bit model above replaces it. The PAM-8 line (1.25, per bit) has the same issue: under the same model, one PAM-8 arm at 10 fF and 0.5 V is about 0.3 per bit, not 1.25.

## Sensitivities (what breaks first)

1. **Driver energy (largest gap).** The one measured silicon IQ 16-QAM result read (arXiv 2509.20584) reports 10 fJ/bit for modulation, which includes its driver. The demo value is junction only. A driverless segmented drive is therefore the whole claim. If the drive needs a CMOS driver at 200 G, the line is not 0.3.
2. **BTO at operating temperature.** BTO's Curie temperature is near 120 °C, and r falls as it approaches it. The hot-edge row (1.1) assumes r halves at 100 °C. That is an assumption; the r(T) curve was not read.
3. **Comb wall-plug at 90–100 °C.** Proposal PROPOSED item 11: if WPE falls from 30% to about 20% when hot, the laser term rises 1.5×, 32 G total +0.4.
4. **Serialiser and clock slope.** 512 G on one serialiser is about 8.1 with the demo modulator. A wide-slow split (four 128 G lanes) gives about 4.1.
5. **Front end.** The receiverless 0.4 line is a placeholder for a coherent front end. Unverified.

## Totals with the demo modulator (fJ/bit)

| Case | 32 G | 200 G | 512 G | 512 G split |
|---|---|---|---|---|
| Demo (cool edge, 0.3) | 3.4 | 5.0 | 8.1 | 4.1 |
| Hot BTO (1.1) | 4.2 | 5.8 | 8.9 | 4.9 |
| TFLN fallback (1.6) | 4.7 | 6.3 | 9.4 | 5.4 |
| With the measured silicon IQ modulation (10) | 13.1 | 14.7 | 17.8 | 13.8 |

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

## Modulator route precedents (Dec 16)

Read (abstract or key figures):
- Abel et al., Nature Materials 2019 (s41563-018-0208-0): BaTiO3 on silicon, Pockels r42 = 923 pm/V. Read: abstract. Curie temperature and r(T) not read.
- Timurdogan et al., Nature Communications 2014 (ncomms5008): athermal silicon microdisk modulator, 0.9 fJ/bit at 25 Gb/s, 0.5 Vpp, 250 pm/V vertical junction. Read: abstract and key figures.
- Z-shape segmented microring array, Nature Communications 2024 (s41467-024-45301-3): 1 Tb/s total (5 × 200 Gb/s), LSB junction ~6.6 fF, MSB ~13.2 fF, sub-10 fJ/bit. Read: abstract and capacitance figures.
- Comb-driven coherent transmitter (arXiv 2509.20584): 10 fJ/bit for modulation, including driver. Read: abstract.

Unread (title only):
- Co-design of a dual-path driver and segmented microring modulator (doi 10.3390/mi17030370).
- Stojanovic-group ring-resonator optical DAC, 40 Gb/s PAM-4 (Berkeley EECS-2017-23).
- BTO Curie temperature and r(T) near 100–120 °C (not yet searched).
- TFLN fallback at 1 V: the model value is 1.6; no TFLN IQ energy read.
