# Round 110: P1 assumption audit (PSM memory integrity + anti-replay)

Research only; everything here is proposed. Source: round5/14 (P1), round 33 (ECC-bit conflict with B1), round 94 (Intel TDX MAC in ECC bits). Status **E**: extends the kept elementalist/final-sweep GPU confidential computing and V1's PSM isolated memory. Script: `p1_table.py` / `.out`.

## V1 check first (round 5 and round 33 greps, unchanged)
- TME-MK on every family is AES-XTS encryption with no integrity.
- The PSM is "isolated in its own tile with its own power domain", with Pluton memory "isolated from DMA / cold-boot / probes" and firmware anti-rollback.
- Attestation nonces "prevent replay" of attestation messages, but V1 has no memory anti-replay.
- Xeon SKU pages list TDX/SGX, which are Intel features that exist only there.
- **Not a re-proposal.**

## Overlap check
- **B1:** B1 owns the ECC metadata bits (LPDDR6: 8 of the 16 metadata bits, r92). P1 stays off them (round 33 ruling), using a separate table.
- **TDX:** round 94 found Intel's TDX MAC (28-29 b) sits in ECC bits with reduced ECC and *no* replay protection. P1 differs in two ways: it covers only the PSM and its spill regions, and it adds freshness counters. No overlap.

## In short
- **P1 is grounded almost exactly by Apple's Secure Enclave Memory Protection Engine.** It uses AES "in MAC XEX (xor-encrypt-xor) mode" plus a "CMAC authentication tag", and "Starting with the Apple A11 and S4 SoCs, the Memory Protection Engine adds replay protection for Secure Enclave memory". On a mismatch, the SEP "stops accepting requests until the system is rebooted". Intel's SGX MEE (Gueron 2016) is the other precedent: an integrity tree "relying only on a small internally stored root".
- **One round-33 claim was wrong.** "Split counters would cut [the table] several-fold" is not right, because the MAC dominates.
  - SGX-like 56 b MAC + 56 b counter costs 23.4 % (3.7 MB per 16 MB).
  - Split counters bring it to 14.3 % (2.3 MB), about 1.6×.
  - Round 33's 16.3 % sits in that range.
  - To go further, shorten the MAC. A TDX-size 28 b MAC plus split counters gives ~7 %. That is a security-margin trade for Francis.
- **Verdict:** holds. Confidence goes from 0.8 to 0.85 (Apple ships the same design), impact 2.5 is kept, value 2.00 → 2.12, and the order is unchanged.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Encrypt + MAC + anti-replay for secure-processor memory is shipping practice | **G** | Apple SEP MPE: AES-XEX + CMAC; replay protection from A11/S4. |
| 2 | Tree with an on-chip root gives freshness | **G** | Gueron, "A Memory Encryption Engine Suitable for General Purpose Processors" (ePrint 2016/204). |
| 3 | Table overhead ~16 % | **G (arithmetic) / A (format)** | 14.3-23.4 % depending on the counter format; ~7 % with a 28 b MAC. |
| 4 | "Split counters cut it several-fold" | **Wrong (fixed)** | ~1.6× total, because the MAC part is unchanged. |
| 5 | Area ~0.1-0.2 mm² 14A-E in the PSM | **A** | One AES pipe + MAC + small counter cache. Plausible beside the PSM's existing AES-256 key vault; not checked against gate counts. |
| 6 | Performance cost is acceptable | **A** | Applies only to PSM private memory and spills, not general memory, so SGX-class slowdowns on big working sets don't apply. |
| 7 | Every family | **G (V1)** | The PSM is on every SKU. |

## Changes (proposed)
- Round 33: "several-fold" becomes "~1.6× (MAC dominates); ~7 % total with a 28 b MAC".
- Add a security-margin question: 56-64 b MAC (Apple/SGX class) or 28 b (TDX class) for PSM spills. This is Francis's call; the recommendation is 56-64 b, because the region is small, so the cost is MBs.

## Sources
- Apple Platform Security, "Secure Enclave" (support.apple.com/guide/security/sec59b0b31ff).
- Gueron, IACR ePrint 2016/204 (abstract).
- Round 94 (Intel TDX doc 869103) for the ECC-bit MAC contrast.

> **Update (round 164):** #5 area is checked. CAST AES-GCM at TSMC 7 nm is 27.6 k gates for 19.8 Gbps (F core). With the counter cache, P1 is ~0.01-0.05 mm², not 0.1-0.2. An F-class engine covers PSM traffic. See round164/169.
