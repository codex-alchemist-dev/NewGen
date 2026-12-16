# Round 155: second pass on ST4+ST5 (inline storage crypto keyed from the PSM + one-command crypto-erase)

> **Update (round 210):** Third pass: hardware-accelerated BitLocker ships on Panther Lake (CES 2026), up to 70 % CPU-cycle saving, keys in a protected in-SoC store, SSD sees only ciphertext. Matches ST4. Rank 6 unchanged (round210/227).

Research only. Proposed; Francis decides. Not V2.

## Earlier work re-read
- r1 (B3) and r10 (round10/19): the original items.
- r104 (round104/109): assumption audit. It grounded the item on Microsoft's hardware-accelerated BitLocker (Panther Lake vPro + NVMe, XTS-AES-256). It also swept energy over 0.3-3.5 pJ/b and added two ST5 caveats: revoke escrowed keys, and issue the SED's own crypto-erase.

## A/S numbers left after r104
- #3: 1-2 engines cover X9's 48 GB/s (A).
- #4: ~1 pJ/b (A, swept; X9 0.12-1.34 W, <0.07 % of 2 kW).
- #5: ~0.3 mm² (A).
- #8: escrow revocation (A).
- #10: FIPS validation (A).

r104 also cited **SP 800-88 Rev. 1**.

## Fresh evidence (web, this round)
**NIST SP 800-88 Rev. 2** (final; NIST FAQ dated 16 Jul 2026) supersedes Rev. 1. It keeps cryptographic erase (CE) as a Purge method, **under stated conditions**:
1. A FIPS 140-validated module (for federal use).
2. **No sensitive data was ever stored unencrypted on the media before the keys were set.**
3. ≥128-bit security, with RNG entropy ≥ key length.
4. **Every target key (data-encryption, wrapping and master derivation keys) is permanently zeroized.**
5. Partition- or file-level CE only if the data never left that encrypted boundary.
6. Two-phase assurance: verification (the technique completed) and validation (the organisation accepts the result).
(G)

**Rambus ICE-IP-338** inline cipher engine: AES-XTS/GCM, 128/256-bit keys, "from 50 Gbps to 2 Tbps", listed for inline disk encryption. Area and power are not public. (G for throughput)

## What changes
- **#3 is strengthened.** One commercial inline engine spans up to 2 Tbps, and X9's 48 GB/s is 384 Gb/s, so a single engine instance covers both ports. "1-2 engines" stands, with 1 now sufficient.
- **#4 and #5 stay A.** No vendor publishes energy or area, and r104's sweep already bounds the energy.
- **Rev. 2 turns three r104 caveats into stated requirements for ST5's Purge claim:**
  - **Encrypted from first write:** ST4 must be on from factory provisioning or first boot. A drive used in plaintext and encrypted later does not qualify for CE-as-Purge. Add to ST4's description.
  - **Zeroize every key in the chain:** the PSM must destroy the media key and its wrapping and derivation keys. Escrowed recovery copies (r104 #8) are part of "every target key", so escrow revocation is now required, not just advised.
  - **FIPS 140 validation** (r104 #10) is required for federal Purge claims. It is still Francis's call whether Eventide targets it.
- Citation: r104's "SP 800-88 Rev. 1" becomes "SP 800-88 Rev. 2" for Purge-by-CE claims.

## Verdict
- **Confidence kept at 0.9.** Throughput is better grounded, and the new Rev. 2 conditions are design rules, not blockers.
- Value 2.70, rank 6. The top 10 is unchanged. No change to MORNING-BRIEF.md or HANDOFF.md.
