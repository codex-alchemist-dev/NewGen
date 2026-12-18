# FOveros 2.0: per-bit energy ledger (Dec 16, post-lock)

Status: proposed working ledger for the comb-fed coherent receiver (DECISIONS N5). Modulator line updated Dec 16 to the demo value of 0.55 fJ/bit, drive chain included (see Modulator line and Correction). Dec 18: the modulator route behind the 0.55 demo line (PROPOSED items 12–14) is REJECTED, not Francis's pick; the 0.55 line and the totals built on it have no accepted route (on Francis's list, DECISIONS). Numbers are fJ per bit. "Derived" means arithmetic on the stated inputs; "assumption" means not sourced. Nothing here is measured.

## Columns

- **32 G wide-slow lanes (A):** the column the earlier ledger (tile-tech C90) used. Kept for continuity.
- **200 G per wavelength (B):** the silicon-ring rate in P4.
- **512 G per wavelength (C):** the TFLN dual-polarisation rate in TECH-ROSTER row 10.

## 16-QAM comb-fed coherent receiver (primary format)

| Line | 32 G | 200 G | 512 G | Basis |
|---|---|---|---|---|
| Laser, all-in (variable 0.9 + comb fixed overhead) | 1.7 | 1.7 | 1.7 | Variable 0.9: 0.4 × the PAM-8 coherent laser term (2.4), QD comb 30%, 5.5 dB path, 16-QAM (see below). Fixed overhead 0.8 = 2 combs × 0.4 W (paper 1.31 W less about 0.9 W of light) ÷ 1 Pbps. Assumes uncooled comb, full fan-out (see Laser fan-out) |
| LO share from the shared comb | 1.0 | 1.0 | 1.0 | Coordinator estimate (Dec 16); not sourced |
| IQ modulator drive (driverless: last 04A logic stage and bond pad drive a BTO junction of 7 fF, 0.5 V, cool edge) | 0.55 | 0.55 | 0.55 | Derived: 0.27 junction-only × (8/7) for a 1 fF pad × 1.8 for 04A 2D-CFET parasitic overhead (coordinator figure, not re-read here) = 0.55. See Modulator line. Withdrawn 1.9 (see Correction) |
| Serialiser, deserialiser and clock | 0.7 | 2.4 | 5.5 | 32 G: 0.4 + 0.3. 112 G: 1.0 + 0.5 (C90). 200 G and 512 G are a linear extrapolation (assumption, beyond the two points) |
| Front end (receiverless line kept as placeholder) | 0.4 | 0.4 | 0.4 | Assumption. A coherent front end is not receiverless; this line is unverified |
| Ring trim | 0.06 | 0.01 | 0.004 | Derived from 1 µW per ring (R30 basis), 2 rings |
| **Total** | **4.9** | **6.5** | **9.7** | Sum of the lines, laser at 2.2 with the replaceable light tile (N7; was 1.7 before) |

Alternative for 512 G: split into four 128 G wide-slow lanes, holding the serialiser and clock at the 112 G point (1.5). Total about 5.2 (assumption).

## Laser fan-out and comb count (Dec 16, coordinator correction)

- Each comb line leaves at about 3.0 mW optical (270 mW usable light over 89 lines). Electrical-equivalent is that ÷ 0.3 WPE, about 10 mW.
- The 0.9 variable term is already electrical, so WPE is applied once: optical need per lane = 0.3 × 0.9 fJ × rate. At 512 G that is 0.14 mW; the line fans out to about 22 receivers (about 13 dB ideal split). At 200 G it is about 56 (about 17 dB); at 32 G about 350 (about 25 dB).
- Splitting is spatial reuse: each branch feeds its own modulator and carries independent data. Ideal split loss is power division only; excess loss and receiver sensitivity are not yet checked.
- Bits per comb at full fan-out is about 1 Pbps in every column (89 × 10 mW ÷ 0.9 fJ). So 1 Pbps needs at least 2 combs (margin for LO lines and loss).
- Fixed overhead per comb: 0.4 W (paper's 1.31 W less about 0.9 W of light, at its 3.3 Tb/s test load). Uncooled removes some TEC, so 0.4 W is a ceiling for the design point. Two combs: 0.8 fJ/bit. All-in laser 1.7 fJ/bit.
- Upper bracket: both combs run at full 1.3 W each (light included), 2.6 W ÷ 1 Pbps = 2.6 fJ/bit all-in. Not the design point.
- Sensitivity: at fan-out 4 per line (512 G), a comb carries about 0.18 Pbps, so 6 combs for 1 Pbps. All-in about 3.3 (0.9 light + 6 × 0.4 W overhead) to 7.8 fJ/bit (6 × 1.3 W, full power).
- Not checked: splitter excess loss (a 350-way tree at 32 G is about 25 dB before excess); receiver sensitivity; LO comb lines, which take part of the 89. Trim and LO-share lines are separate.

## Comparison: PAM-8 coherent (earlier coordinator figure)

- 32 G total about 5.0 on the corrected PAM-8 modulator line (about 0.3, laser 2.4, LO 1.0, serialiser and clock 0.7, front end 0.4, trim 0.06). Earlier 5.8 used the withdrawn PAM-8 modulator line (1.25).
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

| Case | C | V | Temperature | Per bit (junction only) | Per bit (with drive chain) |
|---|---|---|---|---|---|
| **Demo (BTO, cool edge)** | 7 fF | 0.5 V | cool edge | 0.27 | **0.55** |
| Demo, smaller junction (internal) | 5 fF | 0.5 V | cool edge | 0.2 | about 0.4 |
| BTO, hot edge (internal) | 7 fF | 1.0 V | about 100 °C | 1.1 | about 2.3 |
| TFLN fallback (internal) | 10 fF | 1.0 V | any | 1.6 | about 3.1 |

Drive chain: junction plus 1 fF bond pad, times 1.8 for 04A 2D-CFET parasitic overhead (coordinator figures; not re-read here). The hot-edge and TFLN rows are internal fallbacks only. The demo line is the cool-edge BTO operating point, which depends on PROPOSED item 11 (dock-cooled photonic edge).

Choices: 7 fF is the LSB junction capacitance of the read Z-shape array (6.6 fF). 0.5 V is the swing of the read 0.9 fJ/bit modulator. The demo value uses a driverless segmented drive (PROPOSED item 13): no driver amplifier and no electrical DAC; the last 04A logic stage drives the junction through the bond pad.

## Correction (Dec 16)

The earlier modulator line of 1.9 fJ/bit (and the 5.0 total built on it) assumed one transition per symbol per arm at PAM-8's energy, and did not divide by bits per symbol. The per-bit model above replaces it. The PAM-8 line (1.25, per bit) has the same issue: under the same model, one PAM-8 arm at 10 fF and 0.5 V is about 0.3 per bit, not 1.25.

## Sensitivities (what breaks first)

1. **Driver energy (largest gap).** The one measured silicon IQ 16-QAM result read (arXiv 2509.20584, abstract) reports 10 fJ/bit for modulation. The coordinator's reading is that this figure includes a conventional high-swing driver and an electrical DAC; I have not read the paper body to confirm that split. The demo line assumes the driverless segmented drive removes both. If a CMOS driver is needed at 200 G, the line is not 0.55.
2. **BTO at operating temperature.** BTO's Curie temperature is near 120 °C, and r falls as it approaches it. The demo spec is recorded at 0.5 V, which needs the photonic edge to run cool (PROPOSED item 11). The hot-edge row (about 2.3 with drive chain, internal) assumes r halves at 100 °C. That is an assumption; the r(T) curve was not read.
3. **Comb wall-plug at 90–100 °C.** Proposal PROPOSED item 11: if WPE falls from 30% to about 20% when hot, the laser term rises 1.5×, 32 G total +0.4.
4. **Serialiser and clock slope.** 512 G on one serialiser is about 9.2 with the all-in laser line. A wide-slow split (four 128 G lanes) gives about 5.2.
4a. **Comb overhead.** Fixed comb overhead is 0.8 fJ/bit at 2 combs (0.4 W each). At full 1.3 W per comb the all-in laser line rises to 2.6 and the 512 G total to about 10.1, just over 10. Fan-out and comb count drive this line; see Laser fan-out.
5. **Front end.** The receiverless 0.4 line is a placeholder for a coherent front end. Unverified.

## Path budget with replaceable light tile (Dec 16, post-lock, DECISIONS N7)

- A demountable gap between comb and fabric adds loss. Assumed 2.0 dB (assumption; no measured gap loss read). Path goes from 5.5 dB to 7.5 dB.
- Variable laser term scales with 10^(Δ/10) = 1.585: 0.9 → about 1.4.
- Fan-out per comb line falls by the same factor (512 G: about 22 → about 14). Bits per comb at full fan-out fall from about 1 Pbps to about 0.63 Pbps, so 2 combs still cover 1 Pbps with margin.
- Fixed overhead unchanged: 0.8 at 2 combs (0.4 W each). Third (standby) comb is unpowered and adds no light energy.
- All-in laser: about 2.2 (1.4 + 0.8), was 1.7.
- Ledger still closes: 512 G total 9.7 (was 9.2), under 10 with 0.3 margin. Upper bracket (both combs at full 1.3 W, light included) stays 2.6 total, so 512 G about 10.1.
- Gap loss is an assumption. Demountable-coupling precedent: patent titles only (unread).

## Reliability check (derived, Dec 16; coordinator topology and use-condition request)

- Topology: 2 active + 1 standby combs. The system fails when 2 of 3 fail, so P ≈ 3p² (p = single-comb failure probability over 30 years). The unpowered standby is assumed to fail at the same rate, which is conservative.
- Budget: FOveros 2.0 share 0.6 FIT, which is 0.016% over 30 years (262,800 h).
- Stress point (read, arXiv 2506.02402 abstract): MTTF 207 years at 85 °C and 8× threshold current, i.e. about 551 FIT.
- Use point (assumed): cooled edge at 55 °C and about 2.5× threshold. Acceleration factor = exp[(Ea/k)(1/T_use − 1/T_stress)] × (I_stress/I_use)^n. Ea 0.4 to 0.7 eV and n 1.5 to 2.0 are assumed QD-laser values, not read.

| Ea (eV) | n | Acceleration | Per comb (FIT) | p (30 yr) | Pair 3p² | Pair, FIT-equivalent |
|---|---|---|---|---|---|---|
| 0.40 | 1.5 | 18.7 | 29 | 7.7e-3 | 0.018% | 0.68 |
| 0.40 | 2.0 | 33.5 | 16 | 4.3e-3 | 0.0056% | 0.21 |
| 0.55 | 1.75 (central) | 39 | 14 | 3.7e-3 | 0.0041% | 0.16 |
| 0.55 | 2.0 | 52 | 11 | 2.8e-3 | 0.0023% | 0.09 |
| 0.70 | 2.0 | 81 | 7 | 1.8e-3 | 0.0009% | 0.04 |

Reading (derived):
- Per-comb FIT is about 7 to 29; central about 14. It is under 10 only in the upper corner of the assumed ranges (Ea about 0.55 with n 2.0, or Ea 0.7). So "well under 10" is not established from the read datapoint alone.
- The comb pair clears the 0.6 FIT share in every row except the 0.4 eV / n 1.5 corner (0.68). Central case uses about 0.16 of the 0.6, leaving about 0.44 for fibres, rings, trim and the light tile.
- The earlier 50 FIT pair figure (≈0.017%) was a pessimistic bound; the 2-of-3 topology is what the coordinator's note asked for.
- Not checked: the temperature and current exponents, the cooled-edge temperature, and the unpowered standby rate.

## Totals with the demo modulator (fJ/bit)

| Case | 32 G | 200 G | 512 G | 512 G split |
|---|---|---|---|---|
| **Demo (cool edge, 0.55), all-in laser 2.2 (light tile, N7)** | **4.9** | **6.5** | **9.7** | **5.7** |
| Hot BTO, internal (2.3), all-in laser 1.7 | 6.2 | 7.8 | 10.9 | 6.9 |
| TFLN fallback, internal (3.1), all-in laser 1.7 | 7.0 | 8.6 | 11.7 | 7.7 |
| If the measured silicon IQ modulation (10) applied, all-in laser 1.7 | 13.9 | 15.5 | 18.6 | 14.6 |

The hot-edge and TFLN rows are internal. Only the demo row goes into page-facing material.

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
