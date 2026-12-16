# Round 219: P1 third pass (PSM memory integrity + anti-replay)

Rank 15, status E (extends V1 isolated PSM memory + kept GPU confidential computing). Research only, proposed; Francis decides.

## The assumption that could move
P1's case rests on the threat being real: V1's TME-MK is AES-XTS without integrity or freshness on every family (r110). If physical memory attacks were only theoretical, P1's need (not its design) would weaken.

## New evidence
- Keysight security highlight (22 Oct 2025) on two published attacks:
  - **Battering RAM** (KU Leuven, Birmingham): an active DDR4 interposer under $50 grounds address lines at runtime to create "dynamic aliasing", enabling ciphertext replay between memory regions, arbitrary enclave reads/writes, and a replayed launch digest that falsifies SEV-SNP attestation. Root cause: no integrity or freshness protection. Breaks Intel Scalable SGX and AMD SEV-SNP.
  - **WireTap** (Georgia Tech, Purdue): a passive ~$1,000 interposer exploits deterministic SGX memory encryption to extract the Quoting Enclave key.
  - Intel says TDX's integrity mode mitigates the flaw (untested; TDX uses DDR5). Recommendation: "encryption without integrity is not protection."
- This is exactly the gap P1 closes (MAC + counters = integrity and freshness). Note: a MAC bound to the address (TDX integrity mode) stops cross-address aliasing replay; only counters stop same-address replay of an older value, which is P1's anti-replay part.

## Threat-model nuance (trade-off up front)
- Eventide's ZAM is in-package, so an interposer would need package-level tampering; the exposed buses are the external DDR/LPDDR/CAMM2/DDR6 channel and Xeon DIMMs. P1's protection matters most for PSM data that can spill to external memory, and for Xeon.

## Verdict
- Need grounded (G). Confidence kept at 0.85 because the in-package ZAM narrows the exposed surface on laptops. Rank 15 holds; top 10 unchanged.
