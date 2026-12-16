# Round 218: TH4 third pass (ambient-masked fan control via GNA)

Rank 14. Research only, proposed; Francis decides.

## The assumption that could move
r163: TH4's gain depends on fan tonality (TNR of the blade-pass tone), and the prominence threshold is 8 dB at ≥1 kHz but higher below 1 kHz. Where the blade-pass frequency (BPF) actually lands decides which threshold applies.

## New evidence
- Notebookcheck (Aug 2025, from a Noctua engineer interview): blade count sets the BPF; a 7-blade fan at 2,000 rpm emits 233 Hz vs 300 Hz for 9 blades; blade-angle changes of about 1° "can measurably impact both airflow performance and noise output". Fewer blades lower the tone but cost pressure and stiffness.
- Applied to laptops (own arithmetic, A): thin laptop blowers run ~3,000-6,000 rpm with ~40-90 blades, so BPF ≈ 2-9 kHz, above 1 kHz, where the 8 dB TNR threshold applies and where ears are most sensitive. Desktop/dock fans (Noctua-style 7-9 blades, 1,000-2,000 rpm) sit at ~120-300 Hz, where the threshold is higher (ECMA-74 raises it below 1 kHz, roughly +4 dB at 300 Hz; A, recalled formula).

## What changes
- Two regimes: laptop blowers (kHz tones, strict 8 dB bar, small TH4 gain unless the fan is low-tonality) and the VC-fin dock's fans (low-frequency tones, looser bar, larger TH4 gain).
- So TH4's biggest win is on the 2 kW VC-fin dock (Francis's canon dock has fans), not inside the laptop. Proposed: apply TH4 to the dock fans first; on the laptop keep the r109 +16-29 % figure unless a low-tonality blower is specified.

## Verdict
- Confidence kept at 0.85. Rank 14 holds; top 10 unchanged.
