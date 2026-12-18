# SoRT V2 round 10: the 8 KB Material LUT

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

**Status: size decided by Francis (Dec 18 2026, card: "8 KB, as V1 states"). The layout below is proposed.** This supersedes the "1 KB" reading in v1-conflicts #5, round 1 (S3), round 6, round 8 and pipeline-and-power.md P5.

## 1. Layout (proposed): 128 materials × 16 bands × 32 bits = 65,536 bits = 8 KB

| Field, per band | Bits | V1 |
|---|---|---|
| Absorption α | 12 | 16-bit, 8 bands |
| Transmission τ (S3) | 12 | none |
| Scattering s | 8 | one value per material |

- **Bands: 16 half-octave bands** (about 50 Hz to 16 kHz), twice V1's 8 octave bands. Scattering becomes per band.
- **128 entries**, twice V1's 64:

| Entries | Use |
|---|---|
| 86 | Library materials, foliage volume types (T8 σ) included |
| 32 | Title-custom slots (AcoustX; was 16 of 64) |
| 1 | Portal material (Horizon Tail, R1, R2) |
| 8 | Shared τ levels for mid-swing doors (D2) |
| 1 | Spare |

## 2. Cost

| | V1 (64 × 8 × 16 bit) | V2 8 KB |
|---|---|---|
| Bits per hit read | 128 | 512 (whole entry, all 16 bands) |
| Read energy per hit (0.02 pJ/bit small-array SRAM, estimate) | ~2.6 pJ | **~10 pJ** |
| Copies per die | one per cluster | **9**, one per 4 lanes (a lane fetches a material once per hit, about 1 visit in 30, so a 4-way share never stalls) |
| Area per die (04A bitcell 0.0075 µm², ×2.5 small-array periphery) | — | **~0.0012 mm² per copy, ~0.011 mm² for 9** |

**Energy.** At V1's reference scene (6,144 paths × 3 hits per block): +0.05 mW per die. At full rate (~800k paths per block): ~+9 mW. The IR Assembler accumulates 16 bands instead of 8: ~20–60 pJ per surviving path instead of 10–30, ~12 mW at full rate instead of ~6–8 mW. Both stay inside V1's 136 mW non-traversal share. The traversal efficiency figures (195× Kache tiers, 135× Atom) are node-fetch and box-test energy only, so they do not change.

## 3. Interfaces

- **Klangkerne:** the IR now carries 16 band gains per tap. Klangkerne folds adjacent pairs to 8 bands where its FDN stays 8-band (free: one add per pair), or uses all 16.
- **AcoustX / Sonoral:** 128 material slots, 32 of them title-custom.
- **`.ablx`:** the material index per primitive grows from 6 to 7 bits.
