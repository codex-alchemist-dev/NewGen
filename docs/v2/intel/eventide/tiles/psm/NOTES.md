REJECTED pitch (Francis, Dec 18): combined-thread work, superseded by the per-tile V2 report.

# PSM tile (Platform Security & Management, Intel 14A-E): V2 notes

Status: round 1, PROPOSED items only. Nothing here is decided. Francis decides.
Owner thread: "Design IO, Killer S1 and PSM tiles V2". Scope: docs only.
Node: Intel 14A-E (locked for good; any node change needs Francis's explicit go-ahead).

Figure key: GIVEN = stated in V1. CALC = derived here from a stated formula. EST = order-of-magnitude estimate, not measured. Precedent items cite a public source.

---

## 1. V1 framing (verbatim)

Source: `Intel/Eventide/Tile/PSM/index.html`, plus the hub (`Intel/Eventide/index.html`), `docs/v2/intel/foveros-2/SECURITY.md`, the SKU pages and the HWTD page.

- Tile headline: "Security Beneath the Software". Sub: "Security hardware that runs independent of any OS, any firmware, any attack surface — isolated in its own tile with its own power domain."
- Dual root: "The PSM tile implements a parallel dual-root architecture — EGP for Alloy OS deployments and Microsoft Pluton 2.1 for Windows compatibility."
- EGP: "Intel-developed silicon root of trust exclusive to the PSM tile for Alloy OS security models." Also: "EGP resides on the PSM tile itself with a dedicated power domain". Also: "EGP cannot be disabled, downgraded, or compromised by any host-side firmware or software attack."
- Pluton: "Microsoft Pluton 2.1 is a dedicated security processor integrated into the CPU die, operating independently of the main cores."
- Key vault: "AES-256 master keys stored in non-volatile memory within the PSM tile."
- Anti-rollback: "Firmware version numbers are locked in one-way counters on the PSM tile."
- CSME 2.0: "Intel CSME 2.0 is a discrete management processor embedded on the PSM tile." Power: "CSME operates on its own power supply, remaining active even during suspend, hibernate, or standby."
- TDT: "TDT combines a dedicated NPU (Neural Processing Unit) on the PSM tile with hardware performance monitoring." Coverage: "150+ MITRE ATT&CK Behaviors."
- Extras list: Boot Guard, CET, Key Locker, VT-d, "Intel SGX-NG (Next-Gen)", "NIST SP800-193 FPR".
- Spec table: "Compliance: vPro certified, FIPS 140-3, NIST SP800-193, EAL 3+"; "Power Domain: Dedicated; remains active in suspend/standby"; "Threat Detection: TDT: NPU + hardware performance monitoring, 150+ MITRE behaviors".
- Hub: "Intel® CSME 2.0 · Silicon Security Engine · Intel® EGP · Microsoft Pluton · vPro® · Intel 14A-E". Also: "Pluton 2.1 is also included" (on the PSM tile). Also: "Intel vPro® Yes — Xeon 500 class; HW-rooted vPro". Also: "Intel TDT AI · MITRE ATT&CK / ATLAS mapped".
- Hub, tiles on 14A-E: "vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice".
- SKU pages (all 107): every page lists "PSM", "Pluton", "TDT" and "EGP".
- `docs/v2/intel/foveros-2/SECURITY.md`: "No new hardware. The alert logic is firmware on existing telemetry." And "HWTD raises an alert to the security tile."
- HWTD page: the scheduling tile "receives telemetry from every tile".

### V1 conflicts (flagged for the coordinator, not resolved here)

1. **Where Pluton sits.** PSM page: Pluton is "integrated into the CPU die". Hub: "Pluton 2.1 is also included" in the PSM tile. Tile list: "vPro/Pluton" is a 14A-E tile. Public record: Microsoft describes Pluton as a security processor integrated into the CPU die ([Microsoft Pluton overview](https://learn.microsoft.com/windows/security/hardware-security/pluton/microsoft-pluton-security-processor)). V1 must say one place.
2. **TDT NPU on every SKU (coordinator ruling: keep on PSM tile as V1 says; i500 question logged).** TDT's NPU sits on the PSM tile. The PSM tile appears on all 107 SKUs, including the Core i500 family, which family facts say has its HNPU and LPNPU disabled. Ask which NPU TDT runs on.
3. **SGX-NG scope.** PSM page lists "Intel SGX-NG (Next-Gen)" in the all-family feature list. Family facts say SGX is Xeon 500 only. Check.
4. **vPro scope.** Hub: vPro "Yes — Xeon 500 class". PSM page says the same. SKU pages list AMT on every family. Clarify what vPro means on non-Xeon parts.
5. **Certification claims.** FIPS 140-3 Level 2, EAL 3+, NIST SP800-193 are listed. No certificate numbers appear in V1, so these are unverified claims. Do not carry them into V2 copy without certificate IDs.
6. **TDT detection claims.** "150+ MITRE ATT&CK behaviors" and "MITRE ATT&CK / ATLAS mapped" are two different mapping claims. Check that the count matches the mapping.
7. **Throttling.** The IO page gives PSM a throttling role. The HWTD page gives thermal budget to the scheduling tile. See the IO notes, conflict 4.
8. **EGP over the photonic link.** V1 does not say TME-MK covers data leaving the package. See `docs/v2/intel/foveros-2/SECURITY.md`.

---

## 2. Proposed additions (PROPOSED, product voice)

The PSM is built as scalable security cores (Eventide principle: scale through cores). Each core is a separately instanced block: one EGP root core, one CSME core, and TDT cores that scale with the number of sensor domains.

### PSM-1. Post-quantum attestation (PROPOSED)
EGP attestation tokens are signed with ML-DSA (FIPS 204) and key exchange uses ML-KEM (FIPS 203). These are public standards, published 2024.
- ML-DSA-65 signature: 3,309 bytes (public FIPS 204 figure).
- ML-DSA-65 public key: 1,952 bytes.
- ML-KEM-768 ciphertext: 1,088 bytes (public FIPS 203 figure).
- Token growth: CALC each attestation token grows by about 3.3 KB over today's token. EST ≤1 ms on-tile sign time per token, from a hardware sign engine.
- Measurement cache: the cache size grows by EST ≤16 KB to hold the larger keys.
- Area: EST ≤0.5 mm² for the PQC engine. Not synthesised.
- The PQC engine is also a top-five item in the V1 missing-tiles research (non-V2 overnight work). Not a V1 spec.
- Extends the approved 14A-E TPM PQC (coordinator ruling Dec 17). Round 2 item.

### PSM-2. Always-on floor under the chip idle rule (PROPOSED)
The CSME, EGP key vault and anti-rollback counters stay powered in standby (GIVEN). Their budget under the Francis rule:
- Always-on floor: EST ≤15 mW at idle. This is about 1.5% of the 1 W chip idle budget.
- Method: the CSME duty-cycles its management channel, and the key vault sits in retention between requests.
- Wake from retention to first attestation: EST ≤2 ms.

### PSM-3. Attestation-gated regulators (PROPOSED, zero added hardware)
Per-island regulators power up only after the EGP measurement passes. This follows the SECURITY.md zero-cost item ("per-island regulators mask power").
- Added boot time: EST ≤1 ms per island, measured at power-up.
- Added hardware: none. The gate is firmware on the existing measurement chain.

### PSM-4. HWTD sensor feed to the security tile (PROPOSED, zero added hardware)
Sensors across the chip report to HWTD, which forwards security events to the security tile. Based on SECURITY.md and Francis's sensors-everywhere direction (Dec 16).
- Event latency: CALC ≤1 µs from HWTD event to security-tile alert, EST.
- Added area: zero. The sensors already exist as HWTD telemetry.

### PSM-5. TDT as scalable detection cores (PROPOSED)
TDT detection cores, one per sensor domain (CPU, GPU, IO, memory).
- Model: a small 1-D network. CALC ~1 MMAC per 10 ms window, about 0.1 GOPS per core.
- Power per core: EST ≤5 mW.
- Detection latency: EST ≤10 ms from anomalous window to alert.
- Based on: GIVEN "150+ MITRE ATT&CK behaviors" count, checked against conflict 6 above.

### PSM-6. Anti-rollback counters with per-core banks (PROPOSED)
Each security core gets its own one-way counter bank, so one bank can fail without locking the others.
- Counter width: EST 32 bits per firmware image slot.
- Storage: EST ≤256 bytes of non-volatile memory per core.

---

## 3. Open questions for the coordinator (round 1)

1. Pluton: on the PSM tile or on the CPU die? V1 says both.
2. Which NPU runs TDT, and does it exist on i500 SKUs?
3. Keep SGX-NG on non-Xeon families, or limit it to Xeon 500?
4. Is PQC (PSM-1) wanted for round 2? It needs Francis, as it is a new engine.
5. Confirm the always-on floor figure (PSM-2) for the idle budget.

No cards go to Francis from this thread.

## 4. Francis morning list (coordinator ruling, Dec 17)
Conflicts 1, 2, 3, 5, 6, 10, 11, 12 and questions a, b, c, e, f, g go on Francis's morning list. PSM throttling is a request only; HWTD decides (PROPOSED).
