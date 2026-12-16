# Round 127: B6=AUD3 assumption audit (audio-haptic waveform engine)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: AUD3 = round 1's B6 (round8/17 line 61), rank 34: an 8 kHz haptic stream on Klangkerne, sample-locked to audio, ~0 mW, <0.05 mm2.
Labels: G grounded (source checked), A assumption, S speculative. AUD1 (r103) and AUD2 (r116) already audited.

## 1. V1 check (done first)
- Grep of Intel/Eventide/** (incl. SKU pages, Tile/Klangkerne) for haptic, LRA, vibration, tactile, rumble: **no hits.** G (repeats round 8).
- Other NewGen V1 page: BangOlufsen/wH105 has "Haptic nudge if poor seal detected" (and MIL-STD "Method 514.8 Vibration", unrelated). So NewGen already uses haptics as a product feature, in the headphones. G.
- Not a re-proposal. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| Cirrus Logic CS40L26: haptic driver with a 130 MHz programmable DSP, 18 KB waveform ROM, "audio-coupled haptics with I2S support" and on-the-fly haptic generation, closed-loop sensorless LRA control, 11 V boost, 5.3 W out, 5 ms wake from always-on hibernate | G | cirrus.com CS40L26 product page |
| Android has a platform audio effect, android.media.audiofx.HapticGenerator, that derives haptics from audio | G (class exists; description not loaded) | developer.android.com |
| Apple Core Haptics plays haptic patterns synced with audio | A (not re-fetched) | Apple docs |
| Sony DualSense drives its actuators from audio-like waveforms | A (not re-fetched) | Sony |

**Consequence:** audio-coupled haptics are already done **in the haptic driver IC** (CS40L26) and in the OS (HapticGenerator). Eventide's part shrinks to: (a) sample-locking the haptic stream to Klangkerne's audio clock and spatial-audio state, and (b) an I2S/TDM haptic channel so a CS40L-class driver can be fed from the SoC with zero added latency. The waveform DSP itself need not be on the SoC.

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| 8 kHz haptic stream | A | LRA bandwidth is ~50-500 Hz; 8 kHz is comfortably over-sampled; any audio-rate TDM slot works |
| ~0 mW, <0.05 mm2 | A | Plausible for a TDM slot + small FIR on existing Klangkerne DSP; the heavy closed-loop part stays in the driver IC (G, CS40L26) |
| Sample-lock matters | A | Audio-haptic misalignment is perceptible in tens of ms; DSP-in-driver already gets close |

## 4. Trade-offs (up front)
- Duplicating the driver's DSP on the SoC adds nothing; the proposal should be the **sync + channel**, not a waveform engine. A.
- OEM choice of driver IC (Cirrus, TI, AW) decides the real experience; Eventide only guarantees the timing. A.
- Laptops rarely ship LRAs except haptic touchpads; reach is mostly phones, tablets, handhelds. A.

## 5. Ranking
Kept at **1.08** (now rank 34, after r126 moved PW1 down). Re-scoped smaller (sync + TDM channel), but cost was already 0.5 and impact 0.8, so value holds. No change to rank_all.py.

## 6. What would have to come true
1. Klangkerne exposes a haptic TDM slot on its I2S/SoundWire output. A.
2. OS haptic APIs (HapticGenerator, Core-Haptics-class) can target that slot. A.

> **Update (round 183):** AOSP carries haptics as extra audio channels (AUDIO_CHANNEL_OUT_HAPTIC_A|B; Vibrator HAL external control; HapticGenerator defaults 150/300 Hz). Open item 2 is now G for Android. No re-rank. See round183/191-B6-AUD3-SECOND-PASS.md.
