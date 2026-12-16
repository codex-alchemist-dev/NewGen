# Round 273: freshness pass, top-10 item 4, AUD1 (named capture path)

Research only. Newest source before this pass: Sept 2025 (r224).

## Search (Dec 16 2026)
- "Windows 11 voice clarity audio processing object offload NPU DSP microphone array beamforming 2026" (standard).
- Hits: Windows Central / TechRadar / Neowin on Windows 11 **Voice Clarity** (an AI noise and echo filter once exclusive to Surface, extended to all Windows 11 PCs with "no NPU required"), Pureinfotech on enabling **Voice Focus** (mic background-noise reduction in Windows 11 settings), and forum threads. Exact dates were not shown in the results, so none is used as a dated source.

## Effect
- No change. AUD1 keeps confidence 0.9, rank 4.
- What this adds to the framing (not a re-score): Windows already ships OS-level capture cleanup (Voice Clarity, Voice Focus) that runs on the CPU. AUD1's value is running that path at low power on GNA with a Klangkerne echo reference, and giving apps a named multi-mic capture stream. The OS features are clients of AUD1, not substitutes. This was not mentioned in earlier AUD1 rounds.

Sources: https://www.windowscentral.com/software-apps/windows-11/all-windows-11-pcs-will-soon-support-this-ai-feature-once-exclusive-to-surface-no-npu-required ; https://pureinfotech.com/enable-voice-focus-reduce-background-noise-windows-11/
