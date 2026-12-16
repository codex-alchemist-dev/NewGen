# Round 35: Killer S1 + PSM speculation loop against physical limits (proposed, research only; not V2)

V1 read first (Tile/KillerS1, Tile/PSM). Killer S1 V1 power: "~800–1200 mW (full 8×8 MIMO, dual chip)", "~120 mW (low-latency mode)", idle <50 mW, 11.5 Gbps combined, "+6 dB diversity" from 2× S1. Earlier items W1-W4 and P1-P5 (dossier 17-18) are not re-proposed.

## Killer S1: the limit is the transmit PA (C93, sims/round35_killer.*)
Assumptions: 17 dBm per chain (typical laptop), PA 8% at 4K-QAM back-off, 60 mW per RX chain + ADC, ~0.15 W baseband/MAC.
- ADC is not the limit: 11 ENOB at 640 MS/s, I+Q, 10 fJ/step = 26 mW per chain.
- Download (RX-heavy): ~1.27 W, at V1's 1.2 W edge. RX dominates (0.62 W).
- 5 Gbps upload (V1 claims upload acceleration): 3.4 W with a plain PA at 17 dBm on 8 chains. **V1's 0.8-1.2 W at full 8×8 is reached by spending the array gain on power.**
- With uplink beamforming across 8 chains (~9 dB array gain, so -9 dB per chain at the same link): 0.80 W. Adding a back-off-efficient PA (Doherty + digital predistortion, 25%): 0.55 W.
- Energy at 1.2 W / 11.5 Gbps = 104 pJ/bit.

### Items (proposed; each with what must come true)
**R35-1 · Array-gain power mode.** V1 uses 2× S1 for "+6 dB diversity" (range/robustness). The addition: when the link has margin, the HWTD/Killer engine spends the 8-chain array gain on lower per-chain TX power instead of range. Must come true: coherent uplink beamforming across two separate S1 tiles: shared reference clock and per-chain phase calibration across chips (precedent: phased-array calibration; cross-chip is the speculative part).
**R35-2 · Back-off-efficient PA.** Doherty/outphasing PA + DPD in the S1 front end so 4K-QAM back-off doesn't cost 90%+ of PA power. Grounded in base-station practice; integrating it in a 14A-E client FEM at 6 GHz/320 MHz is the speculative part.
**R35-3 · RX chain shedding.** Drop RX chains when SNR allows (802.11 SM power save is standard, so this is a policy, not hardware): download power moves from ~1.27 W toward ~0.6 W at 4 chains.

## PSM: checks against limits (no new hardware items)
- P1 quantum-safe EGP: ML-DSA-87 signature 4.6 KB, public key 2.6 KB (FIPS 204). Only a key hash needs fuses. HW verify ~0.1 ms (assumption), so a ~40-image tile firmware chain adds ~4 ms of verify plus ~20 ms of SHA-3 hashing over ~200 MB at ~10 GB/s. Boot impact is negligible. Holds.
- Per-app attestation (V1 EGP) with a HW ML-DSA signer at ~50 us is ~20k attestations/s. Holds.
- P4 PUF keys: SRAM PUFs need helper data + ECC for ~10-15% raw bit-flip over temperature; ~1-2 kbit of SRAM per 256-bit key. Holds, tiny area.
- Physical-attack limit: power-analysis countermeasures (masking) cost ~2-3x crypto-core area. On 14A-E, crypto cores are <0.5 mm², so this is cheap. Must come true: masked ML-KEM/ML-DSA cores (published, still maturing).
