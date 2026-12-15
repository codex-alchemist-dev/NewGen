# PSM, Platform Security & Management (Intel 14A-E): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "Security Beneath the Software"
- "Security hardware that runs independent of any OS, any firmware, any attack surface — isolated in its own tile with its own power domain."
- Badges: "Intel (Primary)", "Microsoft Pluton 2.1", "EGP (In-House)", "Dual Root of Trust", "TPM 2.1", "CSME 2.0", "vPro® Platform Certified"
- "Threat Detection Technology (TDT) is the newest vPro component — an AI-driven security system"
- Compliance line: "vPro certified, FIPS 140-3, NIST SP800-193, EAL 3+"

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| P1 | "Microsoft Pluton 2.1 ... integrated into the CPU die" | KEEP (V1 canon) | Pluton is a Microsoft IP block. Needs a licence and partner sign-off before the page says Intel ships it. Q13 |
| P2 | "FIPS 140-3 Level 2 certified" for Pluton | PROPOSED (awaiting Francis) | Certification is per module and per version. Do not claim it for a V2 tile until a certificate exists |
| P3 | "EAL 3+" | PROPOSED (awaiting Francis) | Same as P2 |
| P4 | "FIPS 140-3 Level 2" for the whole PSM tile | PROPOSED (awaiting Francis) | Same. Mark as a target |
| P5 | "Intel SGX-NG (Next-Gen)" | PROPOSED (awaiting Francis) | SGX has been retired on consumer parts. Check the current name before publishing |
| P6 | "Intel Key Locker" | PROPOSED (awaiting Francis) | Key Locker has been deprecated on recent parts. Check |
| P7 | "TDT combines a dedicated NPU ... on the PSM tile" | KEEP (V1 canon) | Second NPU on the package, not in the kept tile set. Q14 |
| P8 | "150+ MITRE ATT&CK behaviors" | KEEP (S) | Say how many are covered by tests |
| P9 | EGP "cannot be disabled, downgraded, or compromised" | PROPOSED (awaiting Francis) | Absolute claim. Replace with a bounded claim |
| P10 | "Intel Boot Guard", "Intel CET", "VT-d", "CSME 2.0", "AMT" | KEEP | Existing Intel features (G) |
| P11 | "Power Domain: Dedicated; remains active in suspend" | KEEP (S) | |
| P12 | "NIST SP800-193 compliant" | PROPOSED (awaiting Francis) | Compliance, not a feature. Say "designed to" until audited |

## Ruling
- Q13 withdrawn (coordinator, Dec 15): Pluton stays as V1. Q14 withdrawn: TDT stays on the PSM, as V1 has it.

## Kept decisions that touch PSM
- None directly. PSM monitors DMA and throttles I/O (I/O page). The PSM tile is 14A-E.

## Surpass list
1. Two root-of-trust paths (EGP and Pluton) on one tile (S, with P1 resolved). Lineage: none.
2. Hardware attestation for AI inference (S). Precedent: confidential computing attestation is G in server parts.
3. NPU-assisted anomaly detection on the PSM (S). Needs a second accelerator decision (Q14).

## V1 verbatim additions (audit item 4)
- "On-tile AES-256 key vault"; "AES-256 master keys stored in non-volatile memory within the PSM tile."
- "vPro is Intel's managed platform certification, mandatory for Xeon 500 class deployments."
- "For Xeon 500 class deployments, this dual-root model is essential."
