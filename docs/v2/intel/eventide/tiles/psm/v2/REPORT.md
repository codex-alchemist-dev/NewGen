# PSM tile V2 report

Per-tile V2 thread "Design PSM tile V2" (Dec 18 2026). Scope: the PSM tile only. Docs only, product voice. No page plans, no SKU pages, Umbra/Penumbra untouched.

**Status: REJECTED (Francis, Dec 18): every V2 proposal in this report (P1–P8 and all §3–§5 additions) is rejected for now. Francis-picked decisions still stand. See [V1-AUDIT.md](V1-AUDIT.md).** Items that cost performance, area or power are marked **Francis's call**. The node (Intel 14A-E) is locked and not touched.

Figure key: **GIVEN** = V1 text or a decided V2 doc. **CALC** = derived here (inputs stated). **EST** = engineering estimate, not synthesised or measured. Sources are linked where read for this report.

V1 framing, quoted word for word: [V1-FRAMING.md](V1-FRAMING.md). Earlier combined-thread work (rejected as a pitch, Dec 18, used here as material only): `../NOTES.md`, `../ROUND-3.md`, `../ROUND-4.md`. Nothing from those rounds is regressed; every figure carried over is listed in §3 with its source.

## 0. V1 technologies on the PSM tile (all kept; none superseded)

Every V2 proposal below is rejected, so nothing in V1 is superseded. Every V1 technology stays, worded as in V1. Quotes and page references: [V1-AUDIT.md](V1-AUDIT.md) §1. The only Francis-picked change is S2: Pluton's TPM gets post-quantum keys on TPM 2.0 library v1.85. That extends Pluton and does not replace it.

| V1 technology | V1 source | V2 status |
|---|---|---|
| Process node: Intel 14A-E ("Extended Mature Node", 3rd-gen RibbonFET with Backside Power Delivery) | Tile page, hub | Kept (node locked) |
| Dual Root of Trust: EGP + Microsoft Pluton 2.1, separate key stores, measurement chains and firmware binding | Tile page, hub | Kept |
| Eventide Guardian Protocol (EGP) for Alloy OS / "Eventide OS security model": on-tile AES-256 key vault in non-volatile memory, secure boot measurement chain, per-app attestation tokens, anti-rollback one-way counters, HMAC measurement cache, attestation binding (PCRs, nonces, tile firmware version), isolated from the Pluton domain | Tile page, hub | Kept |
| Microsoft Pluton 2.1, hardware "TPM 2.1": credential storage, BitLocker key isolation, Windows Hello hardware root, Windows Update firmware, physical memory attack resistance, FIPS 140-3 Level 2 | Tile page, hub | Kept; S2 PQC keys added (Francis) |
| Intel CSME 2.0 (Intel Management Engine): AMT, hardware DRM root, secure firmware loading for all tiles, own power domain that remains active in suspend, hibernate and standby | Tile page, hub | Kept |
| Silicon Security Engine: on-tile CA, FW signing | Hub | Kept |
| Intel vPro ("Platform Certified"; "mandatory for Xeon 500 class"; "HW-rooted vPro") | Tile page, hub, Xeon family | Kept |
| Intel Threat Detection Technology: dedicated NPU on the PSM tile + hardware performance monitor at line rate, 150+ MITRE ATT&CK behaviours, ATLAS mapped, ransomware, cryptojacking and supply-chain detection; can trigger breakpoints, pause execution or alert | Tile page, hub | Kept |
| Intel Boot Guard, Intel CET (shadow stack + indirect branch tracking), Intel Key Locker, VT-x/VT-d (IOMMU, DMA remapping), Intel TXT, Intel SGX-NG (Alloy OS enclaves, EGP-attested) | Tile page, hub | Kept |
| NIST SP800-193 Platform Firmware Resiliency | Tile page | Kept |
| Compliance: vPro certified, FIPS 140-3 (Level 2), NIST SP800-193, EAL 3+, "Government deployable" | Tile page | Kept |
| Firmware updates: EGP OEM signed; Pluton via Windows Update; synchronized release cycle | Tile page | Kept |
| Platform PUNIT: all-tile sleep/wake sequencing; the hub's "power control functions" | Hub | Kept |
| PSM to I/O: DMA-abuse monitoring, port hot-disable and rate limits, a dedicated encrypted channel to the I/O controller, I/O throttling with Need Technologies | I/O page | Kept |
| Use cases: enterprise fleet management, hardware-attested AI inference, secure content pipeline (DRM) | Tile page | Kept |
| SKU-page-only items (generated, lower authority): VT-rp, TME-MK; SGX and TDX on Xeon SKUs | SKU pages | Listed; scope open (family pages silent) |

V1 names no core architecture for the PSM's processors (EGP, Pluton, CSME, SSE, the TDT NPU). None is invented here.

## 0b. Corrections back to V1 (Dec 18, from the V1 audit)

These override anything below that disagrees. Item numbers match [V1-AUDIT.md](V1-AUDIT.md) §2.

- **Firmware signing (6).** The Silicon Security Engine on the PSM tile does FW signing as the "On-tile CA" (hub). CSME then verifies "All tile firmware … before execution" (tile page). The round-2 line "signed off-chip" is withdrawn.
- **Pluton (7, 8).** Pluton firmware comes only through the "Windows Update channel". EGP firmware is "OEM signed". The two roots keep "separate key stores, measurement chains, and firmware binding mechanisms", and EGP stays "Isolated from Pluton domain". No PSM chain or token spans both roots.
- **Key storage (9).** "AES-256 master keys stored in non-volatile memory within the PSM tile." The root of trust is "Dual": EGP + Pluton.
- **CSME in standby (10).** CSME "operates on its own power supply, remaining active even during suspend, hibernate, or standby". The parked/≤200 µs reading is withdrawn. Whole-PSM standby with CSME active is **≈2–3 mW** (EST, round 4 §3), not ≤0.5 mW.
- **TDT (11, 12).** "The hardware performance monitor feeds events at line rate." TDT "can trigger hardware breakpoints, pause execution, or alert the hypervisor/OS without requiring OS cooperation". It does this directly, not by request to HWTD.
- **PSM and I/O (11, 5).** On V1's I/O page, the PSM itself "can hot-disable a port or enforce stricter rate-limits in real-time" and works with Need Technologies, "dynamically throttling lower-priority I/O when the system approaches thermal limits". The PSM and the I/O controller "communicate over a dedicated, encrypted channel".
- **ATLAS (1).** "Intel TDT AI · MITRE ATT&CK / ATLAS mapped" is V1 (hub). It is not new.
- **AI attestation (2), firmware recovery (3), tile firmware checks (4).** These are V1: "Hardware-Attested AI Inference"; "NIST SP800-193 FPR … firmware recovery, rollback protection, and integrity measurement"; CSME "secure firmware loading for all other processor tiles"; and tokens include "tile firmware version".
- **Certifications (13).** As V1 states: "vPro certified, FIPS 140-3, NIST SP800-193, EAL 3+ / Government deployable"; "FIPS 140-3 Level 2".
- **AMT (14).** AMT is V1 on the tile page (CSME section, vPro requirements, spec table), the hub ("CSME 2.0 · AMT · Hardware DRM · Secure Boot") and the I/O page ("Intel vPro Active Management Technology (AMT) extends security to the I/O layer"). Only TME-MK is SKU-page-only.
- **Covered from V1 (15, 17, 19, 20).** EGP is for Alloy OS, and the dual root "eliminates vendor lock-in" across Alloy OS, Windows dual-boot and hybrid fleets. The CSME "Hardware DRM Root" and the "Secure Content Pipeline (DRM)" are kept. SGX-NG: "Secure enclaves for Alloy OS trusted applications … EGP can attest to enclave identity." Boot Guard, CET, Key Locker, VT-d and SGX-NG are as V1 lists them ("the PSM tile integrates an ecosystem of security technologies"). None is moved.
- **Tile count (23).** The hub's "12 / DISTINCT SILICON DOMAINS" is used. The 18-tile estimate is withdrawn.
- **Core i500 timings (21).** i500 has "no LP Island" ("classic always-on design"), so its end points are Compute Tile instructions (CALC on EST steps, round 4 model):
  - **Cold boot**, power applied to the first Compute Tile instruction: the same 10.84 ms through PSM start-up and firmware verify, + HWTD 0.02 ms, + Compute Tile power-up ≈0.05 ms (EST) = **≈10.9 ms**, or **≈5.9 ms** with Fast-Fetch.
  - **Resume**, wake event at the I/O tile to the first restored Compute Tile core instruction: wake detect 1 µs + HWTD 0.1 µs + Compute Tile core regulator ≈30 µs (EST; a larger rail than the LP Island's 20 µs) + core state restore ≈50 µs = **≈81 µs**.
  - If i500's "always-on design" keeps its cores powered in standby, the regulator step drops out and resume is **≈51 µs**.
  - Families with an LP Island keep ≈10.9 ms / ≈71 µs to the first LP Island instruction.

Open for Francis, no proposed answer:
- **(15)** The hub says EGP is "purpose-built for the Eventide OS security model"; the tile page says "Alloy OS".
- **(16)** The hub gives the PSM "power control functions" and "Platform PUNIT · all-tile sleep/wake sequencing", while the Thread Director tile "Handles … tile sleep/wake". Which one sequences tile sleep/wake?
- **(18)** vPro is "mandatory for Xeon 500 class" (tile page) and "Yes — Xeon 500 class" (hub), while every SKU page lists "Intel® vPro® Eligibility".
- **(22)** No family page mentions FOveros 2.0. Which families carry the photonic fabric and light tile?

---

## 1. The V2 idea

V2 headlines and taglines are not set here; that reorientation is led separately. This report adds technology and figures to the PSM tile in three directions:

1. **Quantum-safe for the whole life of the chip.** Eventide is designed for a 20–30-year life (GIVEN, Francis Dec 16). Keys signed today must still hold in 2056. So every root on the tile signs and exchanges keys with the CNSA 2.0 post-quantum set, on every SKU.
2. **Every tile proves itself.** The PSM already loads and checks firmware for "all other processor tiles" (GIVEN, CSME). V2 gives each tile its own identity and folds all of them into one signed **Mosaic Token**: one signature that proves the whole package.
3. **Light as the fingerprint and the dice.** Eventide already carries a comb laser and coherent receivers on FOveros 2.0. V2 borrows them: the package's own optical fabric becomes an unclonable fingerprint (**LightPrint**), and the vacuum noise in one receiver becomes a quantum entropy source (**QuantumSeed**).

Built the Eventide way, as scalable cores: root cores, a CSME core, PQC engines, TDT detection cores, all separately instanced and gated by HWTD.

---

## 2. Tile map (V1 blocks kept, V2 additions marked)

| Core / block | V1 | V2 (PROPOSED) |
|---|---|---|
| EGP root core | Kept: on-tile AES-256 vault, measured boot, per-app tokens, anti-rollback, HMAC measurement cache | PQC tokens (ML-DSA-87), Mosaic Token, Model Passport |
| Pluton 2.1 core | Kept: TPM 2.1, BitLocker, Hello, Windows Update | TPM 2.0 library v1.85 PQC keys (decided S2 in the 14A-E roster) |
| CSME 2.0 core | Kept: AMT, DRM root, secure firmware loading, own power domain | — (V1: remains active in suspend, hibernate and standby) |
| Silicon Security Engine | Kept: "On-tile CA · FW signing" | Issues per-tile identity certificates (Mosaic) |
| PQC engine(s) | — | "One Keccak, one NTT", masked; 1 per consumer SKU, 2–4 on Xeon 500 |
| TDT NPU | Kept: "dedicated NPU on the PSM tile" | — (V1: 150+ ATT&CK behaviours, ATLAS mapped, fed by the hardware performance monitor) |
| Platform PUNIT | Kept: "all-tile sleep/wake sequencing" | — (V1: "all-tile sleep/wake sequencing"; overlap with the TD tile open, §0b) |
| Keeper (new) | — | RTC, wake comparators, tamper sense, 4 KB key SRAM: ≈0.03 mW |
| OTP / eFuse | — (14A-E roster proposes OTP on PSM) | One-way counters as OTP thermometer codes |

---

## 3. Carried over from the earlier rounds (not regressed)

| Item | Figure | Source |
|---|---|---|
| CNSA 2.0 set on every SKU: ML-DSA-87, ML-KEM-1024, LMS SHA-256/192, SHA-384, SHA3-384 (boot only), AES-256 | — | ROUND-3 §2.1; NSA CNSA 2.0 FAQ (read) |
| ML-DSA-87 sign / verify | ≈140 µs / ≈50 µs at 500 MHz (EST) | ROUND-3 §2.3 |
| ML-KEM-1024 encaps or decaps | ≤15 µs (EST) | ROUND-3 §2.3 |
| Signature ceiling | ≈7,100 tokens/s per engine (CALC) | ROUND-3 §2.3 |
| Attestation token | ≈4.9 KB (CALC) | ROUND-3 §2.4 |
| Engine area, unmasked | ≈0.025 mm² (CALC on EST) | ROUND-3 §2.3 |
| Cold boot, power to first LP Island instruction (i500: first Compute Tile instruction) | ≈10.9 ms; Fast-Fetch ≈5.9 ms (CALC) | ROUND-4 §1, §0b |
| Resume, wake at I/O tile to LPE first instruction (i500: Compute Tile core, ≈81 µs) | ≈71 µs (CALC) | ROUND-4 §2, §0b |
| Whole-PSM standby, CSME active as V1 states | ≈2–3 mW (EST) | ROUND-4 §3, §0b |
| One-way counters, 512 fuses per slot | 42 years of monthly updates (CALC) | ROUND-3 §4.1 |
| Key zeroing, 4 KB | 128 ns (CALC) | ROUND-3 §3.3 |
| Brown-out hold-up for one counter write | 11 nF ≈ 0.028 mm² MIM on a 1.8 V node (CALC) | ROUND-3 §3.3 |
| LMS firmware-signature verify | ≈52 µs (CALC) | ROUND-3 §2.3 |
| Certificate chain (device CA, EK, AK) | ≈22 KB (CALC) | ROUND-3 §2.4 |
| Engine load at 100 tokens/s | ≈0.2 mW average (CALC) | ROUND-3 §2.4 |
| Dock-fibre session keys, derived on the PSM and loaded into the I/O tile's key slots | ≈0.4 ms of engine time per handshake (CALC) | ROUND-3 §2.4, `../io/ROUND-3.md` §2.4 |
| Tamper zeroing only when two independent sensors agree (glitch alerts stay advisory, decided) | — | ROUND-3 §3.3 |
| Fast-Fetch on by default; PUF-wrapped keys an option, off by default | — | combined-thread summary (branch claude/project-thread-5k3693) |
| PSM stays on 14A-E (no move to the 06E 0.2 V floor) | — | ROUND-4 §3.1 |
| Attestation-gated regulators, HWTD sensor feed | zero added hardware | NOTES PSM-3, PSM-4 |

---

## 4. New V2 items (all PROPOSED)

### P1. Masked PQC engine — **Francis's call (area)**
The "one Keccak, one NTT" engine from round 3, built with first-order masking against power and EM side channels, so the keys stay safe for a 30-year life in the field.
- Precedent: Caliptra's **Adams Bridge** ML-DSA-87 + ML-KEM-1024 block. Masked build (MASKING_EN=1) at 5 nm: logic 12,387 µm² + SRAM 33,500 µm² ≈ **0.046 mm²**; it adds a second NTT engine and masked SRAM ([Adams Bridge spec](https://chipsalliance.github.io/caliptra-web/docs/2.1/hardware/adams_bridge_spec.html)).
- PSM figure: EST **≤0.05 mm²** per engine on 14A-E, against ≈0.025 mm² unmasked. Delta ≈ +0.025 mm², about **0.15%** of the 17.2 mm² tile (CALC; tile area from the X9 floorplan model).
- Speed: masking roughly doubles the NTT work; with the second NTT engine the sign time stays EST ≤0.2 ms.
- Crypto agility, no added hardware: SLH-DSA (FIPS 205) runs on the same Keccak core in firmware; HQC (NIST's backup KEM, selected Mar 11 2025, final standard expected 2027 ([NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption))) is a firmware update target, not a committed spec.

### P2. Mosaic Attestation (low cost)
Every tile on the package gets its own layered identity, and the PSM signs them all at once.
- Each tile boots with a DICE identity: a unique secret in the tile's fuses, combined with the hash of the firmware it runs. Standard: TCG DICE ([DICE Attestation Architecture](https://trustedcomputinggroup.org/wp-content/uploads/DICE-Attestation-Architecture-Version-1.1-Revision-18_pub.pdf)). The Silicon Security Engine ("On-tile CA", GIVEN) issues each tile's certificate.
- The PSM collects each tile's measurement (SHA3-384, 48 B), builds a Merkle tree and signs the root once with ML-DSA-87.
- CALC for the hub's 12 silicon domains: Mosaic Token ≈ 4,627 B signature + 12 × 48 B leaves + ~300 B payload ≈ **5.5 KB, one 140 µs signature**. Twelve separate tokens would be ≈59 KB and ≈1.7 ms of engine time.
- A verifier can check one tile (Merkle path, 5 × 48 B) without seeing the rest.
- Device-side protocol: DMTF SPDM 1.4, which adds ML-KEM, ML-DSA and SLH-DSA ([SPDM 1.4 overview](https://www.dmtf.org/sites/default/files/SPDM_1.4_Features_Overview.pdf), a work-in-progress snapshot, June 2025).
- Cost: a per-tile identity secret in fuses (the 14A-E roster already proposes OTP and eFuse). Firmware for the rest.
- Why it matters: service-replaceable edge tiles (Francis, Dec 16) can be swapped, so the PSM must be able to prove which tiles are genuine. A swapped tile shows up as a new leaf, signed by the service centre's re-enrolment.

### P3. Model Passport (zero added hardware)
Extends V1's "Hardware-Attested AI Inference" use case.
- When a model is installed, the PSM hashes its weights with SHA3-384 and stores the hash in the measurement cache (V1: "Cache is protected by HMAC").
- Attestation tokens for an AI session then include the model hash, the NPU firmware hash and, where memory encryption is present, the key ID of the memory it runs in (TME-MK is listed only on the generated SKU pages; no family page names it).
- Hash time, CALC at ≈2.2 GB/s per engine: an 8B model at 4-bit weights (≈4 GB) ≈ **1.8 s once at install**; a 70B model (≈35 GB) ≈ 16 s on one engine, ≈4 s on a 4-engine Xeon 500.
- Loads then check 1 MB chunks against the stored Merkle tree as they stream, at engine idle time.

### P4. Trusted I/O for Thunderbolt 6 and PCIe 6.0 devices — **Francis's call (I/O tile area)**
- The PSM acts as the security manager for external devices (eGPU, NVMe): it reads each device's SPDM identity, checks it, and hands link keys to the I/O tile. Standards: PCIe TDISP and IDE ([Synopsys, TDISP for PCIe and CXL](https://www.synopsys.com/designware-ip/technical-bulletin/tee-device-interface-secure-protocol.html)).
- Builds on V1: "The PSM tile monitors for DMA abuse ... and can hot-disable a port or enforce stricter rate-limits in real-time." The PSM hot-disables ports and enforces rate limits directly, as V1 states.
- PSM side: firmware on the PQC engine (one ML-KEM-1024 exchange ≤15 µs per device). Cost sits on the I/O tile (link encryption engines), so it is the I/O tile thread's and Francis's call.

### P5. LightPrint: the package's optical fingerprint — **Francis's call (light-tile area)**
- A few spare interferometer structures on the FOveros 2.0 light tile, read with the comb laser and receivers that are already there. Manufacturing variation makes each package's spectrum unique; the PSM turns it into a key that is never stored.
- Precedent: Tarik et al., *Scientific Reports* 12, 15653 (2022), silicon-photonic moiré quasicrystal interferometer PUFs: 7,000-bit responses, mean inter-chip correlation 0.07 vs intra-chip 0.74–0.78, estimated cloning probability below 10⁻³⁰ ([paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9485222/)).
- Use: a second, physical root for the EGP vault wrap, alongside the SRAM PUF option (ROUND-3 §4.2). Opening the package or swapping the light tile changes the fingerprint, so a cloned package cannot answer.
- Must come true: stability from −55 °C to 125 °C and over 30 years. The paper only measured 25–30 °C, where a thermo-optic shift was absorbed by correlation. Eventide would read the spectrum at a controlled heater temperature, with error correction sized to the drift. Not characterised.
- The light tile is service-replaceable; a swap needs a signed re-enrolment through the PSM.

### P6. QuantumSeed: quantum entropy from the light already on the package — **Francis's call (light-tile area)**
- One coherent receiver lane with its signal port dark reads the vacuum noise of light against the comb's local oscillator. That noise is quantum and cannot be predicted, even by someone holding the chip.
- Precedent: Bruynsteen et al. (Ghent University-imec, DTU), integrated vacuum-fluctuation QRNG on imec's iSiPP50G silicon photonics, **100 Gbps** ([arXiv 2209.04339](https://arxiv.org/pdf/2209.04339)). Phones already ship quantum RNG chips: ID Quantique's Quantis in Samsung's Galaxy Quantum line since 2020 ([IDQ](https://www.idquantique.com/random-number-generation/applications/mobile-phones/)).
- Eventide needs far less: EST ≤10 Mb/s to reseed every DRBG on the package, so one slow lane is enough.
- It fixes a round-3 risk: ring-oscillator entropy weakens at −55 °C. Vacuum noise does not depend on temperature in the same way, so cold starts get full entropy once the light is up. The ring-oscillator source stays as the boot-time and second source; the two are mixed.
- Cost: a dark port and a slow converter on one lane; EST area small. Francis's call because it adds to the light tile.

### P7. TDT V2: detection cores (ATLAS mapping is V1)
- V1 is kept: TDT's NPU is "a dedicated NPU on the PSM tile". **Proposed reading:** it is the PSM's own engine, separate from HNPU and LPNPU. The Core i500 family page confirms "No NPU — HNPU and LPNPU both disabled"; no family page says which families carry TDT (the all-SKU listing came from generated SKU pages). Wherever TDT ships, including i500, it runs on the PSM's own NPU.
- Built as detection cores, one per sensor domain (CPU, GPU, NPU, memory, I/O, fabric), fed by the hardware performance monitor at line rate (V1). EST ≈0.1 GOPS per core, ≤5 mW each when active, all off in standby (carried from round 1).
- V1's hub says "MITRE ATT&CK / ATLAS mapped". That mapping is V1. The rejected proposal only added named targets: model-extraction query patterns and abnormal weight reads on the NPUs, watched from the same telemetry.
- Response: V1 says TDT "can trigger hardware breakpoints, pause execution, or alert". TDT does this directly, without OS cooperation, as V1 states.

### P8. 30-year resilience (zero performance cost)
- Firmware A/B images with NIST SP800-193 recovery (V1 lists SP800-193 FPR). A failed update rolls forward to the known-good image, never back below the counter.
- Counter banks per root core (round 1 PSM-6), so one worn bank never locks the other root.
- Ageing monitors on the PSM report to HWTD, as on every tile (reliability rule, Dec 16). No spare cores, no derating.

---

## 5. Headline figures (V2, PROPOSED)

| Figure | Value | Tag |
|---|---|---|
| Post-quantum signature (ML-DSA-87) | ≈140 µs (≤0.2 ms masked) | EST |
| Attestations per second, one engine | ≈7,100 | CALC |
| Whole-package proof | one ≈5.5 KB Mosaic Token, one signature | CALC |
| Cold boot to first LP Island instruction (i500: first Compute Tile instruction) | ≈10.9 ms (≈5.9 ms Fast-Fetch) | CALC |
| Resume | ≈71 µs | CALC |
| PSM standby, CSME active | ≈2–3 mW | EST |
| Security life | quantum-safe keys for the 30-year design life | GIVEN life + CNSA 2.0 |
| Quantum entropy | ≤10 Mb/s needed, 100 Gbps class shown on chip | EST / precedent |

---

## 6. What must come true

| Item | Grounded | Must come true |
|---|---|---|
| PQC engine | Standards final (FIPS 203/204/205); Adams Bridge silicon-proven design class | 14A-E density at or better than 5 nm for the area figure |
| Mosaic | TCG DICE, SPDM 1.4 | SPDM 1.4 published as final; per-tile fuse secret on every tile |
| Model Passport | SHA3-384 rate from the round-3 engine | Model stores accept a PSM-held hash |
| LightPrint | Sci Rep 2022 PUF | Stable from −55 °C to 125 °C and over 30 years with heater-held reads |
| QuantumSeed | 100 Gbps on-chip vacuum QRNG; shipping phone QRNGs | A receiver lane can be darkened without disturbing the fabric |
| TDT on i500 | V1 says the NPU is on the PSM tile | i500 carries TDT |

---

## 7. Questions for Francis (work did not stop for these; best defaults taken)

1. **Pluton: where, and on which families.** Tile page: "integrated into the CPU die"; hub: "Pluton 2.1 is also included" on the PSM tile. Family pages name Pluton only on Xeon 500 (SKU pages, generated, are not used). Default: PSM tile, on every family, as the tile page's dual-root model describes.
2. **"TPM 2.1".** No TCG spec by that name was found. Default: keep the V1 name; implement it on TPM 2.0 library v1.85 (decided S2).
3. **CSME in standby.** Settled by V1: "remaining active even during suspend, hibernate, or standby" (≈2–3 mW PSM, EST).
4. **Masked PQC engine** (P1): +≈0.025 mm². Default: proposed, not added.
5. **Trusted I/O link encryption** on the I/O tile (P4). Default: proposed, not added.
6. **LightPrint** (P5) and **QuantumSeed** (P6) on the light tile. Default: proposed, not added.
7. **Link encryption on the fibre exit** (open since Dec 16, FOveros SECURITY.md). The dock fibre already gets PSM-derived session keys (carried, §3). Default for any other fibre exit: proposed, not added.
8. **TDT "pause execution".** Settled by V1: TDT pauses directly, "without requiring OS cooperation".
9. **TDT's NPU, and whether i500 carries TDT**: the NPU is the PSM's own engine (default). Whether i500 carries TDT is open: no family page lists it.
10. **CNSA 2.0 set on every SKU** (one engine, no SKU split). Default: yes.
11. **SGX-NG scope**: tile page lists it; no family page scopes it (the Xeon-only reading came from generated SKU pages). Default: unchanged, flagged.
12. **Certifications.** Settled by V1: "vPro certified, FIPS 140-3, NIST SP800-193, EAL 3+ / Government deployable"; "FIPS 140-3 Level 2".
13. **EGP OS name** (audit 15): "Eventide OS security model" (hub) vs "Alloy OS" (tile page). No proposed answer.
14. **Tile sleep/wake owner** (audit 16): PUNIT "all-tile sleep/wake sequencing" (hub) vs the Thread Director tile's "tile sleep/wake". No proposed answer.
15. **vPro scope** (audit 18): "mandatory for Xeon 500 class" vs "vPro Eligibility" on every SKU page. No proposed answer.
16. **Photonic fabric by family** (audit 22): no family page mentions FOveros 2.0. No proposed answer.

---

## Sources read for this report
- [Caliptra Adams Bridge spec](https://chipsalliance.github.io/caliptra-web/docs/2.1/hardware/adams_bridge_spec.html)
- [NIST selects HQC (Mar 2025)](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption)
- [DMTF SPDM 1.4 features overview](https://www.dmtf.org/sites/default/files/SPDM_1.4_Features_Overview.pdf)
- [Tarik et al. 2022, silicon photonic PUFs](https://pmc.ncbi.nlm.nih.gov/articles/PMC9485222/)
- [Bruynsteen et al., 100 Gbps integrated vacuum QRNG](https://arxiv.org/pdf/2209.04339)
- [ID Quantique, QRNG in mobile phones](https://www.idquantique.com/random-number-generation/applications/mobile-phones/)
- [Synopsys, TDISP for PCIe and CXL](https://www.synopsys.com/designware-ip/technical-bulletin/tee-device-interface-secure-protocol.html)
- [TCG DICE Attestation Architecture](https://trustedcomputinggroup.org/wp-content/uploads/DICE-Attestation-Architecture-Version-1.1-Revision-18_pub.pdf) (search result; not opened)
- NSA CNSA 2.0 FAQ (read in round 3)
Slide deck: https://claude.ai/artifact/4uDVpn2Md4PktNY9cYHRXL (source in v2/report-deck/).
