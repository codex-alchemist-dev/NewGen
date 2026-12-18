# Round 2: answers to the coordinator's six challenges (software only)

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `../sort/round-10-lut.md`). V1 audit: `../software/V1-AUDIT.md`.


**Status: Proposed. Francis decides.** No hardware figures appear here. Where a per-tier quantity matters, it comes from SoRT (`../sort/V2-REPORT.md` rev 3).

## 1. Personal HRTF from ear photos (V1 feature: "Photogrammetry personalization … first-party tier"), plus Turn-to-Look refinement (X39)

**What published studies measure**

| Method | Front–back confusion | Localisation | Source |
|---|---|---|---|
| Generic HRTF | **29.0% ± 5.4** | worse than personalised in total angle and elevation (p < 0.01) | Jayaram, Kemelmacher-Shlizerman, Seitz, "HRTF Estimation in the Wild", UIST 2023 (n = 8) |
| HRTF estimated per user (in-ear mics + head tracking) | **14.8% ± 4.6** | close to measured | same |
| Measured individual HRTF | **9.6% ± 4.2** | reference | same |
| Ear-image DNN vs average HRTF | **−12.5 points** | +10 points of answers within ±15° | Lee & Kim, Applied Sciences 8(11):2180, 2018 (n = 5) |
| Adaptive selection over 93 HUTUBS candidates, head-tracked | **10.5% → 8.3%** | azimuth −4.0° (95% CrI −8.2° to +0.2°) | Tsai & Cheng, "Hear-to-Hear", UIST 2026 (n = 16) |

**What this gives Sonoral (targets).** Two ear photos should land between generic and measured, at roughly **15%** front–back confusion against 29% generic. That is the size of both the Lee & Kim gain and the Jayaram estimate. The studies are small (n = 5–16), so this is a target rather than a promise.

**Pushing further: Turn-to-Look refinement (X39, opt-in, on device).** Players already tell us where they heard a sound: they turn to look at it. The driver sees the pose stream and every source onset, so it can read three signals:
1. **Turn end vs true direction.** A head turn starting 150–600 ms after a source onset and settling near that source gives a localisation residual for that direction.
2. **Front–back reversal.** A first turn toward the mirror direction, then a correction, is a front–back confusion, counted per direction.
3. **Elevation misses.** Looking above or below the source gives a pitch residual.

These residuals drive a Bayesian update over candidate HRTF deltas, the same machinery Hear-to-Hear uses with explicit choices but fed by play instead of a test. The profile stays an opaque handle (X17), and nothing leaves the device. The target is to move the photo result (~15%) toward the measured figure (~10%) over hours of play.
- **Has to come true:** implicit turns must be clean enough. Titles can help by tagging which sources invite a look (`acxHrtfRefineHint`). Without tags, only turns that end within 20° of a single loud source count.
- **Guard rails:** refinement only narrows toward candidates that reduce residuals, and the user can reset to the photo profile at any time. In Fair Hearing (X36) the league fixes the HRTF, so refinement is paused.

## 2. Fit-from-Sweep (H1, X37): what it fits, how much audio, how close, phone vs calibrated mic

**What it fits.** Per surface group (not per triangle):
- absorption α, scattering s and transmission τ in the 16 half-octave bands of the 8 KB table (~50 Hz–16 kHz)

Material Autofill (H8) supplies preset priors, so the fit solves for small deviations from known materials. A free per-triangle fit would be underdetermined.

**Audio needed.**
- ~12 source/mic positions (the Hearing Anything Anywhere count).
- Each position: one exponential sine sweep of 5–10 s plus 2 s of decay, played twice and averaged.
- Total: **about 3–6 minutes of recording** per room.

**How close (from the literature).**
- Foy, Deleforge & Di Carlo (JASA 2021) estimate mean absorption per octave from one real RIR. Their error is **≈0.1 or below at 1, 2 and 4 kHz** against an Eyring reference. It is much larger at 500 Hz, and 125–250 Hz were unusable.
- With 12 RIRs and known geometry, a per-surface fit has far more data than that single-RIR case.

**Targets:**
- **±0.05 α at 1–8 kHz**
- **±0.1 at 500 Hz**
- **bands below ~250 Hz flagged low-confidence** and left at the preset

That last point matches V1: Tiefton owns everything below 180 Hz, so the bands geometric acoustics can't fit are bands Sonoral doesn't trace.

**Phone vs calibrated microphone.**
- **Absorption comes from decay rate, which a phone gets nearly right.** A mic's frequency response is a fixed gain per band, and a fixed gain cancels out of a decay slope. So α survives a phone mic, provided the OS's automatic gain and noise suppression are off (iOS measurement mode, Android unprocessed source).
- **What the phone costs:**
  - Noise floor: less decay range, so the fit uses T20 instead of T30 in quiet bands.
  - Low-band roll-off below ~100 Hz: Tiefton's range anyway.
  - Level-dependent quantities (scattering, early-reflection levels): need a per-model calibration file.
- **Real data:** Ibarra-Zarate & Padilla-Ortiz (Archives of Acoustics 45(1), 2020) found phone-vs-reference T differences of −0.3 to +0.5 s per band with balloon excitation, and called them not significant. A sweep gives far more repeatable excitation than a balloon.
- **Policy:** a phone fit is labelled "phone" in the bake log and gets wider uncertainty on scattering. A calibrated omni mic is required for the CTS reference rooms (H9).

## 3. Fair Hearing (X36): what exactly is proved, and how CTS enforces it

**The claim.** Take a capture: an `.ablx` pinned by SHA-256, a seed, and the ordered list of API calls. Under the Fair Hearing profile, every conformant implementation on every tier, **Atom through X9**, produces:
- (a) bit-identical IRs per block per listener
- (b) bit-identical occlusion records (X26) and arrival records (X35)
- (c) the same block-commit sequence, with no misses

The result is equal to `acx-ref`'s fixed-point invariant path.

**Why it's checkable.** Each block's IR and records are hashed into a chain: `H_n = SHA-256(H_{n−1} ‖ IR_n ‖ records_n)`. Equality with `acx-ref` makes equality between any two machines transitive. A league server replays the `.acxcap` on `acx-ref` and compares one final hash.

**What it does not claim:**
- identical ears
- identical headphones or DAC
- identical HRTF, unless the league fixes one, which the profile requires it to choose
- the analogue output stage

The proof covers what the software renders, up to Klangkerne's on-tile mix (bit-exact there per X19).

**How CTS enforces it:**

| Family | Check |
|---|---|
| 6 Deadline | at the invariant budget (the lowest tier's quantity from SoRT), 0 misses in 10⁷ blocks **on every tier including Atom**. Without this, the lowest tier could hold IRs late and break (c) |
| 7 Determinism (strengthened) | the hash chain over a 10,000-block golden capture equals `acx-ref`'s chain, on every tier, for every vendor |
| 10, 14 | records bit-identical in invariant mode |
| 15 Capture replay | replay of a capture recorded on one tier reproduces the chain on another |

## 4. Sound Sight (H5, X35): direction accuracy, event-to-visual latency, zero added audio latency

**Direction.**
- The record holds the first-arrival direction at 0.01° resolution.
- CTS family 14 requires it within **5° of acx-ref**, with the path type exact.
- For scale: human front-centre minimum audible angle is ~1° (Mills 1958), and a screen-edge cue arrow needs ~10–15° to read as a different direction. So 5° is finer than any cue a player can tell apart.

**Event-to-visual latency.**
- The record is ready at the end of the block in which the sound's IR is produced, so **≤ 2.67 ms** after the IR (≤ 1.33 ms with 64-sample blocks).
- The title draws it in its next frame, adding up to 8.3 ms at 120 Hz or 16.7 ms at 60 Hz.
- So the visual cue appears **within one display frame plus one audio block** of the audible sound.

**Zero added audio latency, by construction:**
1. Records are copied from state the IR assembly already holds, after the IR has been handed to Klangkerne.
2. They go into a lock-free single-producer ring buffer, and the callback runs on a separate thread.
3. If the consumer stalls, the oldest records are overwritten. The audio path never waits.

New CTS check in family 14: a deliberately stalled arrival callback (100 ms sleep per call) during the deadline soak gives **0 missed audio blocks**.

## 5. Capture / replay (H2, X32): storage per minute and privacy

**Storage per minute** (measured on synthetic walking-speed motion, `tools/cap_size.py` → `tools/cap_size.out`):

| Scene | Raw | Raw + zlib | 1 mm delta + zlib |
|---|---|---|---|
| Only the listener moves | 1.1 MB/min | 0.4 | **0.4 MB/min** |
| 64 moving sources | 18.4 MB/min | 16.3 | **2.4 MB/min** |
| 1,024 moving sources | 277.6 MB/min | 256.9 | **43 MB/min** |

Float positions barely compress. Quantising to 1 mm and storing deltas does: at walking speed a source moves ~4 mm per block. 1 mm is under 1/100 of a sample of path, so replay stays bit-exact as long as the implementation receives the quantised values. The `.acxcap` stores exactly what was submitted.

**Privacy: off by default.**
- Capture is a loader layer. The loader loads it only if a developer flag is set on that machine, or the user turns on "Sound capture" for that title in system settings.
- A title calling `acxCaptureBegin` without the layer gets `ACX_ERROR_LAYER_ABSENT`.
- A visible indicator shows while recording.
- **No audio is recorded.** compat.h buffers, including voice chat, are stored only as per-block hashes.
- **No personal HRTF data is recorded.** The HRTF handle id is stored, not the data.
- Files stay local. The driver never uploads them.
- A league that needs Fair Hearing captures gets them through the player's own opt-in.

## 6. CTS: which families test each vendor's own bake?

Before this round, only family 13 re-baked. Proposed: geometry-dependent families also run on the vendor's own bake. Bit-exact families stay on golden scenes, because a different (legitimately better) tree changes path order.

| Family | Golden pre-baked scene | Vendor's own bake |
|---|---|---|
| 1 Traversal (0 leaks) | yes | **yes, 0 leaks** |
| 2 Delay taps ±1/64 | yes | specular paths only, same rule |
| 3 Band energy ±0.25 dB | yes | **yes, within one ISO 3382-1 JND** |
| 4 Diffraction | yes | **yes, flagged-edge count within 1% of golden** |
| 5 Binaural ITD | yes (scene-independent) | n/a |
| 6 Deadline | yes | **yes, 0 misses** |
| 7 Determinism | yes, vs acx-ref chain | same bake on all of the vendor's tiers: bit-identical across them |
| 8 Late pose | yes (scene-independent) | n/a |
| 9 Zone Streaming / Horizon | yes | **yes, within one JND** |
| 10 Occlusion | yes | **yes, gains within 1 dB** |
| 11 Codec bridge | yes | n/a |
| 12 Zone hints | yes | **yes** |
| 13 Vendor bake | | loads, 0 leaks, within one JND (unchanged) |
| 14 Arrival records | yes | **yes, within 5°** |
| 15 Capture replay | yes | yes, on the vendor's bake |

So **12 of 15 families now exercise the vendor’s bake path**. The other 3 (binaural ITD, late pose, codec bridge) do not depend on the scene. Fair Hearing pins one `.ablx` by SHA-256 for every player, so bake differences never enter a fairness check.

## 7. Francis's 8 KB Material LUT (Dec 18): what changes in software

SoRT round 10 fills V1's 8 KB as 128 entries × 16 half-octave bands × 32 bits ([../sort/round-10-lut.md](../sort/round-10-lut.md)).

- **Model:** materials and the IR move to 16 half-octave bands (~50 Hz–16 kHz). Scattering becomes per band. Zone hints and occlusion records stay 8 octave bands, folded from pairs, so their 32 B and 20 B layouts hold.
- **API (X12):** `ACX_MATERIAL_BANDS 16`. The 128-entry table is 86 library materials, 1 portal, 8 shared door levels, 1 spare and **32 title-custom slots** (was 16). The slot numbering is the API's view; SoRT owns the LUT layout.
- **`.ablx`:** the material index goes from 6 to 7 bits.
- **Fit-from-Sweep:** it fits into the 32 custom slots. Bands below ~250 Hz stay low-confidence, and Tiefton owns < 180 Hz.

## API additions this round

- **X39** `acxHrtfRefineEnable(listener, bool)` and `acxHrtfRefineHint(scene, sourceId)`: Turn-to-Look, opt-in.
- `ACX_ERROR_LAYER_ABSENT` for X32 without the capture layer.

## Sources

- Jayaram et al., HRTF Estimation in the Wild, UIST 2023: https://arxiv.org/pdf/2311.03560
- Lee & Kim, Personalized HRTF modeling ... images of the ear, Appl. Sci. 2018: https://www.mdpi.com/2076-3417/8/11/2180
- Tsai & Cheng, Hear-to-Hear, UIST 2026: https://www.lungpancheng.tw/publications/hear-to-hear-uncertainty-aware-head-tracked-interaction-for-personalized-spatial-audio/hear-to-hear.pdf
- Foy, Deleforge, Di Carlo, Mean absorption estimation from RIRs, JASA 2021: https://arxiv.org/html/2109.00393v1
- Ibarra-Zarate & Padilla-Ortiz, Archives of Acoustics 45(1), 2020: https://czasopisma.pan.pl//Content/115759/PDF/aoa.2020.132491.pdf
- Wang et al., Hearing Anything Anywhere, CVPR 2024 (12 RIRs): https://openaccess.thecvf.com/content/CVPR2024/papers/Wang_Hearing_Anything_Anywhere_CVPR_2024_paper.pdf
