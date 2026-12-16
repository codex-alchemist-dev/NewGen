# Round 94: Xeon TDX integrity recheck (Q17f)

Proposed research, not decided. Francis decides.

## Found (G)
- **Intel "SoC Memory Protection" (doc 869103, rev 0011, 2026 WW23):**
  - Li = TDX + TME-MK; Ci = TDX + TME-MK with Integrity, which adds RowHammer-class fault protection.
  - "a 29b SHA-3-based keyed MAC is stored for each cacheline in memory in the ECC memory". The introduction says 28b, so the doc is inconsistent. The MAC is Keccak-p[1600]-based.
  - This "avoids sequestering memory and results in no additional bandwidth overheads", but "does result in reduced space for ECC codes" and "impacts the overall reliability metrics".
  - The TEE owner bit sits "in the ECC metadata associated with every cacheline" on some platforms; "where there is no additional metadata storage a separate table in memory is required". The MAC covers the owner bit and the poison bit.
- **US 12,066,888 (Intel), "Efficient security metadata encoding in ECC memory without dedicated ECC bits":** the memory controller XORs a fixed pattern into the ECC bits on writes whose access-control field (e.g. the TD bit) is set, and XORs it back on matching reads. A mismatch shows up as a known syndrome. The patent claims "all ECC bits are preserved and hence there is no impact on the correction capability", in contrast to bit-stealing, which can prevent single-device data correction.

## Effect on Q17f
- Round 76's verdict stands: a 28-29-bit MAC plus the owner bit does not fit beside 17a's chipkill + B1 tags at 25 %.
- **The owner bit folded into the ECC encoding is now grounded.** It is Intel's own patented method, so it no longer rests on the title alone.
- **New, grounded option:** Intel's shipping approach, where the MAC takes ECC check bits and reliability drops while Ci is on. On NewGen that means chipkill-class correction drops while a Ci guest runs.
- The proposed default does not change: MAC in a cached table, owner bit by XOR pattern, chipkill kept, only Ci guests pay ~1-6 % traffic. It is now framed as an improvement over Intel's ECC-bit trade, keeping chipkill, rather than as an unknown.
- 29b instead of 28b changes no number in round 76 that matters; the MAC table entry is ~4 B either way.

## Edits
- Q17f rewritten with the grounding and the Intel option. Update note on round 76. SOURCES entry. HANDOFF line f still holds and is unchanged.
- Ranking: this closes the TDX half of round 78's B1 confidence cut. Only DDR6 is still open. Proposed for the next re-rank: B1 0.875 → 0.9. Not applied here.
