# Round 79: sources pass + HANDOFF trim

- **LPDDR6 bandwidth:** ~113 GB/s at 10.6 Gb/s on 96 bits (Xenospectrum estimate), so ~105 GB/s net of the 32-of-288 overhead bits (117.6 GB/s raw) at LPDDR6X-9800. Rounds 72-73 are unchanged.
- **UPI:** ARK confirms 24 GT/s (6 links on the Xeon 6960P; V1's X9 says 4). Per-link GB/s is not published, so ~48 GB/s stays an assumption. Round 76's "never stream trace over UPI" holds even at half that.
- **HANDOFF.md:** trimmed from ~840 to ~680 words. "Late findings" now covers rounds 61-78 in seven bullets, and the fixes list is shortened. No number or open question was dropped; the detail is in the appendix.
