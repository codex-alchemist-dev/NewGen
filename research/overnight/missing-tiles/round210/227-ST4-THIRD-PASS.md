# Round 210: ST4+ST5 third pass (inline storage crypto keyed from the PSM + one-command crypto-erase)

Rank 6. Research only, proposed; Francis decides.

## The assumption that could move
After r155, ST4 rests on Microsoft's hardware-accelerated BitLocker as the real precedent (announced Nov 2025). If that feature had stalled, ST4 would lose its OS path. Open A items #4 energy, #5 area, #10 FIPS.

## New evidence
- HW Cooling (Windows 11 hardware disk encryption on Panther Lake): the feature uses a dedicated crypto unit in Core Ultra 300 "Panther Lake" SoCs, including vPro enterprise laptops; XTS-AES-256; Microsoft's tests show "CPU cycle savings at high transfer rates with a fast SSD can reach up to 70%"; keys sit in "a special, protected storage area inside the processor", not in main memory and not visible to the CPU cores; Windows does not use the SSD's own encryption (the SSD only sees ciphertext). First laptops at CES 2026. AMD/Qualcomm support not stated. No FIPS mention.
- This matches ST4's design exactly (engine on the SoC, keys never leave a protected store). In Eventide the protected store is the PSM (Pluton 2.1 + EGP), which V1 already uses for BitLocker key isolation.

## Verdict
- OS path G and shipping in 2026 hardware. The "SSD never sees the key" point also confirms r104's rule that ST5 must zeroize the SoC-side keys (SP 800-88 Rev. 2) and not rely on the SSD's own erase alone.
- #4, #5, #10 stay A. Confidence kept at 0.9. Rank 6 holds; top 10 unchanged.
