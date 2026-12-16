# Round 163: TH4 second pass (ambient-masked fan control via GNA)

> **Update (round 218):** Third pass: laptop blower BPF ~2-9 kHz (strict 8 dB bar) vs dock fans ~120-300 Hz (looser bar). TH4's biggest win is on the VC-fin dock fans. Rank 14 unchanged (round218/238).

Research only; everything here is proposed. Francis decides. TH4 is rank 14 (value 2.12, confidence 0.85, status N). It was first audited in r109 (round109/114), which found HP prior art (US 11,720,154), raised confidence from 0.8 to 0.85, and cut the 40 dBA gain to +16-29 % with a 3-6 dB tonal margin. I re-checked its numbers across r12, r33, r43 and r109.

## V1 check (first)
- I re-grepped Intel/Eventide/** with style and script stripped, for Noctua, dBA, dB(A), tonal, blade-pass, Whisper and fan noise. **There were 0 hits.** No Noctua page exists in the repo yet, although Noctua is a NewGen member.
- r109's V1 anchors still stand:
  - SKU pages: "fans audible" in Performance.
  - Darkmont: "thermal silence" on LPE.
  - GNA: "Acoustic Context Awareness".
- TH4 stays N. It is not a re-proposal.

## A/S numbers still open
| # | Number | Label after r109 | Status |
|---|---|---|---|
| 2 | Heat removal ∝ airflow^0.8 | A | Kept (standard fin correlation) |
| 3 | **3-6 dB tonal margin → +16-29 % at 40 dBA** | A | **Weakest: checked this round** |
| 4 | Fan-spectrum subtraction from the mic | A (requirement) | Kept |
| 7 | Level-only, on-device audio | A (privacy rule) | Kept |
| 8 | ~45 s sink time constant | A | Kept |
| 9 | A2 feed 1.1 mW (r43) | A | Kept; r161 lowers A2's own cost, so this is conservative |

## Weakest number: the tonal margin
- **There is a standard criterion for it.** ECMA-74 and ECMA-418-1 call a discrete tone *prominent* when its tone-to-noise ratio is at least 8 dB at ≥1 kHz, or its prominence ratio is at least 9 dB. Below 1 kHz the thresholds are higher. The masking noise is measured in the tone's critical band.
- **Proposed control target (replaces the fixed 3-6 dB margin):** TH4 lets the fan speed rise only while every blade-pass tone stays *below prominence* (TNR < 8 dB, PR < 9 dB at ≥1 kHz) against **room + fan** noise in that critical band. GNA already sees the mic spectrum. The fan's tone frequencies are known from rpm × blade count, so the check costs one band-ratio per tone.
- **Consequences:**
  - The usable gain now depends on **how tonal the fan is**. That is a design lever, not just an assumption. A fan whose own blade-pass tone sits at TNR ≈ 10 dB needs only ~2 dB of extra in-band masking before it stops being prominent. A highly tonal blower (TNR 15-20 dB) needs 7-12 dB, which wipes out most of the 40 dBA gain.
  - This argues for **low-tonality fans** (uneven blade spacing, serrated or swept tips), a Noctua-lineage strength. With a low-tonality fan the r12 figure of ~+29-45 % at 40 dBA comes back into reach. With a typical blower, r109's +16-29 % is right.
- The "8 dB / 9 dB" thresholds are *prominence* (distinctly audible) criteria, not the bare audibility limit. The proposed target is to keep tones non-prominent, the same bar that standards rate products against. It is not "inaudible". Trade-off up front: a careful listener in a quiet library may still notice the fan, so the GNA "library" class should keep the conservative r109 cap.

## Verdict
- Confidence stays at 0.85, value at 2.12, and rank at 14. #3 changes from an assumed margin to a standard-anchored control target (G-criterion, A for fan TNR). There is a new cross-dependency: the fan's tonality spec, which ties TH4 to Noctua lineage.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- Siemens Simcenter, "Tone-to-Noise Ratio and Prominence Ratio": https://community.sw.siemens.com/articles/en_US/Knowledge/tone-to-noise-ratio-and-prominence-ratio (fetched; TNR ≥ 8 dB, PR ≥ 9 dB at ≥1 kHz, higher below).
- ECMA-418-1 3rd ed. (Dec 2024): https://ecma-international.org/wp-content/uploads/ECMA-418-1_3rd_edition_december_2024.pdf (search result; standard listing).
- HP US 11,720,154 B2 (via r109).
