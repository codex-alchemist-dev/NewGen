# PSM tile: verbatim V1 audit

Dec 18 2026. Francis rejected every V2 proposal for now ("this does not inspire confidence that ANY of your threads ever even analyzed their V1s"). All of P1–P8 and the round-2 items are **REJECTED**. This file re-reads V1 word for word and lists where the V2 work missed or contradicted it.

Pages re-read in full (text extracted from the committed HTML, not from memory):
- **[T]** `Intel/Eventide/Tile/PSM/index.html` (PSM tile page)
- **[H]** `Intel/Eventide/index.html` (hub)
- **[IO]** `Intel/Eventide/Tile/IO/index.html` (I/O tile page)
- **[F-xxx]** all six family pages: `Intel/Eventide/Family/{Atom500,AtomUltra500,Core500,CoreI500,CoreUltra500,CoreXeon500}/index.html`
- **[S]** all 107 SKU pages under `Intel/Eventide/SKU/` (generated; the family page wins on any conflict, per Francis)
- Partner lineage: Microsoft (Pluton). The only partner named on the PSM pages.

Decisions Francis picked himself still stand and are not re-litigated here: CNSA 2.0 PQC keys on the Pluton side (TPM 2.0 library v1.85, 14A-E roster S2), OTP/eFuse on 14A-E, the comb-fed coherent receivers and service-replaceable light tile (FOveros 2.0 N5–N7), and the 30-year life (N7).

---

## 1. V1 facts, word for word

### 1.1 Identity and framing
- [T] header: "Platform Security & Management · PSM Tile · Intel 14A-E"
- [T] headline: "Security Beneath the Software"
- [T] subhead: "Security hardware that runs independent of any OS, any firmware, any attack surface — isolated in its own tile with its own power domain."
- [T] badges: "Intel (Primary)" · "Microsoft Pluton 2.1" · "EGP (In-House)" · "Dual / Root of Trust" · "TPM 2.1 / Microsoft Pluton" · "CSME 2.0 / Intel Management Engine" · "vPro® / Platform Certified"
- [H] "Platform Security & Management · Intel 14A-E / PSM Tile / Intel® CSME 2.0 · Silicon Security Engine · Intel® EGP · Microsoft Pluton · vPro® · Intel 14A-E"
- [H] "Eventide's Platform Security & Management tile consolidates all hardware-rooted security, management, and power control functions onto a dedicated 14A-E tile — isolating the security domain entirely from compute paths."
- [IO] "The Eventide PSM (Power & Security Management) tile works hand-in-hand with Need Technologies to monitor CPU demand and thermal state, dynamically throttling lower-priority I/O when the system approaches thermal limits."
- [H] 14A-E node card: "Tiles built on 14A-E: MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic"
- [H] "TILE COUNT 12 DISTINCT SILICON DOMAINS"

### 1.2 Dual root of trust
- [T] "The PSM tile implements a parallel dual-root architecture — EGP for Alloy OS deployments and Microsoft Pluton 2.1 for Windows compatibility. This design enables enterprise flexibility: customers can deploy Alloy OS exclusively with EGP's hardware attestation model, or maintain a Windows dual-boot with Pluton, or select a hybrid strategy. Each root maintains separate key stores, measurement chains, and firmware binding mechanisms."
- [T] "For Xeon 500 class deployments, this dual-root model is essential. It eliminates vendor lock-in at the hardware security boundary while ensuring FIPS 140-3 and NIST SP800-193 compliance across both ecosystems."
- [H] "The tile implements Intel's Eventide Guardian Protocol (EGP), an in-house alternative to Microsoft Pluton providing a silicon root of trust with on-tile key management, attestation, and anti-rollback firmware validation — purpose-built for the Eventide OS security model. Pluton 2.1 is also included for Windows ecosystem compatibility."

### 1.3 EGP
- [T] EGP path: "Eventide Guardian Protocol — Intel-developed silicon root of trust exclusive to the PSM tile for Alloy OS security models." Bullets: "On-tile AES-256 key vault" · "Secure boot measurement chain" · "Per-app hardware attestation tokens" · "Anti-rollback firmware enforcement" · "Isolated from Pluton domain"
- [T] "EGP resides on the PSM tile itself with a dedicated power domain, executing independently of the main processor, operating system, hypervisor, or bootloader. EGP cannot be disabled, downgraded, or compromised by any host-side firmware or software attack."
- [T] "Key Property: EGP keys never leave the PSM tile. All cryptographic operations (signing, attestation, key derivation) occur in isolated hardware."
- [T] On-Tile Key Vault: "AES-256 master keys stored in non-volatile memory within the PSM tile. Protects against physical memory attacks, DMA probes, and side-channel extraction."
- [T] Secure Boot Chain: "Each bootloader, kernel, and firmware component is cryptographically measured on first execution. Deviations halt the system. Historical measurements are logged for audit."
- [T] Per-App Attestation: "Applications request hardware-signed proofs of their execution environment — CPU state, loaded kernel modules, memory layout. Proves integrity to remote verifiers."
- [T] Anti-Rollback: "Firmware version numbers are locked in one-way counters on the PSM tile. Prevents downgrade attacks; security patches cannot be reverted."
- [T] Measurement Cache: "Attestation measurements are cached in EGP memory, enabling rapid proof generation without re-measuring on every request. Cache is protected by HMAC."
- [T] Attestation Binding: "Attestation tokens include PCRs (Platform Configuration Registers), nonces, and tile firmware version. Prevents replay and cross-system attestation forgery."
- [T] "Enterprise Value: EGP enables hardware-rooted supply chain verification. Container images can be signed with EGP attestation, proving they ran in the declared environment."

### 1.4 Pluton
- [T] Pluton path: "Microsoft Pluton 2.1 — hardware TPM 2.1 integrated into the CPU die for native Windows security posture." Bullets: "Hardware-based credential storage" · "BitLocker key isolation" · "Windows Hello hardware root" · "Firmware updates via Windows Update" · "FIPS 140-3 Level 2 certified"
- [T] "Microsoft Pluton 2.1 is a dedicated security processor integrated into the CPU die, operating independently of the main cores."
- [T] "Physical Memory Attack Resistance: Pluton memory is isolated from the main processor and RAM."
- [T] "Coexistence with EGP: Pluton and EGP operate independently. … Both can coexist on the same physical system, each with its own measurement chains and key stores."
- [H] "Microsoft Pluton / Pluton 2.1 · Hardware TPM 2.1"
- [S] (generated) "Hardware TPM 2.1 + Pluton security processor, integrated into the PSM tile as a root of trust below the OS — parallel to Alloy OS's EGP root."

### 1.5 CSME 2.0 and the Silicon Security Engine
- [T] "Intel CSME 2.0 is a discrete management processor embedded on the PSM tile. It provides out-of-band access, hardware DRM enforcement, and secure firmware loading for all other processor tiles — including compute, I/O, and memory controllers."
- [T] AMT: "Manage the system remotely even when the OS has crashed, hung, or been powered off (as long as power is present)."
- [T] Hardware DRM Root: "CSME enforces DRM policies for protected content — 4K video playback, license validation, codec restrictions."
- [T] Secure Firmware Loading: "All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME before execution."
- [T] CSME Power Domain: "CSME operates on its own power supply, remaining active even during suspend, hibernate, or standby. Enables wake-on-LAN, remote diagnostics, and always-available out-of-band channels."
- [H] "The CSME 2.0 provides out-of-band management (Intel AMT), hardware DRM, and secure boot chain, while the Silicon Security Engine handles on-tile certification authority and FW signing."
- [H] "SSE / Silicon Security Engine · On-tile CA · FW signing"

### 1.6 vPro and TDT
- [T] "vPro is Intel's managed platform certification, mandatory for Xeon 500 class deployments. It bundles AMT, hardware virtualization, and threat detection."
- [H] "Intel vPro® / Yes — Xeon 500 class; HW-rooted vPro"
- [F-CoreXeon500] "The top of the Eventide stack — vPro, Pluton, full AFFINITY™." and "Full AFFINITY™ + vPro + Pluton, up to 2,000W docked"
- [S] (generated) "Intel® vPro® Eligibility" on all 107; "Hardware-rooted manageability and security platform for business-class systems." (101 SKUs) and "Hardware-rooted vPro for Xeon-class manageability and fleet security." (6 Xeon SKUs)
- [T] "TDT combines a dedicated NPU (Neural Processing Unit) on the PSM tile with hardware performance monitoring. It continuously observes processor activity — cache behavior, memory access patterns, execution timing"
- [T] "The hardware performance monitor feeds events at line rate. When anomalies are detected, TDT can trigger hardware breakpoints, pause execution, or alert the hypervisor/OS without requiring OS cooperation."
- [T] "150+ MITRE ATT&CK Behaviors" · "Ransomware Encryption Detection" · "Cryptojacking Detection" · "Supply Chain Attack Detection" · "Hardware-Immune Detection"
- [H] "Threat Detection / Intel TDT AI · MITRE ATT&CK / ATLAS mapped"
- [T] vPro requirements: "Active Management Technology (AMT)" · "VT-x & VT-d" · "Intel Trusted Execution Technology" · "Control-Flow Enforcement Technology (CET)" · "Threat Detection Technology: NPU-assisted anomaly detection."

### 1.7 Additional features, spec table, use cases
- [T] "Beyond EGP, Pluton, CSME, and TDT, the PSM tile integrates an ecosystem of security technologies": Intel Boot Guard ("UEFI firmware is cryptographically signed by Intel"), Intel CET, Intel Key Locker, VT-d (IOMMU), Intel SGX-NG ("Secure enclaves for Alloy OS trusted applications. … EGP can attest to enclave identity."), NIST SP800-193 FPR ("Ensures firmware recovery, rollback protection, and integrity measurement against firmware attacks.")
- [T] Spec table: Key Storage "On-tile non-volatile memory, AES-256 / Hardware isolated"; Attestation "EGP: Per-app hardware attestation tokens; Pluton: TPM 2.1 PCRs / Real-time capable"; Boot Security "Measured boot, Intel Boot Guard, anti-rollback counters / NIST SP800-193 compliant"; Cryptography "Intel Key Locker, CET, SGX-NG, VT-d, Boot Guard / FIPS 140-3 Level 2"; Power Domain "Dedicated; remains active in suspend/standby / Always-on capable"; Compliance "vPro certified, FIPS 140-3, NIST SP800-193, EAL 3+ / Government deployable"; Firmware Updates "EGP: OEM signed; Pluton: Windows Update channel / Synchronized release cycle"
- [T] Use case "Hardware-Attested AI Inference": "AI models can request EGP attestation, proving they executed in a verified environment. Supply chains and compliance audits can validate that sensitive AI models ran on genuine, uncompromised hardware with no unauthorized modifications."
- [H] "DMA Protection / Intel VT-d · DMA remapping · CET shadow stack"; "Power Management / Platform PUNIT · all-tile sleep/wake sequencing"
- [H] Thread Director tile: "Handles 5-class core arbitration, tile sleep/wake, GPU escalation, NPU offload decisions, and thermal budget allocation — all in hardware, at sub-100ns latency."

### 1.8 PSM on the I/O page
- [IO] "The PSM tile monitors for DMA abuse (excessive memory access, latency anomalies) and can hot-disable a port or enforce stricter rate-limits in real-time."
- [IO] "The PSM tile and I/O Controller communicate over a dedicated, encrypted channel, enabling out-of-band threat detection, remote diagnostics, and secure port management even when the main OS is offline."

### 1.9 Families (these win over SKU pages)
- [F-CoreI500] "A conventional high-clock CPU tier — Compute Tile only, no LP Island, no NPU, no ZAM." · "No Low Power Island — classic always-on design"
- [F-Core500] "LP Island only" · [F-Atom500] "The Eventide architecture in a phone SoC — LP Island, Arc Druid, 2DKanvas, Thread Director — with no Compute Tile, no Elementalist, and no Kache Kore."
- No family page mentions PSM, EGP, CSME, AMT, TDT, SGX or TME-MK. Pluton and vPro appear only on the Xeon 500 family page. No family page mentions FOveros 2.0 or photonics.
- [S] (generated, lower authority) every SKU lists EGP, Pluton 2.1, AMT, TDT, TXT, VT-rp, Key Locker, CET, Boot Guard, TME-MK ("across ZAM and DDR6 paths", which cannot be right on LPDDR6X Atom); Intel SGX and TDX on the 6 Xeon SKUs only.

---

## 2. Where V2 missed or contradicted V1

**Re-proposed V1 as new**
1. **P7 "ATLAS coverage"** was pitched as new. The hub already says "Intel TDT AI · MITRE ATT&CK / ATLAS mapped".
2. **P3 Model Passport** largely restates V1's "Hardware-Attested AI Inference" use case ("AI models can request EGP attestation…"). Only the weight hash at install was new.
3. **P8 30-year resilience**: firmware recovery and rollback protection are V1's "NIST SP800-193 FPR … Ensures firmware recovery, rollback protection, and integrity measurement".
4. **P2 Mosaic** overlaps V1: CSME already verifies "All tile firmware" before execution, the SSE is the "On-tile CA", and tokens already carry "tile firmware version". Only the per-tile DICE identity and the single combined signature were new.
5. **P4 Trusted I/O** builds on a V1 feature the report did not cite: the "dedicated, encrypted channel" between the PSM and the I/O controller.

**Contradicted V1**
6. **Firmware signing.** ROUND-2 says "The boot path never signs. Firmware is signed off-chip; the PSM only verifies." The hub gives the SSE "On-tile CA · FW signing". The off-chip HSM / LMS-state design ignores on-tile FW signing.
7. **Pluton firmware.** ROUND-2 puts Pluton images in one dual LMS + ML-DSA-87 signed boot chain. V1 says "Pluton: Windows Update channel" and "Each root maintains separate … firmware binding mechanisms".
8. **One signature for both roots.** Mosaic has "the PSM" sign one Merkle root. V1 says EGP is "Isolated from Pluton domain" with "separate key stores, measurement chains". The report never said which root signs, or kept the chains apart.
9. **Key storage.** LightPrint was framed as "a key that is never stored" and a "second, physical root". V1 stores "AES-256 master keys … in non-volatile memory within the PSM tile" and is a "Dual" root. A third root changes the identity.
10. **Standby.** The default "parked, reachable in ≤200 µs, PSM ≤0.5 mW" contradicts "remaining active even during suspend, hibernate, or standby" and "Dedicated; remains active in suspend/standby / Always-on capable". It should never have been the default.
11. **TDT response.** "Pause execution" was reread as a request to HWTD. V1 says TDT can "pause execution … without requiring OS cooperation". On the I/O page, the PSM itself throttles I/O and "can hot-disable a port or enforce stricter rate-limits in real-time". The rule "PSM may only request throttling" conflicts with V1 and needs Francis.
12. **TDT input.** The detection cores were "fed by HWTD telemetry". V1: "The hardware performance monitor feeds events at line rate."
13. **Certifications.** The default was to "keep them out of V2 copy until IDs exist". V1 states "vPro certified, FIPS 140-3, NIST SP800-193, EAL 3+ / Government deployable" and "FIPS 140-3 Level 2". That default dropped V1 content.
14. **AMT "only on SKU pages".** I told the coordinator (PR 785 summary) that AMT appears only on SKU pages. That is wrong: AMT is on the tile page (CSME section, vPro requirements, spec table), the hub ("CSME 2.0 · AMT") and the I/O page. Only TME-MK is SKU-only.

**Missed entirely**
15. **Alloy OS.** The report never says EGP exists for Alloy OS, or that the dual root is there to remove vendor lock-in and allow dual boot and mixed fleets. The hub calls it "the Eventide OS security model", the tile page "Alloy OS". This naming tension was never logged.
16. **"Power control functions" and Need Technologies.** The hub gives the PSM "power control functions", and the I/O page has it "dynamically throttling lower-priority I/O" with Need Technologies. Neither is covered. The overlap between the hub's PUNIT ("all-tile sleep/wake sequencing") and the Thread Director tile ("tile sleep/wake") was never logged as a V1 tension.
17. **Hardware DRM root and the Secure Content Pipeline.** Marked "Kept" and never examined.
18. **vPro scope.** The report never said vPro is "mandatory for Xeon 500 class" (tile page, hub, Xeon family). The SKU pages' "vPro Eligibility" on every SKU was not checked against that.
19. **SGX-NG.** V1 ties it to Alloy OS ("EGP can attest to enclave identity"). The report only asked about scope.
20. **Key Locker, CET, VT-d, TXT and Boot Guard** are listed as PSM-integrated. Their split between the PSM tile and the CPU was never addressed.

**Family facts not applied**
21. **i500 has "no LP Island".** The cold boot ("to first LP Island instruction", ≈10.9 / 10.6 ms) and resume ("to LPE first instruction", ≈71 µs) figures were stated for every SKU. On i500 they have no defined endpoint.
22. **Light-tile items on every family.** LightPrint and QuantumSeed assume the comb-fed receivers. No V1 family page mentions FOveros 2.0. Whether Atom (phone SoC) and Core 500 carry the light tile was never checked.
23. **Tile count.** The report used 18 tiles, an estimate. The hub states "12 / DISTINCT SILICON DOMAINS", and the SKU line names nine 14A-E-class tiles including the PSM.

**Fine as V1 says (checked, no change)**
- 14A-E node; "TPM 2.1" name kept (no such TCG spec exists, noted); CSME firmware loading for all tiles; one-way anti-rollback counters; HMAC measurement cache; 150+ ATT&CK behaviours; DMA hot-disable as a PSM action.

The V1 technology roster (every V1 item, status kept or superseded) is now §0 of [REPORT.md](REPORT.md), per Francis (Dec 18): all docs carry their V1 technologies unless superseded.

## 3. Status (Dec 18)
All 23 points are corrected back to V1 in [REPORT.md](REPORT.md) §0b and inline (coordinator, Dec 18). Items 15, 16, 18 and 22 are open for Francis with no proposed answer. The "PSM may only request throttling" rule was a coordinator ruling, not Francis's, so V1 wins.
