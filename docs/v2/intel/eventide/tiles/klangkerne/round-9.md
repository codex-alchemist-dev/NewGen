# Klangkerne V2 · Round 9 (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides.

## 0. Housekeeping from round 8
- **Hop latency (coordinator, Dec 17).** Thread Director V2 round 3 (PR 525, `technology/thread-director/v2-notes.md`) gives a fabric hop of ≤10 ns. The shared-pose condition of under 10 µs therefore holds with about 1,000× margin. This is now cited in round-8 §4b. The Vision/XR tile is still only a pitch.
- **Fixed IR swap in Tier-Invariant mode.** The coordinator is asking Sonoral. Open until Sonoral answers.
- **Stream Lane.** It stays Proposed and goes on Francis's morning list as an item, not a decision, because it adds detail inside V1's Hallraum domain.
- Round 8's section order is fixed: §4 shared pose, §5 roll-up.

---

## 1. K20. Phantom Bass: bass that small speakers cannot play, heard anyway

**Problem.** Laptop and tablet speakers stop playing at about 150–250 Hz. Tiefton's whole modal band (V1: crossover at 180 Hz) and most game bass then reach the user's ear only as distortion, or not at all. K6 Speaker Guard also removes bass to protect the driver. On built-in speakers, the bass V1 computes so carefully is lost.

**What K20 does.** For each output device, the signed profile (V1) or the chassis calibration (K6) gives the speaker's low cutoff f_c. Below f_c, K20 replaces each bass tone with its harmonics (2f, 3f, 4f). The ear hears the missing fundamental: the brain infers the pitch f from the harmonic series. HWTD turns K20 on only for devices whose f_c is above the content's bass. It is never used on headphones.

**Two paths:**
1. **Modal path (new, Klangkerne-specific).** Tiefton already synthesises room bass as resonators with known frequency f_n, Q and decay (V1). For every mode below f_c, K20 adds resonators at 2f_n, 3f_n and 4f_n. They share the mode's excitation and decay. This is exact: no non-linear processing, so **no intermodulation distortion**, which is the usual weak point of virtual bass. It runs inside the K19 multirate bank at 3 kHz (harmonics up to 4 × 180 = 720 Hz, below the 1.5 kHz Nyquist limit).
2. **Signal path (for non-modal bass: music, explosions, voices).** Classic virtual bass: tonal parts through a phase-vocoder harmonic generator, transients through a non-linear device (NLD) between band-pass filters. Both run decimated at 3 kHz.

**Level control.** How strong the missing-fundamental effect is depends on level. K18 Level-True Listening gives the real SPL, so K20 sets the harmonic gains for the level actually heard. Without K18, gains would be set for one assumed level.

**Numbers**
- Modal path: up to 128 modes × 3 harmonics × 4 MAC at 3 kHz ≈ **4.6 MMAC/s**.
- Signal path: ≈0.3 MMAC/s per channel for the NLD route. The phase vocoder is a 256-point FFT at 3 kHz on one Klang Core, a few % of its time.
- Power: **≈0.02–0.05 mW**. Latency: the modal path adds 0. The signal path's decimation delay (≈1–2 ms at bass) is hidden in the same way as K19 (subtracted from SoRT's path delay for game sources). For music it applies to the bass band only, and the main band is delayed to match only when K20 is on (≈1–2 ms; only for speakers, where no head tracking is used).

**V1 check.** Keeps Tiefton, its crossover and Hallraum's device profiles. It adds a rendering step for devices that cannot play the bass V1 computes. The point of the tile does not change.

**Precedent.** MaxxBass (Waves; Ben-Tzur and Colloms, AES), widely shipped in laptops and phones; the missing-fundamental effect (Schouten's residue pitch); phase-vocoder and hybrid virtual bass (e.g. Hill and Hawksford; review in Eloi, DAFx 2020); Samsung Research's perceptual bass extension work.

**Must come true.** First-party chassis calibration stores f_c and the excursion limit (K6). Listening tests set the harmonic weights per device class. The modal path needs K19's mode list, so it applies to AcoustX titles. Other content uses the signal path.

**Cost / risk (up front).** Virtual bass changes timbre slightly (harmonics are added), so it is a per-device default that the user can switch off. It is off in Studio and bit-perfect paths (K14).

---

## 2. K21. Hearing Fit: a calibrated hearing test, and playback tuned to the listener's own ears

**Basis.**
- V1 already says the function worth rendering is "per-human" (individualized HRTF slot).
- K18 (round 7) gives Klangkerne the true SPL at the eardrum, ±1–2 dB on first-party devices. That is the accuracy a hearing test needs.

**What K21 does**
1. **Hearing test.** A few minutes of pure-tone audiometry through first-party headphones or buds, per ear, at the standard frequencies 250 Hz–8 kHz. K18 sets the absolute level. The buds' feed-forward mics measure ambient noise during the test and pause it when noise is too high to measure thresholds reliably.
2. **Playback compensation ("Media Assist").** From the measured thresholds, Hallraum adds per-ear, per-band gain and gentle multiband compression for music, films, games and calls. Quiet details come back without making loud parts louder.
3. **Hearing-aid mode (flagged, regulatory).** Ambient sound from the bud mics, processed the same way and played back. Before shipping, this is a medical device in most markets. **Not proposed as a feature. Listed for Francis**, because it moves Klangkerne into hearing health.

**Numbers**
- Compensation: 8 bands per ear, IIR filter bank plus envelope detectors, run per sample on the Stream Lane (round 8): ≈11 MMAC/s, **≈0.02 mW**, **0 block latency**. Low delay matters: hearing-aid practice keeps processing delay under ~10 ms to avoid a comb-filter "echo" with sound leaking past the bud. Per-sample IIR keeps it to tens of µs.
- Test accuracy: audiometers are held to about ±3 dB at the eardrum (IEC 60645-1). K18 gives ±1–2 dB on first-party devices, within that.
- Data: the audiogram is a few hundred bytes. It stays on the device under V1's memory encryption (TME-MK), behind the OS permission that guards audio settings. That is zero-cost security, no added hardware.

**V1 check.** It uses Hallraum's per-device, per-human output stage. It is a correction of the output, the same kind V1's transducer inversion already makes. Media Assist does not change the tile's point. The hearing-aid mode might, so it is flagged.

**Precedent.** Apple AirPods Pro 2 Hearing Test and Hearing Aid feature; the FDA authorized the first over-the-counter hearing-aid software for it in September 2024. Prescriptive fitting rules such as NAL-NL2. The US over-the-counter hearing-aid category (FDA, 2022).

**Must come true.** K18 calibration is in place (signed sensitivity on an IEC 60318-4 ear simulator). Fit and seal are detected (H2) before a test starts. Hearing-aid mode needs regulatory clearance per market, which is a Francis decision.

---

## 3. Roll-up of this round

| Item | Power | Area | Latency |
|---|---|---|---|
| K20 Phantom Bass (speakers only) | ≈0.02–0.05 mW | 0 (Klang Cores + K19 bank) | modal path 0; signal path ≈1–2 ms, speakers only |
| K21 Hearing Fit, Media Assist | ≈0.02 mW | 0 (Stream Lane) | 0 block latency |

**For Francis's list:** K21's hearing-aid mode (medical device: hearing health is a new area for Klangkerne).
