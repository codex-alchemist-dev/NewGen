# PSM tile V2: round 3 (PQC attestation costs, power-sequencing timings, key vault)

Status: round 3, every item PROPOSED. Nothing here is decided; Francis decides. V1 points are kept: dual root (EGP + Pluton 2.1), EGP keys never leave the tile, one-way anti-rollback counters, CSME 2.0 with its own always-on power domain, TDT on the PSM tile (coordinator ruling).
Figure key: GIVEN = V1 or a decided V2 doc. CALC = derived here (inputs stated). EST = engineering estimate, not synthesised or measured. Sources are linked where read this round; "not re-read here" marks standard facts used without opening the source.

Inputs from decided docs:
- TPM 2.0 library v1.85 on PSM: ML-KEM for the Endorsement Key, ML-DSA for Attestation Keys (decided 2028 standards baseline S2, `docs/v2/intel/nodes/14A-E/tech-roster.md`). PSM-1 extends this (coordinator ruling Dec 17).
- 14A-E security additions: glitch detectors reuse HWTD sensors and alert the PSM; the alert is advisory and does not change clocks, voltages or performance (`nodes/14A-E/SECURITY.md`).
- On-package per-island regulators, C2VR body figures: over 90% efficiency, 10 A/mm², input up to 2.4 V (`nodes/14A-E/tech-roster.md` P-R1).
- 14A-E SRAM HD cell kept at 0.021 µm² (`nodes/14A-E/README.md`); Omni MIM 397 fF/µm² (18A, announced).
- Thread Director moved to 06E (Francis, Dec 15; recorded in the 14A-E roster).
- Operating range: external −55 °C to 125 °C, self-heating Tj ≤105 °C under HWTD.

New source read this round: the [NSA CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF). The 14A-E roster (S3) says the primary NSA text "has not been read yet". It has now been read here; the roster line can be updated by its owner.

---

## 1. Corrections to round 1 (my own figures)

1. **PSM-1 area.** Round 1 gave ≤0.5 mm². The sized engine in §2.3 comes to **≈0.025 mm²** (CALC on EST inputs).
2. **Parameter set.** Round 1 used ML-DSA-65 and ML-KEM-768. CNSA 2.0 requires "ML-KEM-1024 for all classification levels" and "ML-DSA-87 for all classification levels" (FAQ). V1 calls the PSM "Government deployable". Round 3 proposes the CNSA 2.0 set on every SKU: one parameter set, one engine, no SKU split.

---

## 2. Post-quantum attestation, full costs (PSM-1, PROPOSED)

### 2.1 Algorithms and sizes
| Use | Algorithm | Sizes | Source |
|---|---|---|---|
| Attestation Key, EGP tokens | ML-DSA-87 | public key 2,592 B; signature 4,627 B; private key 4,896 B | FIPS 204 (not re-read here) |
| Endorsement Key, key establishment | ML-KEM-1024 | encapsulation key 1,568 B; ciphertext 1,568 B; decapsulation key 3,168 B | FIPS 203 (not re-read here) |
| Firmware and boot signing | LMS, SHA-256/192 | CALC signature ~1.74 KB (n = 24, w = 4, tree height 20) | CNSA 2.0 FAQ: LMS "All parameters approved … LMS SHA-256/192 is recommended"; NIST SP 800-208 formulas (not re-read here) |
| Boot-up integrity hashing | SHA3-384 | — | CNSA 2.0 FAQ: SHA3-384/512 allowed "only for internal hardware functions, such as boot-up integrity checks" |
| General hashing | SHA-384 | — | CNSA 2.0 FAQ |
| Bulk cipher | AES-256 | — | CNSA 2.0 FAQ |

### 2.2 Engine: "one Keccak, one NTT" (PROPOSED)
- One Keccak-f[1600] core (one round per cycle) serves SHAKE inside ML-DSA and ML-KEM **and** SHA3-384 boot hashing. Boot hashing therefore needs no separate hash block.
- One NTT unit with 4 butterflies, switchable between the ML-DSA modulus (q = 8,380,417) and the ML-KEM modulus (q = 3,329).
- A SHA-256 core for LMS verification and legacy SHA-384 for general hashing.
- Clock: 500 MHz on the PSM's always-on domain (EST).
- Scales as cores: one engine on consumer SKUs, 2–4 engines on Xeon 500 (Eventide principle).

### 2.3 Cost table (per engine)
| Item | Figure | Basis |
|---|---|---|
| ML-DSA-87 sign | ≈70k cycles → **≈140 µs** | EST cycle count (≈15k cycles per attempt × ~3.85 expected attempts + setup) at 500 MHz |
| ML-DSA-87 verify | ≈25k cycles → **≈50 µs** | EST |
| ML-KEM-1024 encaps or decaps | **≤15 µs** | EST |
| LMS SHA-256/192 verify | ≈404 SHA-256 compressions → **≈52 µs** | CALC: 51 chains × 7.5 average steps + 21 tree hashes; 65 cycles per compression at 500 MHz |
| SHA3-384 hashing | **≈2.2 GB/s** | CALC: 832-bit rate per 24 cycles at 500 MHz |
| Engine active power | ≈15 mW | EST |
| Energy per signature | **≈2.1 µJ** | CALC: 15 mW × 140 µs |
| Signature ceiling | **≈7,100 tokens/s** per engine | CALC: 500 MHz / 70k cycles |
| Working SRAM | 48 KB → **≈0.014 mm²** | CALC: 393 kbit × 0.021 µm² / 0.6 array efficiency |
| Logic | ≈150k gates → **≈0.009 mm²** | CALC: 0.04 µm² per gate (assumed) / 0.7 utilisation |
| **Engine total** | **≈0.025 mm²** | CALC |

### 2.4 What it costs the system
- Attestation token: 4,627 B signature + ~300 B payload (PCRs, nonce, tile firmware version, as V1 lists) ≈ **4.9 KB**. Hybrid mode for legacy verifiers adds an ECDSA P-384 signature (+96 B).
- Certificate chain (device CA, EK, AK): 3 × (2,592 + 4,627 + ~300 B) ≈ **22 KB** (CALC). On a 1 Gb/s network: 0.18 ms (CALC).
- Typical load: 100 tokens/s (heavy per-app attestation) → 14 ms of engine time per second, **1.4% duty, ≈0.2 mW** average (CALC).
- Dock-fibre handshake (`../io/ROUND-3.md` §2.4): 2 signatures + 2 verifications + 1 KEM ≈ 0.4 ms of engine time (CALC); the 5 ms handshake budget is dominated by message exchange.

---

## 3. Power-sequencing timings (PROPOSED)

Rule kept from the ruling: the PSM measures and unmasks; HWTD decides power. The PSM lifts an island's regulator mask (PSM-3, proposed in round 1; no added hardware) once that island's firmware measures clean, and HWTD then powers it.

### 3.1 Cold boot: power applied to first instruction on the LP Island
| Step | Figure | Basis |
|---|---|---|
| PSM always-on regulator soft-start | ≤100 µs | EST (C2VR-class regulator) |
| Power-on reset release, ring oscillator settle | ≤20 µs | EST |
| OTP and fuse sense (keys, trims, counters) | ≤20 µs | EST |
| Crypto self-tests (AES-256, SHA-384, SHA3-384, ML-DSA-87 verify, ML-KEM-1024) | ≤200 µs | EST |
| Entropy start-up test, 1,024 samples | ≈0.1 ms at 10 Msample/s | CALC; sample count from NIST SP 800-90B start-up testing (not re-read here) |
| Key vault unwrap (PUF option, §4.2) | ≤100 µs | EST |
| Read boot firmware (PSM, CSME, HWTD, LP Island, ~4 MB) from external xSPI flash at 400 MB/s | **≈10 ms** | CALC; this step dominates |
| SHA3-384 hash, streamed with the read | hidden (2.2 GB/s > 0.4 GB/s) | CALC |
| LMS verify, ~6 images × 52 µs | ≈0.3 ms | CALC |
| HWTD director cores (06E) unmasked and powered | ≤20 µs | EST |
| LP Island unmasked; HWTD powers it | ≤20 µs | EST |
| **Total, power to first LP Island instruction** | **≈11–12 ms** | CALC sum |

Option "Fast-Fetch" (PROPOSED): firmware stored 2:1 compressed with a hardware decompressor at ≥2 GB/s cuts the flash read to ≈5 ms, so the total to **≈6–7 ms** (CALC).

Further tiles: HWTD powers each island on demand. Inrush is held by staggering islands 5 µs apart (EST), so 100 islands take 0.5 ms (CALC).

### 3.2 Resume (PSM stays on, measurements cached)
- Standby to LP Island running: cached measurement check (HMAC, V1 "Cache is protected by HMAC") ≤5 µs + regulator ≤20 µs + state restore ≤50 µs → **≤0.1 ms** (EST).
- Standby to full compute: HWTD powers compute tiles in microseconds (V1: "Powers down entire compute tiles in microseconds") → **≤1 ms** to running cores (EST, caches cold).

### 3.3 Shutdown, brown-out and tamper
- Orderly shutdown: HWTD quiesces tiles; PSM commits counters, then zeroes volatile keys. Key zeroing: 4 KB of key SRAM at 64 B per cycle at 500 MHz = **128 ns** (CALC).
- Brown-out: the PSM keeps enough local charge to finish one counter write after its input fails. Hold-up for a 10 nJ write (EST) on a 1.8 V node allowed to sag to 1.2 V needs **11 nF ≈ 0.028 mm²** of MIM (CALC: C = 2E / (V1² − V2²), 397 fF/µm²). On a 0.8 V node sagging to 0.6 V it would need 71 nF ≈ 0.18 mm², so the 1.8 V hold-up node is the proposal.
- Tamper: glitch alerts from HWTD sensors stay advisory (decided). Key zeroing fires only on a confirmed physical tamper (for example, two independent sensors agreeing), so a single advisory alert never destroys keys.
- Cold start at −55 °C: ring-oscillator jitter, and so entropy, falls in the cold. The start-up test catches a weak source; at cold the PSM extends the test to 4,096 samples (≈0.4 ms, CALC). Cold-start entropy is not characterised here.

---

## 4. Key vault and counters (PROPOSED detail on V1's vault and one-way counters)

### 4.1 One-way counters in OTP
- V1: "Firmware version numbers are locked in one-way counters on the PSM tile." V2: each counter is an OTP thermometer code (fuses can only be blown), so the counter is one-way by physics.
- Size: 512 fuses per firmware slot allows **42 years** of monthly security updates (CALC: 512 / 12), inside the 20–30-year life with margin.
- OTP and eFuse on the PSM tile is already a proposed 14A-E item (`nodes/14A-E/tech-roster.md`).

### 4.2 PUF-wrapped master keys (option)
- V1: "AES-256 master keys stored in non-volatile memory within the PSM tile." V2 keeps that and wraps the stored keys with a key derived from an SRAM physical unclonable function, so the stored copy is useless on its own.
- Cost: 2 KB of start-up SRAM plus error-correction helper data in NVM; unwrap ≤100 µs at boot (EST).
- Must come true: the PUF reproduces reliably across −55 °C to 125 °C and 30 years of ageing, which sets the error-correction strength. Not characterised here; commercial SRAM PUFs are the precedent (not re-read here).

---

## 5. Power summary (EST unless marked)

| State | Figure |
|---|---|
| Always-on floor (CSME parked, vault in retention, counters idle) | ≤15 mW (round 1) |
| PQC engine at 100 tokens/s | +≈0.2 mW average |
| PQC engine flat out | ≈15 mW |
| TDT detection cores | ≤5 mW each (round 1) |

---

## 6. Questions for the coordinator (round 3)

1. CNSA 2.0 parameter set (ML-DSA-87, ML-KEM-1024) on every SKU, or only on Xeon 500?
2. The CNSA 2.0 FAQ has now been read here. Should the 14A-E roster's S3 line be updated by its owner?
3. Fast-Fetch compressed firmware (cold boot ≈6–7 ms instead of ≈11–12 ms): take into round 4?
4. PUF-wrapped keys: wanted, given the reliability work it needs?
