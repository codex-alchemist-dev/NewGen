# Round 98: AUD1 assumption audit

Proposed research, not decided. Francis decides. G = grounded, A = assumption, S = speculative.

AUD1 (round 8; extended in round 57) is a named capture path: 4-mic beamform → GNA wind/voice NN → first-order ambisonic encode, plus multichannel AEC fed by a Klangkerne hardware reference tap. No new tile.

**Re-proposal check:**
- V1 has GNA noise suppression, speaker ID and wake word, an LPNPU always-on mic array, and Sonoral ambisonic encode for rendering only.
- There is no AEC in V1, V2 or the other folders (round 57).
- Tile-tech R18-1 (VAD-gated mic array) is a power policy for the same mics. It complements AUD1 and doesn't duplicate it. No re-proposal.

| # | Assumption | Label | Check | Changes the verdict? |
|---|---|---|---|---|
| 1 | AEC needs the final speaker output as a reference | **G** | Microsoft hardware-offload docs: the hardware engine must return the final output as a loopback stream, "especially critical for... Acoustic Echo Cancellation". Windows already requires a loopback pin from offloaded audio | No. **This grounds the reference tap**: AUD1 makes that loopback a sample-aligned hardware tap, so no CPU core wakes to copy it |
| 2 | Multichannel AEC is one adaptive filter per mic × speaker | G | Standard (US 9,554,210 background) | No |
| 3 | **Correlated speaker feeds can be cancelled** | **G, missing from round 57** | Multichannel AEC has a "non-uniqueness" problem: with correlated speaker feeds "it is impossible to recover h1 and h2". Standard fixes are decorrelation (Benesty non-linear distortion, time-varying all-pass filters, per-channel delays or noise), or train-then-freeze per channel (US 9,554,210) | **Adds a requirement, not a blocker.** Sonoral/Atmos object rendering makes the feeds partly correlated. Proposed: time-varying all-pass decorrelation in Klangkerne during calls (inaudible at small phase depth, A), falling back to train-then-freeze. Avoid Benesty non-linear distortion on B&O-grade speakers |
| 4 | Cost: 2 pJ/MAC; round 57 quoted 0.4 / 2.4 / 3.6 mW | A; **round 57 used inconsistent per-pair rates** (~33 vs ~75 MMAC/s) | aec_cost.py, at 16 kHz with a 256 ms tail: partitioned frequency-domain filter ~2.5 MMAC/s per pair, time-domain NLMS ~131 | No. Consistent range: phone 0.03-1.6 mW, 594H 0.08-4.2 mW, X9 0.12-6.3 mW. That is still ≪ the 0.18 W an awake LPE core costs |
| 5 | Beamform 4 mics ~49 MMAC/s, ~0.1 mW (r8) | A | Same 2 pJ/MAC basis | No |
| 6 | GNA 45 mW active runs the wind/voice NN (r8) | G (V1 figure) | V1 GNA page | No |
| 7 | Reference tap bandwidth | A | 6 feeds × 48 kHz × 32 bit ≈ 9 Mb/s, trivial on Klangkerne's existing links | No |

## Verdict
AUD1 holds. The reference tap is grounded by Windows' own loopback requirement. One missing requirement is added: **decorrelation for correlated speaker feeds** (time-varying all-pass or train-then-freeze). Round 57's cost figures are restated as a consistent range, and the verdict does not change. **Confidence stays 0.9; no re-rank.**

## Edits
- Update note on round57/63. SOURCES entry. Appendix and README.
