# Klangkerne V2 · Round 12 (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides.

## 0. Round 11 fix (coordinator, Dec 17)
Round 11 first called power-cutting memory being bad a Francis rule. That is now reworded. Retaining instruction memory is a **design choice**: it costs about 0.03 mW and keeps the 2–5 µs wake. The quote is cited from where it was recorded: Druid V2 round-3-figures.md D15 records it, per Francis (relayed). Francis's standing rule is that HWTD can power-cut anything, so the deep cut is **HWTD's choice**. The retain-or-drop break-even is about 0.08 s, the same rule Druid applies to its L2. PR 599 merged with the fix (3f84886).

---

## 1. Gap picked: the capture side

**V1 basis.**
- V1 calls Klangkerne "the codec that ended codecs — mixer, DSP grid, Beosonic tuning and analog output on one tile", with "No External Codec".
- Sonica's API lists "Klangkerne input/output channels".
- A codec has inputs. **V1 gives no input specification at all:** no microphone ports, no ADC figure, and no capture latency. Every output figure (125 dB, 200 mW, <0.005%) is output only.

This round adds the input side as detail. The point of the tile does not change: it stays the one audio codec, and capture is half of what a codec is.

## 2. K24. Capture path

### 2a. Inputs
| Input | What | Proposed figure |
|---|---|---|
| Digital microphones | Up to 8 MEMS mics on PDM or MIPI SoundWire, for laptop arrays | 8 channels, sample-locked to the output clock |
| Headset mic | Analog mic on the 3.5 mm jack with CTIA/OMTP detection (shares H1 load sensing), bias supply | ADC ≥100 dB(A); speech needs far less |
| Line / instrument in (creator SKUs or docks) | Balanced line input through the same jack or a dock | ADC **≥120 dB(A)** headline, **125 dB** stretch |

**Precedent.** ESS announced a discrete audio ADC with 128 dB of dynamic range (ESS press release); TI PCM1822-class codec ADCs are common in laptops. On a 14A-E logic tile, the ADC faces the same isolation problem as the DAC. It reuses K10's route: auto-zeroed front end, capacitive feedback, its own quiet rail (round 4). The input ladder mirrors the output ladder: 120 dB headline, 125 dB stretch.

### 2b. One clock for capture and playback (K12)
Every input is sampled on Klangkerne's audio clock (K12), the same clock as the output. Capture and render never drift against each other. This helps the echo canceller: K5's reference tap and the mic signal are sample-aligned by construction, so the GNA-side AEC never has to track clock drift. Drift tracking is a common cause of echo leaking through on laptops that use separate codecs or USB devices.

### 2c. Zero-latency monitoring (creators, calls)
A mic or instrument goes in and straight back out to headphones through the Stream Lane (round 8), one sample at a time, with Beosonic EQ and level available.

| Stage | Time (estimate) |
|---|---|
| ADC with minimum-phase decimation | ≈0.10 ms |
| Stream Lane (EQ, level, per sample) | ≈0.02 ms |
| DAC with minimum-phase interpolation (round 8) | ≈0.10 ms |
| **Input to headphone, round trip** | **≈0.25 ms** |

For comparison, USB audio interfaces commonly sit at a few ms round trip at small buffer sizes (estimate). 0.25 ms is below the delay at which a singer hears their own voice as doubled.

### 2d. Cost
| Item | Power | Area |
|---|---|---|
| PDM/SoundWire ports + decimation, 8 mics | ≈0.2–0.4 mW (digital, plus the mics' own ≈0.5 mW each, off-tile) | small |
| Headset-mic ADC | ≈0.5–1 mW when on | ≈0.05 mm² (estimate) |
| Line-in ADC, 120 dB class, stereo | ≈5–10 mW when on (discrete 120 dB-class ADCs draw tens of mW; estimate) | ≈0.1–0.2 mm² (estimate) |
| Monitoring path on the Stream Lane | ≈0.05 mW | 0 |

HWTD turns each input on only when a stream addresses it (V1: "nothing wakes unless it is addressed"). In K22 Trickle with no capture, all of it is cut.

### 2e. Must come true
- The ADC front end gets the same quiet-rail and isolation route as the DAC (K10, round 4). The 120 dB headline depends on it.
- SoundWire or PDM pins are on the package (an I/O-tile question).
- A privacy indicator and hardware mic-mute stay as Q12 (they cost area, so they await Francis under the zero-cost security rule).

## 3. Roll-up
| Item | Power | Area | Latency |
|---|---|---|---|
| K24 capture path | 0 when unused; mics ≈0.2–0.4 mW digital; line-in ≈5–10 mW when on | ≈0.15–0.25 mm² | monitoring round trip ≈0.25 ms |
