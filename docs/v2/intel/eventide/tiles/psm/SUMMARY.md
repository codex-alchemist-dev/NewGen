# PSM Tile V2: start here (summary for Francis)

This page sums up `NOTES.md` (round 1, PSM-1 to PSM-6), `ROUND-3.md` (PQC costs, power sequencing, key vault) and `ROUND-4.md` (boot and resume charts, idle push). Every V2 item is PROPOSED and adds to V1; none changes the tile's point. Where an open question did not need a node decision, the default taken here is marked **(default)**.

## What V1 says (kept as is)
- "Security Beneath the Software": "isolated in its own tile with its own power domain", on Intel 14A-E.
- Dual root of trust: EGP for Alloy OS and Microsoft Pluton 2.1 for Windows. EGP "cannot be disabled, downgraded, or compromised by any host-side firmware or software attack."
- AES-256 master keys in the PSM's non-volatile memory, and one-way anti-rollback counters.
- CSME 2.0 on its own supply, "remaining active even during suspend, hibernate, or standby", for wake-on-LAN, remote diagnostics and out-of-band management.
- TDT: "a dedicated NPU … on the PSM tile with hardware performance monitoring", 150+ MITRE ATT&CK behaviours.

## The V2 headline, in figures
- **Post-quantum by default.** One CNSA 2.0 engine ("one Keccak, one NTT") of ≈0.025 mm². It signs an ML-DSA-87 attestation in ≈140 µs, verifies one in ≈50 µs, runs ML-KEM-1024 in ≤15 µs and verifies LMS firmware signatures in ≈52 µs.
- **Cold boot:** the LP Island runs at ≈10.9 ms. The first keypress is accepted at ≈11.0 ms and the first pixel shows at ≈11.9 ms. Fast-Fetch brings each of these down by about 5 ms.
- **Resume ≤0.1 ms**, defined as the time from the wake event at the I/O tile to the first instruction of the restored LPE core: 71 µs. The key is accepted at 80 µs and the first scan line shows at 116 µs.
- **Standby ≤0.5 mW** with V1's always-on CSME kept reachable: the CSME wakes in ≤200 µs on a network wake.
- **Key zeroing in 128 ns.** The counters are OTP thermometer codes, one-way by physics, with 42 years of monthly updates per slot.

## Technologies
| Item | What it is | Key figures |
|---|---|---|
| PSM-1 PQC attestation | ML-DSA-87 tokens, ML-KEM-1024 key establishment, LMS firmware signing, SHA3-384 boot hashing | token ≈4.9 KB; certificate chain ≈22 KB; 7,100 signatures/s per engine; ≈0.2 mW at 100 tokens/s |
| PSM-2/round 4 always-on floor | Keeper (RTC, wake comparators, tamper sense, 4 KB key SRAM) plus a parked CSME | ≈0.03 mW keeper; ≤0.3 mW CSME retention; ≤0.5 mW total |
| PSM-3 attestation-gated regulators | The PSM unmasks an island's regulator after its firmware measures clean; HWTD powers it | no new hardware |
| PSM-4 HWTD sensor feed | Chip sensors reach the security tile through HWTD | ≤1 µs, no new hardware |
| PSM-5 TDT detection cores | One per sensor domain (CPU, GPU, IO, memory) | ≤5 mW each, ≤10 ms to alert; off in standby |
| PSM-6 per-core counter banks | One counter bank per security core | 512 fuses per slot |
| Power sequencing | Cold boot and resume tables, charted | `round4-cold-boot.png`, `round4-resume.png` |
| Brown-out hold-up | Finishes one counter write after input loss | 11 nF ≈0.028 mm² MIM on a 1.8 V node |
| PUF-wrapped master keys (option) | SRAM-PUF key wraps the stored AES-256 keys | ≤100 µs unwrap |
| Session keys for the dock fibre | Derived on the PSM and loaded into the I/O tile's key slots over V1's encrypted PSM–I/O channel | handshake ≈0.4 ms of engine time |

## Defaults taken (PROPOSED, so the work can go on)
- **CNSA 2.0 set on every SKU (default):** one parameter set, one engine, no SKU split. V1 calls the PSM "Government deployable".
- **Fast-Fetch (default on):** either 2:1 compressed firmware with a ≥2 GB/s decompressor, or 800 MB/s octal xSPI flash. Both cut the 10 ms read to about 5 ms.
- **PUF-wrapped keys (default: option, off).** It needs reliability characterisation across −55 to 125 °C and 30 years first.
- **Tamper zeroing (default):** fires only when two independent sensors agree, because glitch alerts stay advisory as decided.
- **Throttling (ruled):** the PSM may request it and HWTD decides.
- **TDT stays on the PSM tile** (ruled).
- **The PSM stays on 14A-E (default).** The 0.2 V retention floor belongs to 06E, so moving the PSM there would change V1's node. That move is not proposed.
- **14A-E roster S3 line:** left to its owner thread.

## On Francis's morning list (not settled here)
1. **Where Pluton sits.** V1 says both "integrated into the CPU die" (PSM page) and on the PSM tile (hub).
2. **TDT's NPU on Core i500.** Those SKUs have the HNPU and LPNPU disabled. Proposed reading: TDT uses its own small NPU on the PSM, so i500 keeps it.
3. **SGX-NG scope.** The PSM page lists it for all families; the SKU facts say SGX is Xeon 500 only.
4. **Certification claims** (FIPS 140-3 L2, EAL 3+, SP800-193). V1 carries no certificate IDs, so keep these out of V2 copy until it does.
5. **"CSME remaining active."** Does a parked CSME that wakes in ≤200 µs satisfy V1? If V1 means always clocked, the PSM standby figure is about 2–3 mW instead of ≤0.5 mW.
