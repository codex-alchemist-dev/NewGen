# Dossier 08 — PSM Tile (Platform Security & Management)

Source: `main` @ e240fba. `Tile_PSM.txt`, `HUB.txt:1344-1380`, catalog `psm`.

## 1. What it is
A **14A-E** tile that holds every hardware root of trust and management engine: EGP (Eventide Guardian Protocol, Intel's in-house root of trust for NewGen's own OS), Microsoft Pluton 2.1 (Windows), CSME 2.0 (AMT, DRM, secure boot), Silicon Security Engine, vPro, TDT threat detection, and — per hub and catalog — platform power sequencing (PUNIT).

## 2. V1 framing — verbatim
| Where | Text |
|---|---|
| Eyebrow | "Platform Security & Management · PSM Tile · Intel 14A-E" |
| Headline | "Security Beneath the Software" |
| Lede | "Security hardware that runs independent of any OS, any firmware, any attack surface — isolated in its own tile with its own power domain." |
| Partner chips | "Intel (Primary)" · "Microsoft Pluton 2.1" · "EGP (In-House)" |
| Stats | "Dual Root of Trust" · "TPM 2.1 Microsoft Pluton" · "CSME 2.0 Intel Management Engine" · "vPro® Platform Certified" |
| Section heads | "Dual Root of Trust Architecture" · "Eventide Guardian Protocol (EGP)" · "Microsoft Pluton 2.1" · "Intel Converged Security & Management Engine (CSME 2.0)" · "Intel vPro & Threat Detection Technology (TDT)" · "Additional Security Features" · "PSM Tile Specification" · "Key Use Cases" |
| Key line | "EGP cannot be disabled, downgraded, or compromised by any host-side firmware or software attack." / "EGP keys never leave the PSM tile." |
| Hub (`HUB.txt:1345-1360`) | "PSM Tile" / "Intel® CSME 2.0 · Silicon Security Engine · Intel® EGP · Microsoft Pluton · vPro® · Intel 14A-E" / "…an in-house alternative to Microsoft Pluton providing a silicon root of trust with on-tile key management, attestation, and anti-rollback firmware validation — purpose-built for the **Eventide OS** security model. Pluton 2.1 is also included for Windows ecosystem compatibility…" |
| Catalog | tagline "Security beneath the software."; "Owns platform-wide power sequencing for AFFINITY™ profile transitions and tile-level sleep/wake." |

## 3. Specs
| Item | Value |
|---|---|
| Roots of trust | EGP + Pluton 2.1 ("parallel dual-root") |
| EGP functions | on-tile AES-256 key vault (NVM) · measured secure boot · per-app attestation tokens · anti-rollback (one-way counters) · measurement cache (HMAC) · attestation binding (PCRs, nonces, FW version) |
| Pluton | "Pluton 2.1 · Hardware TPM 2.1"; BitLocker, Windows Hello, Windows Update firmware, FIPS 140-3 L2 |
| CSME 2.0 | AMT, hardware DRM root, secure firmware loading for all tiles, own power domain (wake-on-LAN) |
| SSE (hub only) | "Silicon Security Engine · On-tile CA · FW signing" |
| vPro | "mandatory for Xeon 500 class"; hub "Yes — Xeon 500 class; HW-rooted vPro" |
| TDT | "a dedicated NPU (Neural Processing Unit) on the PSM tile" + HW perf monitoring; "150+ MITRE ATT&CK behaviors"; hub "Intel TDT AI · MITRE ATT&CK / ATLAS mapped" |
| Extra | Boot Guard, CET, Key Locker, VT-d, SGX-NG, NIST SP800-193 FPR, TXT |
| Compliance | vPro, FIPS 140-3, NIST SP800-193, EAL 3+ |
| Power domain | dedicated; active in suspend/standby |
| Hub-only | "DMA Protection Intel VT-d · DMA remapping · CET shadow stack"; "Power Management Platform PUNIT · all-tile sleep/wake sequencing" |
| Families | Xeon 500: "Full Affinity + vPro + Pluton" |

## 4. Connections
I/O tile (DMA abuse monitoring, port hot-disable, encrypted AMT channel), Thread Director/AFFINITY (power sequencing per catalog/hub), every tile's firmware (CSME signs/loads), HNPU/LPNPU (none — PSM has its own TDT NPU), BionzXR/MFX (DRM).

## 5. Lineage
Intel ME/CSME, Pluton (first in Meteor Lake/Lunar Lake era client chips), vPro, TDT (real Intel tech that uses the GPU/NPU).

## 6. Inconsistencies & errors
1. **OS name drift**: tile page "**Alloy OS**"; hub "**Eventide OS**"; AFFINITY "**NewGen's custom OS**". One OS or three names?
2. **Power management missing from the tile page**: hub (PUNIT) and catalog (AFFINITY power sequencing) give PSM the power role; the page is security-only. The I/O page even expands PSM as "**Power** & Security Management".
3. **Pluton "integrated into the CPU die"** — contradicts its own placement on the PSM tile.
4. **A hidden NPU**: TDT uses "a dedicated NPU on the PSM tile" — never counted in the 344 TOPS or anywhere else.
5. **"FIPS 140-3 Level 2… for classified"** — Level 2 is not a classified-information certification (real-world; check before fixing).
6. **"TPM 2.1"** — the TCG TPM spec family is 2.0 (with library revisions); verify whether a "2.1" exists before keeping it.
7. vPro scope: "mandatory for Xeon 500"; unclear whether Core Ultra 500 gets vPro. Same for Pluton (Xeon card lists it as a feature).
8. **SSE** appears only on the hub, not on the tile page.

## 7. Derived
- Catalog box 4.2×5.0 ×1.96 ≈ 41.2 mm².

## 8. Open questions
1. One OS name (Alloy OS / Eventide OS / NewGen OS)?
2. Does PSM own power (PUNIT) or does Thread Director?
3. Keep the TDT NPU and count it?
4. Which families get vPro, Pluton, EGP?

## Web-check addendum (Dec 15 night)
There is no "TPM 2.1". TCG has one TPM 2.0 Library spec with revisions (v1.84 by March 2025; v1.85 adds ML-KEM/ML-DSA post-quantum) ([Wikipedia](https://en.wikipedia.org/wiki/Trusted_Platform_Module)). For a 2028 product, "TPM 2.1" can stand as a future name, but a grounded alternative is "TPM 2.0 (rev 1.85+, post-quantum)". Francis's call. FIPS 140-3 L2 scope is still unverified.
- **FIPS 140-3 scope:** Wikipedia (FIPS 140) says validated modules are "required by the United States Government for all **unclassified** uses of cryptography". Level 2 adds tamper-evidence and role-based authentication ([Wikipedia: FIPS 140](https://en.wikipedia.org/wiki/FIPS-140)). Classified use goes through separate NSA programs. So V1's "Level 2 … for classified" is wrong in real-world terms (§6.5 confirmed). A grounded V2 line is "FIPS 140-3 Level 2 validated cryptography for government (unclassified) use", or a higher level if Francis wants a stronger claim.
