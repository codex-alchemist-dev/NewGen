# 341 · Freshness pass, rank 33: B6=AUD3 (audio-haptic waveform engine)

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

**Item:** a small engine in Klangkerne that generates haptic waveforms sample-locked to audio and exposes them as haptic TDM slots: a separate WASAPI render endpoint on Windows and HAPTIC_A/B on Android (r235). Proposed only; Francis decides.

**Kept-decision check (first):** no "haptic" text anywhere in origin/v2-docs docs. Not covered.

**Freshness since r235 (GameInput v2.2 carries haptics as audio endpoints):** Razer Dynamic Haptics (9 Mar 2026) combines developer-authored Sensa HD effects with real-time Audio-to-Haptics (A2H), which turns game audio into haptic patterns; authored effects take priority and A2H fills the gaps. It ships on a seat cushion, a headset and a controller, done in host software. The page gives no latency figure or delivery path. That is a third precedent for the A2H-plus-authored model B6 already assumes, and it still runs on the host CPU rather than in an audio DSP.

**Trade-off (up front):** host-software A2H works today with no silicon, so B6's case rests on sample-locked sync and running at DSP power, not on capability.

**Verdict:** no re-score. B6=AUD3 stays rank 33 (value low because impact 0.8; cost 0.5).

Sources: https://www.razer.com/newsroom/product-news/razer-dynamic-haptics ; r235 (Microsoft Game Dev blog, GameInput PC v2.2, Sep 2025)
