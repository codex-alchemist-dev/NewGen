# 349 · Full read of the 14A-E tech roster + ranks 31-40 summary (round 313)

## Why
r312 found roster item S4 ("10GbE on the I/O tile") that the r301 keyword sweep missed. So the whole roster (origin/v2-docs nodes/14A-E/tech-roster.md) was read line by line and every item mapped to research rows.

## Roster -> research rows
Status labels follow the roster's own section headings: "decided" (S, T sections) or "proposed" (P, inherited-kit and beyond-kit sections; note project memory records Francis approving the 14A-E docs on Dec 16).

| Roster item | Status | Research row | Effect |
|---|---|---|---|
| S1 Wi-Fi 8 on Killer S1 | decided | C9=W1 | dropped r296 |
| S2 TPM 2.0 v1.85 PQC; S3 CNSA 2.0 (PSM) | decided | C2 (PQC engine, merged into tile-tech P1 in r31) | already merged; not a live row |
| S4 10GbE on I/O | decided | A8 | impact 1.7->1.0 (r312) |
| S5 6G-ready RF front end (wording only) | decided | X6 (withdrawn r18) | none |
| S6 HDMI 2.2 | decided (V1) | DSP3 link side | none |
| T1 Doherty + DPD PA; T2 array-gain uplink | decided | none (R1/PH1 are idle, not transmit) | none |
| P8 224G/112G SerDes, 64G PHY (CXL 3.0, 56G Ethernet), 10G PHY | proposed/approved | A8, C4 | credited r301 |
| UCIe 1.1 48G (Klangkerne/PSM) | proposed/approved | P4 | already the basis |
| eUSB2 v2.0, SoundWire I3S (Klangkerne, GNA) | proposed/approved | AUD1, AUD2 | ports only; functions not covered |
| ADC on GNA "microphone and sensor sampling" | proposed | A2 (sensor I/O + batching front end) | partial: the converter is listed; batching, skin/hinge/free-fall inputs are not. No re-score |
| PLL, bandgap, ESD, OTP/eFuse, thick-oxide I/O | proposed | none | none |
| DDR5 MRDIMM Gen2, LPDDR5X | proposed | H2 (LPDDR6-PIM) | different standard; none |
| P-R1 integrated voltage regulation | proposed | A4+PW2 (upstream of kept per-island regulators) | already noted |
| Direct RF converter (18A ADG) | proposed | none | none |

## Ranks 31-40 freshness summary (r304-r313)
| Rank | Item | Result |
|---|---|---|
| 31 | XB1 | unchanged |
| 32 | PW3+PW4 | unchanged |
| 33 | B6=AUD3 | unchanged (Razer A2H precedent) |
| 34 | P3 | unchanged (AMD XDNA column partitions) |
| 35 | H1 | unchanged; refined to per-request row grain (RoMe counter-paper) |
| 36 | PW1 | unchanged |
| 37 | B4 | unchanged (not on roster) |
| 38 | PH1 | unchanged; LP-WUS link with R1 |
| 39 | R2 | unchanged; A8 correction found here |
| 40 | DSP3 | unchanged |

**Totals for the whole overnight freshness + kept sweep (r270-r313):** C9 dropped; PH1-Z re-framed; H1 refined; A8 re-scored twice (cost 4.0->2.0, impact 1.7->1.0); ST3 reach flagged for the coordinator; one possible Francis radio question (LP-WUS on the Killer S1). Top 10 unchanged throughout.
