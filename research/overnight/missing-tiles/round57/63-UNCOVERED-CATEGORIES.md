# Round 57: categories the night hadn't covered

Research only, not V2. Everything is **proposed**; Francis decides. Script: `uncovered.py` / `.out` ((A) = assumption).
Before proposing anything, I grepped V1 (tile-tech/v1-text, v1-cpu-gpu-sku/verbatim), v2-docs (read-only), tile-tech and v1-hub-tiles.

| Candidate | What's already there | Verdict |
|---|---|---|
| **Acoustic echo cancellation (AEC)** for calls | V1 GNA: "noise suppression, speaker ID, and wake-word detection". There's no echo cancellation anywhere in V1, V2 or the other folders. Mine: AUD1 is the capture path (beamform → GNA → ambisonic). | **Real gap. Folded into AUD1 as an extension, not a new item.** |
| Precise time (IEEE 1588 PTP / TSN) | Tile-tech B3 already puts PTP timestamps on every camera frame for genlock. DBG1 has the global FOveros timestamp. | **Low value for consumers.** Folded into A8 as a Xeon feature. |
| Accessibility hardware | LE Audio / Auracast already covered (round 14); captions and readers are software on V1's NPUs | nothing new |
| USB4 / Thunderbolt | V1 has TB6 on the I/O tile | covered |

## AEC as part of AUD1
- **Why it needs hardware.** AEC must subtract what the speakers play from what the mics hear. Laptops and phones with Klangkerne's multi-speaker Sonoral/Atmos rendering need **multichannel AEC**: one adaptive filter per mic × speaker feed.
- **What to add.** A hardware **reference tap**: Klangkerne copies each speaker feed, sample-aligned, into the AUD1 capture path. Without it, the CPU copies the render stream back, so an LPE core can't sleep during calls (V1 Darkmont minimum 0.18 W).
- **Cost (A, 2 pJ/MAC).** Phone 3 mics × 2 speakers ≈ 0.4 mW. 594H 4 × 4 ≈ 2.4 mW. X9 4 × 6 ≈ 3.6 mW. That is small against a call's ~7-8 W laptop day load (round 20). It is also far below the 0.18 W an awake LPE core costs.
- **Where it runs.** On GNA, which already runs V1's noise suppression, or on the beamform block AUD1 already has. No new tile.
- **Status.** AUD1 stays N, now "+ multichannel AEC with a Klangkerne reference tap".

## PTP / TSN
- **Hardware timestamps aren't needed for genlock.** At 120 fps, even software PTP (~10 µs, A) is a 0.12 % frame-sync error, and 0.5 of a sample at 48 kHz. B3's genlock is already fine.
- **Where they do matter: Xeon workstations** on AES67/ST 2110 studio networks and 5G fronthaul, which need ~1 µs or better and hardware timestamps (~50 ns typical, A).
- **Status.** Added to A8 as "IEEE 1588 hardware timestamping, disciplining DBG1's FOveros timestamp" for Xeon. A8 stays E.

## Net effect
- No new rows. Two extensions:
  - AUD1 gains multichannel AEC with a Klangkerne reference tap (~0.4-3.6 mW).
  - A8 gains hardware PTP for Xeon.
- Accessibility and USB4/TB are already covered.

> **Update (round 98):** AEC cost restated on one basis (16 kHz, 256 ms tail): phone 0.03-1.6 mW, 594H 0.08-4.2 mW, X9 0.12-6.3 mW (frequency-domain to time-domain). Multichannel AEC also needs decorrelation of correlated speaker feeds (non-uniqueness problem); time-varying all-pass or train-then-freeze is proposed. See round98/103-AUD1-ASSUMPTION-AUDIT.md.
