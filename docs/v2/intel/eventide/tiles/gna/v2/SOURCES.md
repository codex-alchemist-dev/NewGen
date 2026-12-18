# GNA 5.0 V2 — sources and precedent

| Used for | Source | Figure taken |
|---|---|---|
| GNA lineage, vision precedent | [TechInsights, "Intel GNA Engine Adds Vision"](https://www.techinsights.com/ja/node/37544) | GNA 1.0 Ice Lake, 2.0 Tiger Lake, 3.0 Alder Lake; GNA 3.1 (Clover Falls) adds vision for proximity and face authentication |
| Wake-on-sound microphone | [Vesper VM1010 datasheet](https://www.mouser.com/datasheet/2/960/vesper_tech_06182019_VM1010-1605563.pdf) | 10 µA wake-on-sound, 83 µA normal at 1.8 V; normal mode within 200 µs; threshold 65–89 dB SPL |
| Analog detect-before-digitise | [Hackster, Aspinity AML100](https://www.hackster.io/news/aspinity-launches-aml100-analog-tinyml-chip-promises-95-percent-power-saving-76cea7b268d7) | Always-on system under 100 µA; decides in analog before the ADC, ~100× less data |
| Microwatt keyword spotting | [Xylo Audio 2 KWS, arXiv 2406.15112](https://arxiv.org/html/2406.15112v1) | 291 µW dynamic, 95.3% accuracy |
| Digital CIM keyword spotting | [PSCNN, arXiv 2205.01569](https://arxiv.org/pdf/2205.01569) | 885.86 TOPS/W, 0.399 µJ/inference, TSMC 28 nm |
| Charge-domain CIM | [IEEE Spectrum, EnCharge](https://spectrum.ieee.org/encharge-ai) | Charge summed on capacitors next to digital weight cells; EN100 200 TOPS at 8.25 W |
| Analog CIM at scale | [IBM HERMES, arXiv 2212.02872](https://ar5iv.labs.arxiv.org/html/2212.02872) | 64 cores, 14 nm + PCM, 9.76 TOPS/W peak |
| (Superseded Dec 18: MRAM on 14A-E ruled out) Embedded MRAM / RRAM on Intel FinFET | [WikiChip Fuse, Intel 22FFL RRAM and MRAM](https://fuse.wikichip.org/?p=2801) | MRAM 0.0486 µm² cell, 10.6 Mb/mm², 4 ns read at 0.9 V, 10-year retention |
| (Superseded) MRAM in-memory compute | [Samsung, Nature 2022](https://news.samsung.com/global/samsung-demonstrates-the-worlds-first-mram-based-in-memory-computing) | First MRAM crossbar CIM |
| IGZO 2T0C gain cell (weight shelf) | [imec capacitor-less IGZO DRAM, eeJournal](https://www.eejournal.com/industry_news/imec-demonstrates-capacitor-less-igzo-based-dram-cell-with-400s-retention-time/) | >400 s retention (later >10³ s), BEOL-stackable; 06E cell decided for Kache (Dec 16) |
| Neural noise suppression size | [RNNoise talk, W3C](https://w3.org/2020/06/machine-learning-workshop/talks/rnnoise_neural_speech_enhancement_and_the_browser.html) | ~88k weights, 10 ms frames |
| Neural echo cancellation | [DTLN-aec, arXiv 2010.14337](https://arxiv.org/pdf/2010.14337) | 1.8M / 3.9M / 10.4M params, 8 ms shift |
| Target-speaker filter | [Google VoiceFilter-Lite](https://research.google/blog/improving-on-device-speech-recognition-with-voicefilter-lite/) | 2.2 MB streaming model |
| Streaming captions model | [Moonshine streaming tiny](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) | 34M params, 50 Hz frames, 80 ms look-ahead, 4.49% WER LibriSpeech clean |
| Ultrasonic presence with existing speakers and mics | [Elliptic Labs Virtual Smart Sensor](https://www.businesswire.com/news/home/20200227005363/en/Elliptic-Labs-Launches-Virtual-Smart-Sensor-Presence-Solution-for-Low-Power-Laptop-Security) | Shipping on laptops |

Internal V2 inputs: `../README.md`, `../ROUND2.md`, `../ROUND3.md` (combined-thread rounds, used as material); `../../klangkerne/REPORT.md` K5 echo reference tap; `../../lpnpu/SENTINEL.md`; `../../../technology/thread-director/v2-notes.md` §3f (fallback predictor sizing); `../../../../nodes/14A-E/tech-roster.md` (MIM, isolation, SoundWire I3S, ADC on GNA); `../../../../nodes/14A-E/README.md` (SRAM 0.021 µm²).
