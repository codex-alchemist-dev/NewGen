# Round 183: B6=AUD3 second pass (audio-haptic sync + haptic TDM channel)

> **Update (round 235):** Third pass: Windows GameInput v2.2 (Sep 2025) drives audio-driven haptics through audio endpoints via WASAPI, so audio-carried haptics hold on Windows too (touchpads still HID, A). Klangkerne exposes the haptic slots as their own WASAPI endpoint. No re-rank. See round235/261-B6-AUD3-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 34, value 1.08, conf 0.9. Status N. r127 re-scoped it to Klangkerne sample-lock plus an I2S/TDM haptic channel; the waveform DSP stays in the driver IC (CS40L26-class).

## V1 re-check
Grepped Intel/Eventide/** (style and script stripped) for haptic, actuator, LRA and vibration motor. Zero hits. The only NewGen haptic is still the B&O wH105 "Haptic nudge if poor seal detected" (r127). Not a re-proposal. G.

## New evidence
- **AOSP "UX foundation for haptic framework"** (source.android.com):
  - Haptic channels "are presented as extra channels in the data" of an audio stream, on the output profile `AUDIO_CHANNEL_OUT_HAPTIC_A|B`. They are muted by default.
  - "The Vibrator HAL must implement external control support."
  - The HapticGenerator band-pass defaults to a 150 Hz resonant frequency and a 300 Hz distortion corner (Zero Q 8, Pole Q 4).
  - G.
- The HapticGenerator class page did not load past navigation, so its API level was not captured.

## What it changes
- r127 open item 2 ("OS haptic APIs can target that slot") moves from **A to G** for Android. The OS already carries haptics as extra audio channels. Klangkerne therefore needs no haptic engine: it only has to pass HAPTIC_A/B out on a TDM slot sample-locked to the audio channels, and the driver IC takes over under Vibrator HAL external control.
- The 150/300 Hz defaults confirm r127's note that an 8 kHz stream is heavily over-sampled. Any audio-rate slot carries it, so ~0 mW and <0.05 mm2 holds. G/A.
- Windows and iOS paths are not checked (A).
- **No re-rank.** Confidence is already 0.9, and reach (phones, tablets, handhelds, haptic touchpads) is unchanged.

## Rule (proposed)
Klangkerne exposes two haptic channels (A/B) in its output TDM frame, on the same clock as the speakers. The spatial-audio state can pan between A and B (e.g. left/right grips on handhelds). The driver IC owns closed-loop LRA control.

## Still open
Windows haptic-in-audio-stream support.
