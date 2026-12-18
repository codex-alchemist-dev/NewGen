# PSM tile V2: V1 framing (verbatim)

Per-tile V2 thread "Design PSM tile V2" (Dec 18 2026). This file quotes V1 word for word. Nothing here is changed by V2. Sources: `Intel/Eventide/Tile/PSM/index.html` (tile page), `Intel/Eventide/index.html` (hub), `Intel/Eventide/Tile/IO/index.html` (I/O page), the 107 SKU pages under `Intel/Eventide/SKU/`, and the X9 floorplan model on v2-docs.

## 1. Identity (tile page)

- Eyebrow: "Platform Security & Management · PSM Tile · Intel 14A-E"
- Headline: **"Security Beneath the Software"**
- Sub: "Security hardware that runs independent of any OS, any firmware, any attack surface — isolated in its own tile with its own power domain."
- Hero badges: "Intel (Primary)" · "Microsoft Pluton 2.1" · "EGP (In-House)" · "Dual / Root of Trust" · "TPM 2.1 / Microsoft Pluton" · "CSME 2.0 / Intel Management Engine" · "vPro® / Platform Certified"

## 2. Dual root of trust

- "The PSM tile implements a parallel dual-root architecture — EGP for Alloy OS deployments and Microsoft Pluton 2.1 for Windows compatibility."
- "customers can deploy Alloy OS exclusively with EGP's hardware attestation model, or maintain a Windows dual-boot with Pluton, or select a hybrid strategy. Each root maintains separate key stores, measurement chains, and firmware binding mechanisms."
- "For Xeon 500 class deployments, this dual-root model is essential. It eliminates vendor lock-in at the hardware security boundary while ensuring FIPS 140-3 and NIST SP800-193 compliance across both ecosystems."
- EGP path list: "On-tile AES-256 key vault · Secure boot measurement chain · Per-app hardware attestation tokens · Anti-rollback firmware enforcement · Isolated from Pluton domain"
- Pluton path list: "Hardware-based credential storage · BitLocker key isolation · Windows Hello hardware root · Firmware updates via Windows Update · FIPS 140-3 Level 2 certified"

## 3. EGP (Eventide Guardian Protocol)

- "Intel-developed Silicon Root of Trust"
- "EGP resides on the PSM tile itself with a dedicated power domain, executing independently of the main processor, operating system, hypervisor, or bootloader. EGP cannot be disabled, downgraded, or compromised by any host-side firmware or software attack."
- "Key Property: EGP keys never leave the PSM tile. All cryptographic operations (signing, attestation, key derivation) occur in isolated hardware."
- Core functions, verbatim titles and lines:
  - "On-Tile Key Vault": "AES-256 master keys stored in non-volatile memory within the PSM tile. Protects against physical memory attacks, DMA probes, and side-channel extraction."
  - "Secure Boot Chain": "Each bootloader, kernel, and firmware component is cryptographically measured on first execution. Deviations halt the system. Historical measurements are logged for audit."
  - "Per-App Attestation": "Applications request hardware-signed proofs of their execution environment — CPU state, loaded kernel modules, memory layout."
  - "Anti-Rollback": "Firmware version numbers are locked in one-way counters on the PSM tile. Prevents downgrade attacks; security patches cannot be reverted."
  - "Measurement Cache": "Attestation measurements are cached in EGP memory, enabling rapid proof generation without re-measuring on every request. Cache is protected by HMAC."
  - "Attestation Binding": "Attestation tokens include PCRs (Platform Configuration Registers), nonces, and tile firmware version. Prevents replay and cross-system attestation forgery."
- "Enterprise Value: EGP enables hardware-rooted supply chain verification. Container images can be signed with EGP attestation ... Ransomware and code-injection attacks fail to generate valid attestations, preventing lateral movement."

## 4. Pluton 2.1

- "Hardware TPM 2.1 for Windows Ecosystems"
- "Microsoft Pluton 2.1 is a dedicated security processor integrated into the CPU die, operating independently of the main cores."
- Capabilities: "Hardware Credential Storage", "BitLocker Key Isolation", "Windows Hello Hardware Root", "Firmware Updates via Windows Update", "Physical Memory Attack Resistance", "FIPS 140-3 Level 2 Certified".
- "Coexistence with EGP: Pluton and EGP operate independently ... This enables hybrid organizations to run mixed OS fleets on identical hardware."

## 5. CSME 2.0

- "Out-of-Band Management & Hardware DRM"
- "Intel CSME 2.0 is a discrete management processor embedded on the PSM tile. It provides out-of-band access, hardware DRM enforcement, and secure firmware loading for all other processor tiles — including compute, I/O, and memory controllers."
- AMT: "Manage the system remotely even when the OS has crashed, hung, or been powered off (as long as power is present)."
- "Secure Firmware Loading: All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME before execution."
- **"CSME Power Domain: CSME operates on its own power supply, remaining active even during suspend, hibernate, or standby. Enables wake-on-LAN, remote diagnostics, and always-available out-of-band channels."**

## 6. vPro and TDT

- "vPro is Intel's managed platform certification, mandatory for Xeon 500 class deployments."
- **"TDT combines a dedicated NPU (Neural Processing Unit) on the PSM tile with hardware performance monitoring."**
- "When anomalies are detected, TDT can trigger hardware breakpoints, pause execution, or alert the hypervisor/OS without requiring OS cooperation."
- "150+ MITRE ATT&CK Behaviors" · "Ransomware Encryption Detection" · "Cryptojacking Detection" · "Supply Chain Attack Detection" · "Hardware-Immune Detection"

## 7. Additional features (tile page list)

"Intel Boot Guard" · "Intel CET (Control-Flow Enforcement)" · "Intel Key Locker" · "VT-d (IOMMU)" · "Intel SGX-NG (Next-Gen)": "Secure enclaves for Alloy OS trusted applications ... EGP can attest to enclave identity." · "NIST SP800-193 FPR".

## 8. Spec table (verbatim rows)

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

Use cases: "Enterprise Fleet Management" · "Hardware-Attested AI Inference" ("AI models can request EGP attestation, proving they executed in a verified environment") · "Secure Content Pipeline (DRM)".

## 9. Hub (`Intel/Eventide/index.html`)

- Tag line: "Intel® CSME 2.0 · Silicon Security Engine · Intel® EGP · Microsoft Pluton · vPro® · Intel 14A-E"
- **"Eventide's Platform Security & Management tile consolidates all hardware-rooted security, management, and power control functions onto a dedicated 14A-E tile — isolating the security domain entirely from compute paths."**
- "EGP, an in-house alternative to Microsoft Pluton ... purpose-built for the Eventide OS security model. Pluton 2.1 is also included for Windows ecosystem compatibility."
- "the Silicon Security Engine handles on-tile certification authority and FW signing."
- Spec chips: "SSE: Silicon Security Engine · On-tile CA · FW signing" · "Intel vPro®: Yes — Xeon 500 class; HW-rooted vPro" · "DMA Protection: Intel VT-d · DMA remapping · CET shadow stack" · "Threat Detection: Intel TDT AI · MITRE ATT&CK / ATLAS mapped" · **"Power Management: Platform PUNIT · all-tile sleep/wake sequencing"** · "Process: Intel 14A-E"
- 14A-E tile list: "vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice"; Xeon tier: "Full Affinity + vPro + Pluton".

## 10. I/O page

- "The Eventide PSM (Power & Security Management) tile works hand-in-hand with Need Technologies to monitor CPU demand and thermal state, dynamically throttling lower-priority I/O when the system approaches thermal limits." (Note the expansion "Power & Security Management" here.)
- "PSM Coordination: The PSM tile monitors for DMA abuse (excessive memory access, latency anomalies) and can hot-disable a port or enforce stricter rate-limits in real-time."

## 10b. Family pages (these win over SKU pages: Francis, Dec 18 — "SKU pages were generated, so some of them didn't follow the intended thing. Follow the family page.")

- Core i500: "No NPU — HNPU and LPNPU both disabled"; "Compute Tile only, no LP Island, no NPU, no ZAM."
- Core Xeon 500: "The top of the Eventide stack — vPro, Pluton, full AFFINITY™." and "Full AFFINITY™ + vPro + Pluton".
- No family page mentions PSM, TDT, EGP, SGX, AMT or TME-MK. Pluton and vPro are named only on the Xeon 500 family page.

## 11. SKU pages (all 107; generated, lower authority than family pages)

- "Intel® Threat Detection Technology (TDT): NPU + hardware performance-monitor anomaly detection on the PSM tile — 150+ MITRE ATT&CK behaviors, ransomware and cryptojacking detection below the OS."
- "Microsoft Pluton 2.1: Hardware TPM 2.1 + Pluton security processor, integrated into the PSM tile as a root of trust below the OS — parallel to Alloy OS's EGP root."
- "Eventide Guardian Protocol (EGP): Intel-developed silicon root of trust for Alloy OS — on-tile AES-256 key vault, per-app hardware attestation, anti-rollback firmware enforcement."
- "Intel® Total Memory Encryption — Multi-Key: Full-memory AES-XTS encryption across ZAM and DDR6 paths, keyed per boot".
- "Intel® Trusted Execution Technology (TXT): Hardware-measured launch environment, verified against the PSM root of trust."
- Xeon 500 only: TDX, SGX ("Default max EPC size: 512 GB"), Run Sure.

## 12. Area (V2 floorplan model, not V1)

`packaging/floorplan-x9/tool-runs/round1/areas.md`: "PSM (CSME 2.0, Pluton, vPro) | 14A-E | 17.2 mm² | security + PUNIT: 14.6; SRAM/ROM: 1.0". `out/tile-node-table.md`: 19.5 mm².

## 13. V1 tensions to carry (not resolved here)

1. Pluton: "integrated into the CPU die" (tile page) vs "also included" on the PSM tile (hub). The SKU pages' "integrated into the PSM tile" is generated text and carries no weight. Family pages name Pluton only on Xeon 500, so which families carry Pluton is also open.
2. "TPM 2.1": no TCG "TPM 2.1" specification was found (search Dec 18); TCG's current library is TPM 2.0 (v1.85 adds PQC). V1 name kept; question for Francis.
3. Power role: hub gives PSM "power control functions" and "all-tile sleep/wake sequencing"; I/O page says PSM throttles I/O. Standing ruling: HWTD gates everything; PSM may only request.
4. TDT "pause execution" vs the HWTD-gates-everything rule.
5. SGX-NG scope: the tile page lists it; no family page scopes it. "SGX on Xeon 500 only" came from SKU pages (generated), so it is not a V1 fact.
6. vPro: "Xeon 500 class" (tile page, hub, Xeon family page). AMT on every SKU came from SKU pages only.
7. Certifications (FIPS 140-3 L2, EAL 3+) stated without certificate numbers.
