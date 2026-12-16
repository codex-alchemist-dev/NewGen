# Round 111: AUD2 (+XB5) assumption audit (speaker-protection DSP in Klangkerne)

Research only; everything here is proposed. Sources: round8 (AUD2) and round14 (XB5, wH105 evidence). Status **N**; confidence 0.95; value 1.90 (rank_all.out).

## V1 check first (re-grepped the Klangkerne tile, hub, Sonoral and every SKU page)
- No hits for speaker protection, excursion, voice-coil, smart amp or amplifier on any V1 Eventide page.
- Round 8's reading stands: Klangkerne lists headphone drive and line out only.
- **AUD2 is not a re-proposal.**
- The B&O wH105 page (NewGen canon) already credits Klangkerne: "Driver-Aware DSP — Klangkerne monitors thermal state and excursion of each driver in real time. EQ applied per-driver, not to the mixed output." So the capability is NewGen-stated for headphones. AUD2 brings it to the device's own speakers.

## In short
- **Speaker protection is standard (G).**
  - TI's TAS2563 smart amp has "Real-Time I/V-Sense Speaker Protection" and "Speaker Thermal & Over-Excursion Protection" on an "on-chip, low-latency DSP".
  - Apple's Macs instead use amps with I/V sense lines (TAS2764) and run the protection model on the host, "as machine-specific plugins to the userspace half of CoreAudio" (speakersafetyd README).
- **That second pattern is AUD2's real argument.** Because Apple's protection lives in OS software, running another OS puts "users at serious risk of permanently destroying their expensive devices"; Asahi Linux had to write speakersafetyd for this. Putting the model in Klangkerne firmware/hardware makes protection **OS-independent** (Windows, Linux, NewGen OS alike).
- **One wording fix.** Round 8 said "feeding external smart amps". Smart amps already protect themselves, so a second model on top would duplicate them. The cleaner design is the Apple style: simpler Class-D amps with I/V sense lines, and the protection model in Klangkerne. That keeps the per-driver B&O voicing in one place.
- **Verdict:** holds. Confidence 0.95 and value 1.90 are kept; no re-rank.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Excursion + voice-coil thermal model is a known, small DSP job | **G** | TAS2563 runs it on a small on-chip DSP. speakersafetyd: "we can accurately model a speaker's temperature for any given voltage/current across the coil". |
| 2 | Host-side protection using amp I/V sense works | **G** | Apple Silicon Macs (TAS2764 sense lines + CoreAudio plugin). |
| 3 | Protection must survive an OS swap | **G (lesson)** | speakersafetyd exists because Apple's protection is OS-resident. Klangkerne placement fixes that. |
| 4 | Response = reduce power until cool | **G** | speakersafetyd: "When the speaker is getting too hot, we just reduce the power going to it until it cools down." |
| 5 | Klangkerne DSP grid has headroom | **A** | The work is tiny next to Sonoral/SoRT (118 mW for ray-traced audio, V1). |
| 6 | Amp class: I/V-sense amps, not full smart amps | **A (design, fixed)** | Avoids double protection. Phones that ship a smart amp can let it run its own protection, with Klangkerne supervising only. |
| 7 | Reach: phones + laptops with speakers | **G (V1)** | Klangkerne is on every SKU; reach 4/6 as ranked. |

## Changes (proposed)
- Round 8: "feeding external smart amps" becomes "using I/V sense from simple Class-D amps (Apple-style host model), with smart amps allowed to self-protect under Klangkerne supervision".
- Add the OS-independence line as AUD2's headline value.

## Sources
- TI TAS2563 product page (feature bullets).
- speakersafetyd README (github.com/chadmed/speakersafetyd).
- B&O wH105 page (repo) Driver-Aware DSP line.

> **Update (round 168):** The benefit is now quantified. TI says speaker protection "doubles SPL from small speakers" and "allows extending the bass", which reads as about +3-6 dB (A on the reading). New rule (proposed): per-SKU speaker models are factory-calibrated and signed by the PSM, and the OS cannot override them. See round168/173.
