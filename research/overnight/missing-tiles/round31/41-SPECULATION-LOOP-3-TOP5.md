# Round 31: speculation loop 3 on the top 5

Research only, not V2. Everything is **proposed**; Francis decides. Numbers: `loop3_top5.py` / `.out`.
The top 5 from the brief are B1, C2, A3+MF1, C6 and TH2. For each item I did three things:
1. Re-checked it against V1, the kept v2-docs and the other overnight research (tile-tech, v1-hub-tiles).
2. Pushed it one step further.
3. Gave a verdict.

## Overlap check (done first)
- **C2, the PQC engine in the PSM, duplicates tile-tech P1 "Quantum-safe EGP".** P1 is ML-KEM / ML-DSA in hardware for EGP attestation, key wrapping and the firmware signing chain, rated "Strong, compliance-driven".
  - The v1-hub-tiles research also notes that TPM 2.0 library rev 1.85 adds ML-KEM/ML-DSA.
  - Verdict: **merge C2 into tile-tech P1.** My 0.4 mm² sizing stays as a supporting number. C2 leaves my top 5.
- **C6 = G1 (GNSS) + N1 (NR-NTN).** The NTN half overlaps tile-tech W2 "Sky Link".
  - Verdict: **split.** N1 merges into W2. **G1 dual-frequency GNSS stays mine**: V1 has no GNSS (`Cellular` and `Antenna` rows only), and tile-tech does not propose one.
- **B1, A3+MF1 and TH2:** no new overlaps.
  - v2-docs has no hits for memory tagging, in-field scan or thermal-path monitoring.
  - A3+MF1 was already marked E (06E approved Edge Verify + Island Sense Mesh).

## Loop results

### B1 memory tagging in ECC bits (stays #1-2)
- **Push: one tag space for every engine, not just the CPU cores.**
  - Tags ride with each 64 B line on the photonic fabric (16 tag bits per line).
  - The memory controller checks them for every requester: CPU, GPU, HNPU, IPU and DMA.
  - Apple's MIE and x86 ChkTag protect CPU loads and stores. A shared ZAM pool that GPUs and NPUs also write to is exactly where accelerator overwrites hide.
- **Cost:**
  - Fabric: 13.8 mW at V1's 5.5 TB/s, 105 mW at 42 TB/s (10 fJ/bit).
  - Capacity: 0 GB with the ECC-bit route, against 64 GB for a carve-out at 2 TB.
- **Risk:** accelerator software stacks must carry the pointer tags. Until they do, accelerator checks run in report-only mode (S).
- **Verdict:** upgraded scope, same rank. Name it to match the ecosystem (x86 ChkTag-compatible).

### A3+MF1 lifecycle agents + HWTD-scheduled in-field scan (stays)
- **Push: HWTD retires failing cores in place.**
  - A CPU core that fails in-field scan is masked by the HWTD, and its work is rescheduled onto the remaining cores of that class without a reboot.
  - A failing director core fails over to a spare director. Francis's card: "spares = redundancy" for the directors themselves, not stand-ins for CPU cores.
  - The NPU known-answer tests feed the same masking path.
- **Cost:** about 61 core-seconds a day on X9 (304 cores × 0.2 s, A), or about 17 mWh/day. It is negligible on every family.
- **Verdict:** stays E (extends approved Edge Verify; director failover uses the decided HWTD spares). Confidence up.

### G1 dual-frequency GNSS (what remains of C6)
- **Push:** batched L1+L5 at ~10 % duty through the A2 sensor front-end (round 9: ~1.5 mW). It also gives N1/W2 its Doppler pre-compensation, so it is the prerequisite for tile-tech's Sky Link.
- **Verdict:** keep, re-labelled "G1 (prerequisite for tile-tech W2)".

### TH2 online thermal-path resistance (stays #1 by value)
- **Check:** passive monitoring only works docked.
  - At 2 kW on the canon dock chain (0.0023 K/W), a 10 % degradation shows as 0.46 K. That is detectable with ~0.1 K sensors (A).
  - At 176 W it is 0.04 K, which is not detectable.
- **Push: a "thermal ping"** (round 32 note: round 12 already used a 50 W step; the addition is a ~20 W step on one idle tile, undocked). HWTD runs a known 20 W step on one idle tile and reads the transient.
  - With ~0.15 K/W die-to-VC per small tile (A), a 10 % rise in TIM or VC resistance shows as 0.30 K.
  - On a ZAM stack (~0.4 K/W, A) it shows as 0.80 K.
  - The time constant separates TIM (fast) from VC (slower) from dock contact (slowest).
  - It runs at idle, undocked or docked, and checks the thermal-gate pad after every docking.
- **Verdict:** upgraded. It now covers undocked laptops and phones, not just the 2 kW dock.

## New top 5 after loop 3
**B1, TH2, A3+MF1, G1, MF4** (signed RMA black box, next by value).
- C2 is merged into tile-tech P1.
- C6's NTN half is merged into tile-tech W2.

## Trade-offs, up front
- B1 accelerator checks need driver work.
- A thermal ping costs ~20 W for well under a second. It must never run on battery below a charge floor.
- G1 adds an L5 antenna path on phones.
