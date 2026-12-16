# Round 164: P1 second pass (PSM memory integrity + anti-replay)

> **Update (round 219):** Third pass: Battering RAM (<$50 interposer, aliasing replay on SGX + SEV-SNP) and WireTap ground P1's need. In-package ZAM narrows exposure to the external DDR channel and Xeon. Rank 15 unchanged (round219/240).

Research only; everything here is proposed. Francis decides. P1 is rank 15 (value 2.12, confidence 0.85, status E). It extends the kept GPU confidential computing and V1's isolated PSM memory. The first audit was r110 (round110/115). It grounded P1 on Apple's SEP Memory Protection Engine and SGX MEE, and corrected the r33 "several-fold" claim to ~1.6×. I re-checked the numbers across r5, r33, r92, r94 and r110.

## V1 check (first)
- r110's grep still stands. TME-MK is AES-XTS without integrity on every family. The PSM is "isolated in its own tile with its own power domain", with firmware anti-rollback. Attestation nonces block message replay, but there is **no memory anti-replay** in V1. TDX/SGX appear only on the Xeon SKU pages (r94 found TDX's MAC in the ECC bits with no replay protection).
- Not a re-proposal. The B1 boundary is unchanged: P1 stays off the ECC metadata bits and uses a separate table.

## A/S numbers still open
| # | Number | Label after r110 | Status |
|---|---|---|---|
| 3 | Table overhead 14.3-23.4 % (~7 % with 28 b MAC) | G arithmetic / A format | Kept; the MAC size is the open Francis question |
| 5 | **Area ~0.1-0.2 mm² in the PSM** | A, not checked against gate counts | **Weakest: checked this round** |
| 6 | Performance acceptable (PSM private memory + spills only) | A | Bounded below |

## Weakest number: area
- **The CAST AES-GCM ASIC brief has pre-layout synthesis results for TSMC 7 nm:**
  - The compact core is ~11.4 k gates at 2.9 Gbps.
  - The "F" core is ~27.6 k gates at **19.8 Gbps**.
  - The "X" core is ~258 k gates at 218 Gbps.
  - No core needs memory bits.
- **Area at ~0.085 µm² per gate equivalent (N7 NAND2 plus ~70 % utilisation, A):**
  - F core ≈ **0.002 mm²**; X core ≈ 0.022 mm².
  - Add a 32 KB counter/MAC cache (~0.01-0.02 mm²) and the tree-walk control.
  - **P1 totals ~0.01-0.05 mm²** on a 7 nm-class process, less on 14A-E.
  - r110's 0.1-0.2 mm² is 2-10× generous. The area is no longer a risk.
- **Bandwidth sizing (#6):** PSM private memory and spills are small (r110: MBs) and latency-tolerant. One F-class engine (~20 Gbps ≈ 2.5 GB/s) covers PSM traffic with a wide margin. Use one X-class engine only if P1 is later stretched to protect GPU confidential-compute spills (the kept elementalist item). That would still be ~0.02 mm².
- GCM vs Apple's XEX+CMAC: they are different modes but have a similar gate scale (one AES datapath plus a MAC/GHASH unit). The figures bound the area either way.
- **Trade-off up front:** a smaller MAC (28 b, TDX class) saves table space (~7 % vs 14-23 %), but area is not the reason to pick it. r110's recommendation of 56-64 b stays.

## Verdict
- Confidence stays at 0.85, value at 2.12 and rank at 15. Area is corrected to ~0.01-0.05 mm² (G-anchored on synthesis figures, A for the gate-to-mm² factor), with an F-class engine as the default.
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- CAST AES-GCM ASIC brief: https://www.cast-inc.com/pdfs/cast_aes-gcm-brief-asic.pdf (fetched; eq. gates/MHz/Gbps for TSMC 7/16/28 nm).
- Apple Platform Security SEP and Gueron ePrint 2016/204 (via r110).
