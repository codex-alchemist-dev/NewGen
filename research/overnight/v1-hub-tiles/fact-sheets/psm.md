# PSM Tile: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/PSM/`, hub `Intel/Eventide/index.html`, `tile-catalog.js` → `psm`. Dossier: [08-PSM](../dossiers/08-PSM.md).

## Specs on `Tile/PSM` (verbatim)

**Eyebrow / headline** (Tile/PSM): "Platform Security & Management · PSM Tile · Intel 14A-E" — "Security Beneath the Software"

| Field | V1 value (verbatim) |
|---|---|
| Root of Trust | Dual |
| Microsoft Pluton | TPM 2.1 |
| Intel Management Engine | CSME 2.0 |
| Platform Certified | vPro® |

| Component | Specification | Status |
|---|---|---|
| Hardware Root of Trust | Eventide Guardian Protocol (EGP) + Microsoft Pluton 2.1 | Dual-root architecture |
| Key Storage | On-tile non-volatile memory, AES-256 | Hardware isolated |
| Attestation | EGP: Per-app hardware attestation tokens; Pluton: TPM 2.1 PCRs | Real-time capable |
| Boot Security | Measured boot, Intel Boot Guard, anti-rollback counters | NIST SP800-193 compliant |
| Management | Intel CSME 2.0 + Active Management Technology (AMT) | Out-of-band capable |
| Threat Detection | TDT: NPU + hardware performance monitoring, 150+ MITRE behaviors | AI-assisted, real-time |
| Cryptography | Intel Key Locker, CET, SGX-NG, VT-d, Boot Guard | FIPS 140-3 Level 2 |
| Power Domain | Dedicated; remains active in suspend/standby | Always-on capable |
| Compliance | vPro certified, FIPS 140-3, NIST SP800-193, EAL 3+ | Government deployable |
| Firmware Updates | EGP: OEM signed; Pluton: Windows Update channel | Synchronized release cycle |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| Platform Security & Management · Intel 14A-E | In-House Security | Eventide Guardian Protocol (EGP) |
| Platform Security & Management · Intel 14A-E | EGP Functions | Silicon RoT · On-tile key vault · Anti-rollback · Attestation |
| Platform Security & Management · Intel 14A-E | Microsoft Pluton | Pluton 2.1 · Hardware TPM 2.1 |
| Platform Security & Management · Intel 14A-E | Intel CSME | CSME 2.0 · AMT · Hardware DRM · Secure Boot |
| Platform Security & Management · Intel 14A-E | SSE | Silicon Security Engine · On-tile CA · FW signing |
| Platform Security & Management · Intel 14A-E | Intel vPro® | Yes — Xeon 500 class; HW-rooted vPro |
| Platform Security & Management · Intel 14A-E | DMA Protection | Intel VT-d · DMA remapping · CET shadow stack |
| Platform Security & Management · Intel 14A-E | Threat Detection | Intel TDT AI · MITRE ATT&CK / ATLAS mapped |
| Platform Security & Management · Intel 14A-E | Power Management | Platform PUNIT · all-tile sleep/wake sequencing |
| Platform Security & Management · Intel 14A-E | Process | Intel 14A-E |

## Catalog entry `psm` (verbatim)

- **Name:** PSM Tile · **Codename:** Platform Security & Management · **Category:** Security
- **Node:** Intel 14A-E
- **Tagline:** "Security beneath the software."
- **Short:** "Hosts the hardware root of trust, Pluton security processor and platform power management sequencing."
- "Runs Microsoft Pluton and the TPM 2.1 hardware root of trust below the OS boundary."
- "Owns platform-wide power sequencing for AFFINITY™ profile transitions and tile-level sleep/wake."

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"OS name"**.
- PARTNER-CHECKS (TPM 2.1, Pluton versions, FIPS 140); CROSS-CHECKS "PSM expansion"
