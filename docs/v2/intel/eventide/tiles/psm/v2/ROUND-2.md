# PSM tile V2, round 2: answers to the coordinator's six challenges

**REJECTED (Francis, Dec 18): every proposal in this round is rejected for now. See [V1-AUDIT.md](V1-AUDIT.md).**

Status: every item is PROPOSED. Figure key as in REPORT.md: **GIVEN** = V1 text or a decided doc; **CALC** = derived here, inputs stated; **EST** = engineering estimate, not synthesised or measured. Engine clock is 500 MHz on the PSM's always-on domain (EST, round 3) throughout.

---

## 1. What "≈140 µs" is, and the cold-boot chain hidden under the flash read

### 1.1 The figure
- **≈140 µs is one ML-DSA-87 *sign*** on one PQC engine at 500 MHz, unmasked: ≈70k cycles (EST: ≈15k cycles per attempt × ≈3.85 expected attempts + setup). The masked engine (REPORT P1) is ≤0.2 ms (EST).
- **ML-DSA-87 verify:** ≈25k cycles = ≈50 µs. **LMS SHA-256/192 verify:** ≈404 SHA-256 compressions × 65 cycles = ≈52 µs (CALC).
- **Corrected to V1 (Dec 18):** the Silicon Security Engine on the PSM tile does FW signing as the "On-tile CA" (hub); CSME verifies all tile firmware before execution. The original "signed off-chip" line is withdrawn.

### 1.2 Signed manifests instead of signed images (PROPOSED: "Shadow Verify")
Round 3 verified each image after reading it, which left ≈0.3 ms of signature checks on the critical path. V2 changes the order:

1. Each firmware image ships with a small **manifest**: the SHA3-384 hash of every 64 KB chunk of the image, plus version and target tile. 4 MB of firmware = 64 chunks × 48 B ≈ **3 KB of manifests** in total (CALC).
2. The manifests are signed (§2) and are read from flash **first**: 3 KB at 400 MB/s = 7.5 µs (CALC).
3. Signature checks on the manifests run while the images stream in behind them. Each 64 KB chunk is hashed as it arrives (Keccak at ≈2.2 GB/s vs 0.4 GB/s flash, round 3) and compared with its manifest entry.
4. A tile's regulator ramp starts as soon as its manifest passes, with the tile held in reset and its isolation clamps closed. Reset is released (the "unmask") when its last chunk matches. HWTD still decides power: it ramps the island on the PSM's request.

### 1.3 Cold-boot chain (EST image count; corrected Dec 18: the hub states 12 silicon domains, and Pluton firmware is not in this chain: V1 updates it only via the "Windows Update channel" with its own firmware binding)

| Work | Engine time | On the critical path? |
|---|---|---|
| 24 manifest signature checks, dual-signed (LMS 52 µs + ML-DSA-87 50 µs each, §2) | 24 × 102 µs = **2.45 ms** | No: runs under the 10 ms flash read |
| Chunk hashing, 4 MB at 2.2 GB/s | **1.8 ms** of Keccak time | No: streams with the read |
| First manifest check before any image is trusted | 102 µs | No: the flash read of image 1 continues meanwhile; image 1 is only *released* after it |
| Last chunk hash after its last byte arrives | 1 Keccak block, 24 cycles = **48 ns** | Yes |
| **Added boot time from all signature work** | | **≈0.05 µs** (CALC) |

Result (i500: first Compute Tile instruction, REPORT §0b): power to the first LP Island instruction drops from ≈10.9 ms to **≈10.6 ms** (CALC: round 3's 0.3 ms LMS step leaves the critical path), and to **≈5.6 ms** with Fast-Fetch. The engine is busy ≈4.3 ms of the 10 ms read, so one engine is enough; Xeon 500's extra engines (REPORT P1) take it to ≈1.1 ms each.

Must come true: the self-tests (≈0.2 ms) and entropy start-up (≈0.1 ms) finish before the first manifest check; they run while the first 7.5 µs of manifests and the first image chunks are read, so they do (CALC).

---

## 2. Firmware signing: LMS state, and why ML-DSA rides along

### 2.1 Why LMS stays
The CNSA 2.0 FAQ (read in round 3) lists LMS and XMSS for software and firmware signing, with LMS SHA-256/192 recommended. Hash-based signatures rest only on the hash function, which suits a root that must hold for 30 years.

### 2.2 The state problem is the signer's, not the chip's
- LMS **verification is stateless**. The chip never holds an LMS private key, so it has no state to lose or reuse.
- State reuse can only happen at the signing site. SP 800-208 "does not permit export of private key material from cryptographic modules" ([RFC 10033](https://www.rfc-editor.org/rfc/rfc10033.html), Sep 2026, summarising SP 800-208), so the signing keys live in hardware security modules (HSMs).
- **Proposed signing setup:** an HSS two-level tree. A root HSM signs only the root nodes of subordinate trees, one subordinate tree per signing HSM (the distributed multi-tree approach in RFC 10033 / SP 800-208). No state is ever copied between HSMs, so a backup HSM can never reuse an index. Each subordinate HSM reserves OTS indices in blocks written to non-volatile memory before use (RFC 10033 §5.9).
- Capacity: one subordinate tree of height 20 = 2²⁰ ≈ 1.05 M signatures. Need for 30 years: 24 images × 12 updates a year × 30 years = **8,640 signatures** (CALC), so one tree lasts 120 lifetimes.

### 2.3 On-chip guard against a reused index (zero added hardware): "Leaf Ratchet"
- The PSM stores, per signing key, the highest LMS leaf index q it has accepted, in its non-volatile memory, MAC-protected and bound to the anti-rollback counter.
- A manifest is accepted only if its q is **higher** than the stored value. A forger who obtained two signatures on the same leaf can only forge at that old q, which the chip already refuses.
- Storage: 20 bits per key; 8 keys = 20 bytes (CALC).

### 2.4 Dual signature, LMS + ML-DSA-87
- Each manifest carries both signatures; both must verify. LMS meets CNSA 2.0's firmware rule; ML-DSA-87 covers a hash-function break that LMS alone would not survive, and is the format partners already use for other PQC signing.
- Cost: +4,627 B per manifest (×24 = 111 KB of flash, CALC) and +50 µs engine time per image, all inside the §1.3 shadow.
- **Default: dual.** "ML-DSA only" would drop the stateful signer but miss CNSA 2.0's firmware rule; "LMS only" saves 111 KB of flash. Open decision.

---

## 3. LightPrint (optical fingerprint): error rate, helper data, entropy, repair

### 3.1 Raw error rate
- Precedent intra-chip correlation 0.74–0.78 at 25–30 °C (Tarik et al. 2022). For sign-binarised Gaussian bins, bit error rate = arccos(ρ)/π: **ρ = 0.76 → 22.5% raw BER** (CALC). Different chips: ρ = 0.07 → 47.8%, close to the ideal 50% (CALC).
- 22.5% at room temperature is too noisy to use as-is, and −55 °C to 125 °C would be worse. Three steps bring it down (all EST until measured):
  1. **Heater-held read.** The PUF structures sit on an undercut island with a micro-heater, held at 135 °C (above the 125 °C maximum) for the ≈1 ms read. Ambient then no longer moves the spectrum.
  2. **Differential readout.** Each PUF spectrum is read against a reference interferometer on the same island. Comb laser wavelength drift, or a different laser after repair, shifts both spectra equally and cancels.
  3. **Dark-bit masking.** At enrolment the PSM keeps only the 25% of bins with the largest margin. The helper data stores their positions, not their values.
- **Design target after the three steps: ≤2% BER over 30 years** (EST, the must-come-true).

### 3.2 Helper data and key budget (code-offset fuzzy extractor)
- Code: BCH(255, 91, t = 25). At 2% BER, block failure = **2.0 × 10⁻¹¹** (CALC, binomial tail).
- Leak: 255 − 91 = 164 bits per block. With an entropy rate h per kept bit, remaining entropy per block = 255h − 164 (CALC).
  - h = 0.9 → 65 bits per block → **4 blocks** for a 256-bit key: 1,020 kept bits = 4,080 raw bits (CALC).
  - h = 0.8 → 40 bits per block → **7 blocks**: 1,785 kept bits = 7,140 raw bits (CALC).
- Proposal: **two PUF structures** (≈14,000 raw bits) so the h = 0.8 case fits with margin. The corrected bits are hashed with SHA3-384 and cut to the 256-bit wrap key.
- Lifetime failure: ≤7 blocks × 2 × 10⁻¹¹ per read; at 10 reads a day for 30 years (≈110,000 reads), **≈1.5 × 10⁻⁵** (CALC). A failed read is retried with fresh noise, squaring it to ≈10⁻¹⁰ per life.
- Must come true: h and the 2% BER are measured on a population of parts (entropy estimated with SP 800-90B-style methods), and bin reliability does not depend on the bin's value, so the mask positions leak nothing.

### 3.3 Repair
- LightPrint is one of two wraps on the key vault, never the only one. The other is the SRAM PUF on the PSM (round 3 option) or the OTP-held key.
- **Comb laser drift or replacement:** cancelled by the differential readout (§3.1 step 2); no re-enrolment.
- **Light tile replaced (the PUF structures go with it):** the old LightPrint is gone by design. A signed service command lets the PSM unwrap with the second factor and re-wrap with the new light tile's fingerprint. Without that command, a swapped light tile shows up as a different package.

---

## 4. QuantumSeed (quantum randomness): rate, health tests, conditioning, fallback

| Item | Figure | Basis |
|---|---|---|
| Sampling | 10 Msample/s × 8 bits from one dark receiver lane | EST |
| Min-entropy per sample | **2 bits** (design floor) | Precedent 2.01 bits unequalised, up to 5.09 with equalisation (Bruynsteen et al.) |
| Raw min-entropy rate | **20 Mb/s**, 2× the ≤10 Mb/s need | CALC |
| Health test 1 | SP 800-90B Repetition Count Test on raw samples | standard |
| Health test 2 | SP 800-90B Adaptive Proportion Test, window 512 samples | standard |
| Health test 3 (quantum check) | Every 1 ms, compare the noise variance with the local oscillator on and briefly blanked. Clearance must stay ≥10 dB (precedent shows up to 28 dB). A weak or dead laser fails this test before the output degrades. | EST |
| Conditioning | SHA3-384 over 768 bits of raw min-entropy → 384 full-entropy bits (2:1) | SP 800-90B vetted conditioner |
| Output | Reseeds the PSM's CTR_DRBG (AES-256) and every Secure Key DRBG on the package | SP 800-90A |

**Fallback when HWTD power-cuts the light tile:**
1. The PSM's ring-oscillator TRNG (always on the PSM domain, round 3) keeps feeding the DRBG; this is the boot-time source anyway.
2. A **4 KB conditioned-entropy reservoir** in the keeper SRAM, filled whenever the light tile is up, gives 85 reseeds of 384 bits (CALC) with no source running.
3. When the light tile wakes, QuantumSeed refills the reservoir first.
4. A failed health test on either source drops it from the mix; if both fail, key generation stops and the PSM raises an alert to HWTD and the OS. No output from an untested source.

Cold start at −55 °C: the ring source's extended start-up test (4,096 samples, round 3) still gates boot. QuantumSeed joins as soon as the fabric is lit.

---

## 5. Mosaic Token: host verifier cost and incremental re-attestation

### 5.1 Verifier cost
- One ML-DSA-87 verify: ≈3,350 per second on a 2014 Intel i3-4170 in Linux kernel crypto, so **≈0.3 ms** (CALC from [LKML benchmark thread](https://lkml.iu.edu/2511.2/06535.html)). A modern core is faster.
- Merkle root recompute from 18 leaves: 17 SHA3-384 hashes, under 10 µs in software (EST).
- Tile certificates (DICE chain) are checked once at enrolment and cached by the verifier, so a routine verify is one signature plus 17 hashes: **≈0.3 ms per token** on old hardware.
- A server checking a fleet: ≈3,300 tokens per second per core (CALC).

### 5.2 A tile wakes: nothing to re-sign
- A Mosaic leaf is the tile's identity plus its firmware hash. Power state is not in the leaf, so a tile that HWTD cuts and re-powers with the same firmware leaves the root unchanged. The PSM re-checks it against the cached measurement (HMAC, ≤5 µs, round 3) and the existing token stays valid.

### 5.3 A tile's firmware changes: "Mosaic Delta"
- When a leaf really changes (a firmware update, a reloaded option ROM), the PSM issues a **delta**: new leaf, its 5-hash path, the old and new roots and a sequence number.
- Inside an attestation session (keys set up once with ML-KEM-1024), the delta is authenticated with HMAC-SHA-384: **≈0.4 KB, ≈1 µs** to make (CALC: 48 B leaf + 5 × 48 B path + 2 × 48 B roots + 48 B MAC + header).
- Outside a session, or when the verifier sends a new nonce, a full ML-DSA-87 token is signed (≈140 µs, ≈5.8 KB).

---

## 6. Crypto-agility and per-boot freshness

### 6.1 Changing algorithms without new silicon
- **Engine:** the NTT unit runs from a microcode sequencer held in signed PSM firmware, with both moduli (ML-DSA q = 8,380,417; ML-KEM q = 3,329). The Keccak and SHA-2 cores are general hash engines. New parameter sets of the same lattice families, SLH-DSA (Keccak or SHA-2) and LMS/XMSS variants are firmware updates.
- **Not covered in hardware:** HQC (NIST's backup KEM, final standard expected 2027) needs binary-polynomial multiplication; FN-DSA (Falcon) needs floating-point. Both can run in firmware on the EGP or CSME core, at an EST tens of milliseconds per operation, which is acceptable for rare key exchanges. A small carry-less multiplier would speed HQC up; it adds area, so it is listed as open.
- **Root keys:** OTP holds hashes of up to **4 root public keys** (48 B each = 1,536 fuses), each with a revoke fuse. Moving the root to a new algorithm is a signed transition from the current root to the next slot, then the old slot's revoke fuse is blown. Total ≈1,540 fuses (CALC).
- **Policy:** the accepted algorithms and parameter sets are a signed policy object, covered by the anti-rollback counter, so a downgrade to a weaker set is refused like old firmware.

### 6.2 Freshness against replay
Every token and delta carries three values:
1. **The verifier's nonce** (V1: "nonces").
2. **A boot ID:** 128 random bits drawn from the DRBG at each boot. A token from an earlier boot names a boot ID the verifier no longer sees.
3. **A boot-epoch counter:** a monotonic count of boots in MAC-protected NVM, also stepped by the anti-rollback logic. It lets a verifier order tokens and spot a replayed earlier boot even without a live nonce.

Cost: 24 bytes per token; no added hardware.

---

## 7. Changes to earlier figures
- Cold boot ≈10.9 ms → **≈10.6 ms** (Fast-Fetch ≈5.9 → **≈5.6 ms**), from Shadow Verify.
- Firmware signing is dual (LMS + ML-DSA-87) by default.
- Attestation-gated regulators (round 1 PSM-3) now start their ramp at manifest pass, with reset held, and release reset at image match.

## 8. Open decisions added this round
1. Dual firmware signatures (default) vs LMS only vs ML-DSA only.
2. Light-tile heater and reference interferometer for LightPrint (area on the light tile).
3. Carry-less multiplier for HQC (area on the PSM).
