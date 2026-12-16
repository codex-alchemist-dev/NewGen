# Round 33: speculation loop on ranks 11-15

Research only, not V2. Everything is **proposed**; Francis decides. Numbers: `loop_ranks11_15.py` / `.out` ((A) = assumption).
Ranks 11-15 are DBG1, A2, A9, TH4 and P1. DBG1 was already looped in round 32 (now E, narrowed to the trace hub), so this round covers the other four.

## Overlap check
| Item | What else touches it | Status |
|---|---|---|
| A2 sensor I/O + batching front-end | tile-tech R13 dropped "Burst Light", which batches photonic lanes; that is a different thing. No V1 sensor hub. | Stays N |
| A9 camera privacy engine (frames gated in the IPU) | tile-tech I3, a sensor-side AI webcam with a "no frames leave the sensor" mode. V1 SONAR promises "Zero imaging", but V1 has no camera-path gate. | Stays N, **paired with tile-tech I3**: I3 gates at the sensor, A9 in the IPU and PSM |
| TH4 ambient-masked fan control | No hits in V1, v2-docs or other research | Stays N |
| P1 PSM memory integrity + anti-replay | V1 TME-MK encrypts with no integrity. V1 PSM has firmware anti-rollback and attestation nonces "prevents replay", but not memory anti-replay. Already E. | Stays E; **new conflict found with B1** |

## Loop results

### A2 sensor front-end: now the shared base for six proposals
- **Push:** A2 is now the common front-end for:
  - G1 GNSS batching;
  - the C10 event binner;
  - TH3 skin and TH5 hinge/free-fall sensing;
  - OX3 gas sensing;
  - the R1 radio-deferral queue (round 26).
- One always-on block with one batching policy, instead of six separate small wake paths. That is why PH1 reaches ~10 mW standby.
- **Verdict:** stays N. Value up, because more proposals depend on it.

### A9 camera privacy engine
- **Push:** treat A9 and tile-tech I3 as a single "sealed camera" chain. The sensor emits metadata only (I3). When frames are allowed, they go IPU → LPNPU face match under a PSM-keyed context (A9 + round 5 P2) and never reach the OS.
- **Verdict:** stays N, cross-linked to I3.

### TH4 ambient-masked fans: now also for the dock
- **Push:** the canon VC-fin dock has fans. Masking them under room noise lowers the air-side rise:
  - at 2 kW: 12.5 K → 8.6 K, i.e. **3.9 K lower at the die**;
  - at the X7's 1.1 kW: 2.1 K lower.
  - This uses round 12's +45 % heat removal (A) and the canon T_v = 25 + P/160.
- On the 2 kW case that is a real share of the ~10 K margin to 105 °C.
- **Verdict:** stays N, scope widened to the dock.

### P1 memory integrity + anti-replay: ECC bits are now contested
- **Finding:** B1 (round 31) puts 16 tag bits per 64 B line in ECC-class spare bits, and a TDX-style MAC would want ~28 more (A).
  - With SEC-DED (11 bits), 55 of ~64 spare bits are used, so it fits.
  - With chipkill-class correction (~32 bits), it needs 76 bits and **does not fit** (A).
- **Push:** P1 covers PSM secrets and spill regions only, not all of ZAM. So it should use a small separate MAC + counter table instead of ECC bits:
  - ~2.6 MB for 16 MB of protected memory;
  - ~42 MB for 256 MB;
  - split counters would cut that several-fold.
  - This also gives real anti-replay, which ECC-bit MACs alone don't.
- **Verdict:** stays E. ECC spare bits are reserved for B1 tags plus correction.
- **Question for Francis:** if he wants chipkill-class ZAM ECC, B1 tags may need a carve-out after all (64 GB at 2 TB, round 31).

## Net effect
- No status changes.
- One new cross-proposal conflict, resolved by keeping P1 off the ECC bits.
- A9 and tile-tech I3 linked.
- TH4 extended to the dock.
- A2 confirmed as the shared front-end.

> **Update (round 110):** Split counters cut the P1 table only ~1.6× (23.4 % → 14.3 %), because the MAC dominates; this is not "several-fold". A 28 b TDX-size MAC gives ~7 %. Apple's SEP Memory Protection Engine (AES-XEX + CMAC, replay protection from A11) is the shipping precedent. See round110/115.
