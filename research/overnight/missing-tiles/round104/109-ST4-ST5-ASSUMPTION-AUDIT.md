# Round 104: ST4 + ST5 assumption audit (inline storage crypto + one-command crypto-erase)

Status before: **E** (extends V1 PSM "BitLocker Key Isolation", keys in Pluton; TME-MK covers memory only). Confidence 0.9. Source rounds: 1 (B3), 10 (round10/19).

## In short
ST4 now has a shipping precedent: Microsoft's hardware-accelerated BitLocker, first on Intel vPro Core Ultra Series 3 (Panther Lake) with NVMe. It uses XTS-AES-256 by default, hardware-wrapped bulk keys, near-unencrypted NVMe speed and ~70 % fewer CPU cycles. ST4 is that pattern carried onto UFS phones and into the PSM key path. ST5's key destruction is fast; the <1 ms claim holds for the on-die key. One new caveat: escrowed recovery keys must be revoked too, or crypto-erase isn't complete. **Verdict: holds. Confidence 0.9 kept, status E kept, no re-rank.**

## Assumptions

| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | Inline AES-XTS-256 in the host storage path is a real shipping pattern | **G** | Microsoft hardware-accelerated BitLocker on Panther Lake vPro + NVMe (Win 11 24H2/25H2, Sept 2025 update). XTS-AES-256 default; AES-CBC disables acceleration. |
| 2 | Keys can stay out of software | **G (partial)** | Microsoft wraps bulk keys in hardware and calls it a path toward removing keys from CPU/memory, not finished. ST4's PSM handle path (Key Locker-style) is the finishing step. That is what makes it an extension rather than a copy. |
| 3 | Throughput keeps pace with PCIe 6 x4 (~24 GB/s/port, X9 2 ports = 48 GB/s) | **G-pattern / A** | Commercial XTS IP (Synopsys ultra-high-performance AES-XTS, CAST AES-XTS) scales by parallel cores into hundreds of Gb/s. 48 GB/s = 384 Gb/s, so 1-2 engines is plausible. V1 DirectStorage diagram's ~32 GB/s also fits. |
| 4 | Energy ~1 pJ/bit | **A** | No public pJ/bit figure found this round. Sweep 0.3-3.5 pJ/b (st4_power.out): Atom 7 GB/s 0.02-0.2 W; X9 48 GB/s 0.12-1.34 W. Even the high end is <0.07 % of 2 kW and ~0.3 % of 176 W undocked. Phone high end 0.2 W only while streaming at full UFS rate. |
| 5 | Area ~0.3 mm² on 14A-E | **A** | Unchanged; not checkable without a gate count. Small next to the I/O tile. |
| 6 | Crypto-erase = NIST SP 800-88 Purge | **G** | SP 800-88 recognises cryptographic erase as Purge when the key is the only path to plaintext. NVMe Sanitize has a crypto-erase action (IBM NVMe doc: sanitize action 4 / format SES=2). |
| 7 | <1 ms to unreadable | **G for key zeroise / A for the system** | Zeroising a key in PSM SRAM/registers takes µs. The follow-up NVMe Sanitize / UFS purge takes much longer (minutes), but the data is already unreadable. |
| 8 | No other copy of the media key exists | **A, new caveat** | BitLocker recovery keys are often escrowed (AD / Entra). ST5 must also revoke escrow (a fleet-management step) or crypto-erase is incomplete. Add to ST5's description; not a hardware change. |
| 9 | SED drives are covered | **A** | Host-side ST4 key erase covers host-encrypted data only. For an external Opal SED, ST5 must also issue the drive's own crypto-erase (Opal RevertSP / NVMe Sanitize crypto). Round 10 already lists Opal pass-through, so this is wording. |
| 10 | FIPS | **A** | Microsoft: FIPS status depends on the SoC reporting certification. Eventide would need the engine validated (Francis call, not a blocker). |

## Changes
- ST4: cite the Panther Lake hardware-accelerated BitLocker as the "based on" precedent.
- ST5: add "revoke escrowed recovery keys" and "issue the SED's own crypto-erase when one is fitted".
- Nothing in V1 is contradicted. No tile, no B6c change.

## Sources
- Microsoft Tech Community, hardware-accelerated BitLocker (blog 4474609).
- IBM docs, NVMe sanitize / format secure-erase settings.
- NIST SP 800-88 Rev. 1 (cryptographic erase as Purge).
- Synopsys AES-XTS IP page; CAST AES-XTS brief (throughput pattern only, no energy figure).
