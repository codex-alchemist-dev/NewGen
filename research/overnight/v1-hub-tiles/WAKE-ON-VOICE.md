# Wake-on-voice: who owns it, against real two-stage designs (Round 55, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #27: does wake-on-voice run on GNA (45 mW), LPNPU or LPE (~0.5 W), or on a two-stage GNA → LPNPU path? Web-checked. Nothing is ruled; Francis decides. Power context is in [RADIO-AUDIO-POWER](RADIO-AUDIO-POWER.md) and [POWER-BUDGET](POWER-BUDGET.md).

## What V1 says (verbatim, from dossier 02 and the GNA page)
- LPNPU hub card: "the LPNPU never sleeps — monitoring ambient audio for wake-on-voice".
- LPNPU wake stack: Audio Input → LPNPU Analysis ("Phoneme extraction & Gaussian Mixture Model keyword detection") → Threshold Cross → "Darkmont Wakeup — LPNPU triggers LP E-core cluster; system responsive before user finishes speaking".
- GNA 5.0: "wake-word detection… GMM"; max active 45 mW; "<1 mW always-on standby".
- LPNPU peak: "under 1.4W".

## Real designs (web-checked)

| Design | How it works | Power | Source |
|---|---|---|---|
| **Apple "Hey Siri"** | **Two-pass.** The iPhone's Always On Processor (the motion coprocessor) runs a small DNN on the mic stream. When its score crosses a threshold it wakes the main processor, which re-checks with a larger DNN. The networks have five hidden layers of 32, 128 or 192 units, and the first stage is smaller than the checker. | not published | Apple Machine Learning Research (2017) |
| **Syntiant NDP100** (Alexa-certified) | A dedicated wake-word chip using near-memory compute. Recognises up to 63 words or sensor patterns. | **140–150 µW** | Amazon Alexa developer blog; IEEE Spectrum |
| **Syntiant NDP120** (2nd gen) | Wake words plus echo cancellation, beamforming, noise suppression and speaker ID on one always-on chip. | no figure found | Edge AI and Vision Alliance |
| Research KWS | Sub-mW measured, ~µW estimated. | — | RADIO-AUDIO-POWER (arXiv 2201.03386) |

## What it shows

1. **The real pattern is two stages: tiny always-on detector → bigger checker.** Apple runs it on a small auxiliary processor, then on the main SoC. V1 already has every piece: GNA (<1 mW standby, GMM keyword spotting) is the natural first stage, and LPNPU (≤1.4 W, large models) is the natural checker. A GNA → LPNPU → LPE chain matches the real design.
2. **GNA's "<1 mW" standby is right in the real class.** A dedicated wake-word chip runs at ~140–150 µW, so <1 mW is realistic, not a stretch. The 45 mW active figure covers its fuller audio work (noise suppression and so on), as RADIO-AUDIO-POWER found.
3. **Running first-stage detection on the LPNPU is costly by comparison.** "Never sleeps" at even a small slice of 1.4 W is 10–1,000× a real wake-word chip. That matters for the 0.8 W Supersaver floor (#42).
4. **"Gaussian Mixture Model" sits on both pages.** GMM is GNA's namesake. Real detectors moved from GMM-HMM to small DNNs (Apple 2017). Either name works for a NewGen GNA 5.0, and "GMM" on the LPNPU page reads as GNA's mechanism.
5. **"Responsive before user finishes speaking"** fits the real design: the first stage fires on the trigger phrase, and the checker plus wake run while the command is still being spoken.

## Options for Francis (none chosen)
- **A. Two-stage (real pattern):** GNA detects (<1 mW) → LPNPU verifies and handles speaker ID → LPE wakes. Each page states its stage.
- **B. GNA-only:** GNA owns wake-word end to end, and LPNPU handles SONAR and TD co-pilot only.
- **C. LPNPU-only (V1 hub reading):** keep "never sleeps", accept the higher always-on draw, and GNA covers audio clean-up only.
- In every option, the GMM wording could sit on the GNA page only.

## Sources
- [Apple Machine Learning Research: Hey Siri, on-device DNN two-pass voice trigger (2017)](https://machinelearning.apple.com/research/hey-siri)
- [Amazon Alexa developer blog: Syntiant NDP100 at 140 µW](https://developer.amazon.com/en-US/blogs/alexa/alexa-skills-kit/2021/02/syntiant-low-power-semiconductors.html)
- [IEEE Spectrum: Syntiant NDP100, 63 words at 150 µW](https://spectrum.ieee.org/syntiant-ai-chip-means-alexa-wakes-up-for-smallbattery-systems)
- [Edge AI and Vision Alliance: Syntiant NDP120](https://www.edge-ai-vision.com/2021/06/syntiant-introduces-second-generation-ndp120-deep-learning-processor-for-audio-and-sensor-apps/)
