# Lunar Eclipse V2 notes (from the Elementalist V2 thread)

- **Kept: 3×3 clustered decode, 9-wide.** Matches Skymont's proven efficiency point (9-wide decode, 8-wide allocate, 16-wide retire). Snappiness comes from the latency items below, not extra width. V1's 6-wide "wider decode costs too much power" argument is contradicted by Intel's own Skymont (9-wide from three 3-wide clusters at E-core power). Ladder: SPE 4, Solar Eclipse 8, LNEC 9, DP 16.
- **Kept: load address + load value prediction, domain-isolated.** Precedent: Apple M2+ (address) and M3+ (value). Predictor state split per security domain and flushed on switches, closing SLAP/FLOP (2025) leaks.
- **Kept: ahead branch prediction.** +4.4% IPC geomean at ~1.5× energy per prediction (ISCA 2025).
- **Kept: memory renaming.** Store-to-load forwarding at rename. Precedent: AMD since Zen 2.
