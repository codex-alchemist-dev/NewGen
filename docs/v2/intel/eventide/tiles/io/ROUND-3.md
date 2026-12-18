# I/O tile V2: round 3 (dock-fibre encryption, link figures, jitter bounds)

Status: round 3, every item PROPOSED. Nothing here is decided; Francis decides. V1 points are kept: TB6 160 Gbps symmetric / 240 Gbps boost, 4 ports, PCIe 6.0 ×4 ~24 GB/s, the five Need Technologies tiers, display tunnels under 100 µs.
Figure key: GIVEN = V1 or a decided V2 doc. CALC = derived here (inputs stated). EST = engineering estimate, not synthesised or measured. Sources are linked where they were read in this round; "not re-read here" marks standard facts used without opening the source.

Inputs from decided docs used below:
- 14A-E 2028 standards baseline (decided, Francis card Dec 16): 10GbE on the I/O tile; I/O SerDes lineage is 112G extended long-reach, 224G long-reach and the 64G multi-protocol PHY (PCIe 6.0). Source: `docs/v2/intel/nodes/14A-E/tech-roster.md`.
- FOveros 2.0 N5/N6/N7 (decided): comb-fed coherent 16-QAM lanes, ledger 6.6 fJ/bit at 200 G on-package, cooled photonic edge, one spare fibre position per off-package attach. Source: `docs/v2/intel/foveros-2/DECISIONS.md`.
- Open item: "Dock fibre link encryption (PCIe IDE-style inline AES at line rate, in the I/O tile ports). Memory fibre is already covered by V1 TME-MK." Source: `v2-notes/FUTURE-V2-PAGES.md`.
- Coordinator ruling (Dec 17): HWTD gates everything; PSM may request throttling, HWTD decides.

---

## 1. Corrections to round 1 (my own figures, not V1)

1. **IO-1 port power counted one direction only.** Round 1 gave ~450 mW per TB6 port at 160 Gbps and ~2.8 pJ/bit. A symmetric port moves 160 + 160 = 320 Gb/s. A very-short-reach 112G PHY is "2.5-3 pJ/b" ([Synopsys, 112G Ethernet PHY](https://www.synopsys.com/articles/112g-ethernet-ip.html)); a cable-reach PHY costs more. Revised EST: 4–6 pJ/bit, so **1.3–1.9 W per fully loaded port** (CALC). Lane-Scale and lane sleep matter more than round 1 said.
2. **IO-3 queue-depth-1 latency.** Round 1's "≤20 µs per 4 KB read" mixed flash media time into the tile figure. The tile's own share is small: see §3.3. Media time belongs to the SSD.

---

## 2. Dock Fibre Seal: line-rate encryption for the dock link (PROPOSED; working name)

The dock link leaves the package through a FOveros 2.0 off-package fibre attach. The I/O tile encrypts every dock tunnel in its ports before the light leaves, so the fibre only ever carries ciphertext. Memory traffic stays under V1 TME-MK, as V1 has it.

### 2.1 Link sizing (design figure; V1 gives no dock-link rate)
- Dock fibre: 4 wavelengths × 200 Gb/s 16-QAM = **800 Gb/s per direction** (EST design figure on the decided N5 lane format). That carries all four TB6 tunnels at full symmetric rate (4 × 160 = 640 Gb/s, CALC) plus 10GbE and dock PCIe with headroom.
- Optical energy: N5 ledger is 6.6 fJ/bit at 200 G on-package. Fibre coupling loss raises laser power: EST 20–50 fJ/bit off-package, so **16–40 mW per direction at 800 Gb/s** (CALC from EST). An electrical TB6 cable at 4–6 pJ/bit moving the same 800 Gb/s would draw 3.2–4.8 W (CALC). The dock link costs about 100× less energy per bit than the copper cable.
- Spare: N7(b) gives one spare fibre position at each off-package attach, so the dock link has a standby path.

### 2.2 Cipher engine
- Cipher: AES-256-GCM, the same AEAD family that PCIe 6.0 IDE uses ([Synopsys PCIe 6.0 IDE module](https://www.synopsys.com/designware-ip/security-ip/interface-security-modules/security-pcie6-ide.html): "AES-GCM based packet encryption, decryption, authentication", FLIT mode, ×1 to ×16). 256-bit keys meet CNSA 2.0 ("AES with 256-bit keys", [NSA CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF)).
- Precedent core: CAST AES-GCM-X, 128 bits/cycle, 257,711 gates, 1,700 MHz, 217.6 Gbps on TSMC 7 nm; AES-GCM-X2, 256 bits/cycle, 496,217 gates, 435.2 Gbps ([CAST AES-GCM ASIC brief](https://www.cast-inc.com/pdfs/cast_aes-gcm-brief-asic.pdf), pre-layout synthesis).
- Eventide build: 4 X-class engines per direction at 1.6 GHz = 4 × 204.8 = **819 Gb/s per direction** (CALC). Engines are scalable cores: one per TB6 tunnel, so a single-port SKU instances one.
- Area: 4 engines × 2 directions × 257,711 gates ≈ 2.06 M gates. At an assumed 0.04 µm² per gate and 70% utilisation, **≈0.12 mm²** (CALC on EST inputs; 14A-E has no published cell library).
- Power: EST 0.2 pJ/bit, so **0.32 W at a full 1.6 Tb/s duplex**, scaling with traffic. Idle engines are power-cut by HWTD.

### 2.3 Framing overhead and latency
- Tag: 16-byte GCM tag plus an 8-byte header per 4 KB frame = **0.59% overhead**; one tag over 4 aggregated frames (IDE-style MAC aggregation) = **0.29%** (CALC). TB6 keeps its 160 Gbps headline; the overhead comes out of the dock link's 800 Gb/s headroom.
- Transmit latency: the counter-mode keystream is computed ahead of the data, so the datapath adds one XOR stage, **~1 ns** (EST).
- Receive latency, strict mode (release only after the tag checks): one aggregated 16 KB unit at 800 Gb/s = **164 ns** (CALC).
- Receive latency, fast mode (release early, poison the frame if the tag fails): **~1 ns** (EST). Needs a security review before it ships; strict mode is the default.

### 2.4 Keys and rekeying
- Attach handshake: mutual authentication with ML-DSA-87 certificates and key establishment with ML-KEM-1024, the CNSA 2.0 set ("ML-KEM-1024 for all classification levels", "ML-DSA-87 for all classification levels", [NSA CNSA 2.0 FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF)). The PSM PQC engine runs it (see `../psm/ROUND-3.md` §2). Handshake EST **≤5 ms** at dock attach, including two certificate chains of ~22 KB each.
- Key-use limit: TLS 1.3 caps AES-GCM at 2^24.5 full-size records per key (RFC 8446 §5.5, not re-read here), about **389 GB** (CALC). At 100 GB/s (800 Gb/s) that is **3.9 s** of traffic.
- Rekey: hitless ratchet every **2 s** at full rate (half the limit), by HKDF-SHA-384 from the current key, **≤1 µs** per step (EST), with two key slots switched on a frame boundary. A fresh ML-KEM-1024 handshake runs at every attach and every **60 min**.
- Session keys are derived on the PSM tile and loaded into the I/O tile's key slots over the PSM–I/O link, which V1 already describes ("The PSM tile and I/O Controller communicate over a dedicated, encrypted channel"). EGP master keys never leave the PSM tile, as V1 states. Key slots are zeroed on undock (≤128 ns, CALC as in the PSM notes).

### 2.5 Telemetry
- Each fibre receiver already reports optical power and BER to HWTD (FOveros SECURITY.md §2). A tap shows as a loss step; HWTD alerts the PSM security tile. No new hardware.

---

## 3. Link figures (PROPOSED detail on V1 links)

### 3.1 Thunderbolt 6 ports
- Rate: 160 Gbps symmetric, 240 Gbps boost (GIVEN). Per lane: 80 Gbps (CALC: 160 / 2 lanes; boost = 3 lanes one way).
- Energy: EST 4–6 pJ/bit, 1.3–1.9 W per fully loaded port (§1). Four ports flat out: 5.1–7.7 W (CALC).
- **Lane-Scale (IO-1, revised):** HWTD drops a port to one lane per direction at ≤80 Gbps, and sleeps all lanes on an idle port. Idle port ≤10 mW (EST). Lane change ≤50 ms (EST).
- Lineage: TB6 PHYs come from the 112G extended long-reach SerDes family (decided roster), run at the TB6 lane rate.

### 3.2 Need Technologies jitter bounds (adds figures to V1's five tiers; tier order unchanged)
- Preemption granularity: one 256-byte PCIe 6.0 flit (PCIe 6.0 flit layout, not re-read here). On the ×4 PCIe 6.0 link (256 Gb/s) that is **8 ns**; on a TB6 port (160 Gb/s) **12.8 ns** (CALC).
- Arbitration decision: **≤100 ns** (IO-2, HWTD class).
- Display tier: added jitter from I/O arbitration ≤ 12.8 ns + 100 ns ≈ **0.11 µs**, against the GIVEN 100 µs guarantee: about 900× margin (CALC).
- Audio tier: same 0.11 µs added jitter; V1's zero-dropout guarantee is kept.
- Input (IO-7, merged): ≤30 µs doorbell path, ≤40 µs SPI/I3C path, inside the 0.1 ms ruling.
- Storage tier: preempted only by display, audio and input, so its worst-case blocking is their reserved share. EST ≤10% of link time under the V1 load case.
- Throttling: PSM may request it; HWTD decides (ruling).

### 3.3 PCIe 6.0 ×4 NVMe path
- Raw: 32 GB/s per direction (CALC: 64 GT/s × 4 / 8).
- Flit layer: 236 of 256 bytes carry TLP data, so **29.5 GB/s** (CALC). V1's ~24 GB/s sequential read is 81% of that, which leaves room for TLP headers and NVMe protocol: V1 holds.
- Tile share of a 4 KB read: 4 KB at 32 GB/s = **128 ns** on the wire (CALC); doorbell, command fetch, DMA, completion and interrupt EST **≤2 µs** in total. Flash media time sits in the SSD and is not counted here.
- Option: PCIe IDE on the NVMe ports with one more X-class engine per ×4 link (217.6 Gbps class covers 256 Gb/s at ~2.0 GHz, or two engines at 1.6 GHz; EST 0.03 mm² per link). Default off for soldered SSDs; on for hot-swap slots (V1 "hot-swap NVMe slots").

### 3.4 10GbE (decided) with MACsec
- MACsec (IEEE 802.1AE, not re-read here) on the 10GbE port uses one CAST F-class core: 19.78 Gbps, 27,631 gates at 7 nm (CAST brief) covers 10 Gb/s duplex. EST **≈0.002 mm²** and **≤3 mW**.

---

## 4. Power summary for the tile (EST unless marked)

| State | Figure |
|---|---|
| All ports idle, lanes asleep | ≤40 mW for 4 TB6 ports + ≤10 mW logic |
| Desk use: one TB6 port at 80 Gbps (Lane-Scale), NVMe light | ~0.7–1.0 W |
| Docked over fibre at 800 Gb/s each way, encrypted | ~0.35 W cipher + ~0.03–0.08 W optics |
| Four copper TB6 ports flat out | 5.1–7.7 W (CALC) |

The fibre dock path is the cheapest way to move dock bandwidth: about 0.4 W for 1.6 Tb/s of encrypted duplex traffic, against roughly 7 W for the same traffic over copper.

---

## 5. Questions for the coordinator (round 3)

1. The dock link rate (800 Gb/s per direction) is a design figure. Is there a dock bandwidth from Francis to size against?
2. Fast-mode receive (release before tag check) is listed but not default. Keep it in?
3. PCIe IDE on NVMe: on for hot-swap slots only, or on everywhere?
4. Physical route of the dock fibre from the package edge to the chassis connector is not designed here. Which thread owns it?
