# ZAM memory tile V2: round 11, a route to ~0.15 pJ/bit all-in, TME-MK included (PROPOSED)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): "imma reject ALL of your proposals for now."** Every PROPOSED item, default and technology in this file is rejected. Only Francis's own decisions stand: 8 ZAM stacks on X9 (256 GB each, 2 TB, 42 TB/s); 06E-M cells with ≥10× JEDEC retention and active power-down; IGZO Access Cell (M1); FOveros 2.0 at 10 fJ/bit; stacks never gated (DVFS only); ZAM controller = two units, second optional; third (external RAM) controller = one fixed unit on every SKU; external DDR/LPDDR/CAMM/LPCAMM OEM-fitted and optional (except no-ZAM APUs). No new rounds. See `V1-AUDIT.md` for what this work missed or contradicted in V1.


Status: PROPOSED. Docs only. Nothing here is decided. Francis decides.

**Goal (coordinator):** about 0.15 pJ per moved bit, all-in, with V1's always-on TME-MK (AES-XTS). The starting point is the round 3 stretch of 0.21 pJ/bit plus round 6's XTS energy of 0.08 pJ/bit: **0.29 pJ/bit**.

**Result:** **~0.158 pJ/bit**, blended over 80% bandwidth-class and 20% latency-class traffic.
- Bandwidth-class traffic alone: **0.135** (streams) and **0.159** (random).
- Per user bit, with the kept 1.3× compression: **~0.12**.
- No latency-class request gets slower. Section 3 lists what has to come true.

## 1. Starting budget (moved bit, stretch, TME-MK on)
| Term | Round 3 stretch | Note |
|---|---|---|
| Activation (64 B random) | 0.044 | Two 32 B segments, 0.8 V array (round 3 §3.3) |
| On-die datapath | 0.06 | Z-Path lines at 0.2 V swing |
| TSV / vertical | 0.02 | Whisper TSVs at 0.3 V swing |
| Base die: controller, ECC, compression | 0.08 | 06E at the decided low-leakage point |
| **XTS (TME-MK)** | **0.08** | Round 6 §3.3, 06E scaled from 28 nm |
| FOveros 2.0 link | 0.01 | Decided |
| **Total** | **0.29** | |

## 2. Levers, sized
### L1. Two-Rung Base Die (near-threshold periphery on the 06E Vmin Ladder)
- **What:** the base-die controller, ECC, compression and XTS engines run on the decided 06E Vmin Ladder.
  - The **0.30 V rung** serves bandwidth-class traffic: GPU, XMX5 and NPU weight streams, In-Stack Decode and 2DKR.
  - The fast rung serves the CPU latency class.
  - HWTD already sorts every request by class (V1: "prioritises requests based on source tile and workload class"), so the rung follows the request.
- **Sizing:** energy scales with V². Taking 0.45 V as the nominal 06E logic point, 0.30 V gives (0.30/0.45)² = 0.44×:
  - Base die: 0.08 → **0.035 pJ/bit**.
  - XTS: 0.08 → **0.035 pJ/bit**.
- **Cost, and how it is held at zero performance:**
  - Clock at the low rung is about ¼, so the bandwidth class needs about 4× the engines: ~24 XTS engines per stack instead of 6, about **2–2.4 mm² per stack (≈1.3% of the 171 mm² base die)**.
  - XTS latency on that rung is about 8 ns instead of 2 ns, paid only by latency-tolerant streams. CPU fills keep the fast rung, so their 31/45/59 ns latency classes do not move.
  - **Flag:** the area is ≈1.3% of the base die, which Francis should judge against his "no meaningful area" rule.
- **What has to come true:**
  - 06E logic at 0.30 V meets about 0.5 GHz with AES's S-box depth.
  - The ladder's per-island regulators switch the rung per request class without a power-state penalty. This is already the decided per-island regulator model.

### L2. Compress, then encrypt, then store (compression before encryption)
- **What:** the kept 1.3× compression runs first in the base die. Compressed ciphertext is what gets written to the array, so every later term (XTS, TSV, datapath, activation) moves 1.3× fewer bits per user bit.
- **Sizing:** **÷1.3 on everything except the controller's own work**. Per user bit, 0.158 → **~0.12 pJ/bit**.
- **What has to come true:**
  - The compressor packs 64 B lines into 32 B slots often enough to save whole bursts. The kept 1.3× is an average, not a guarantee per line.
  - Compression runs before the XTS tweak is applied. Location-bound tweaks are unaffected, because the tweak is the line address.
- **Security note:** compress-then-encrypt can leak compressibility as a size side channel. Here the slot size is fixed per line and visible only to the base die, so nothing reaches software. Flagged for the security tile owner.

### L3. Hush Bonds (low-swing hybrid-bond vertical I/O)
- **What:** the layer-to-layer and layer-to-base links use hybrid-bond pads at a **0.1 V swing**, driven from a 0.1 V local supply, with clocked sense-amp receivers. This replaces round 2's Whisper TSVs at 0.3 V.
- **Sizing:** energy scales with Vswing² at equal C: 0.02 × (0.1/0.3)² ≈ 0.002, plus receiver overhead ≈ 0.003 → **~0.005 pJ/bit**. Real anchor: hybrid bonding gives "an order of magnitude lower energy per bit" than microbumps (SemiEngineering, round 2 §1).
- **What has to come true:**
  - The via and pad capacitance at ZAM's pitch is no higher than round 2's assumption.
  - A 100 mV eye survives crosstalk across 9 to 12 layers.
  - The receivers' offset calibration runs inside the existing refresh and scrub slots.

### L4. Z-Path lines at 0.1 V swing
- **What:** the bank-to-landing lines (Z2) drop from a 0.2 V to a 0.1 V swing, with the same sense-amp receivers as L3.
- **Sizing:** 0.06 → **~0.03 pJ/bit**.
- **What has to come true:** the lines are ~100 µm and point-to-point per bank, which is why this is plausible. The receiver offset must stay under 30 mV after calibration.

### L5. Bank-Edge XTS ("encryption in the sense-amp path"), sized honestly
- **What can fuse:** the XTS engines sit at each bank group's Z-Path landing, directly under the TSV bundle. Ciphertext leaves the array and is decrypted there, so clear data never crosses the base die's long wires. The XTS tweak XOR (whitening) folds into the landing latch.
- **What cannot fuse:** the AES rounds themselves. Each round needs a 128-bit block and an S-box network, and that logic cannot sit in DRAM sense-amp pitch on the array die without costing array density.
- **Sizing:** it saves one clear-text crossing of the base die, **~0.005 pJ/bit**. That is small, but it is free, since the engines are already distributed per L1.

### L6. AES-128-XTS where the key policy allows (option)
- **What:** 10 AES rounds instead of 14.
- **Sizing:** XTS energy ×0.71, which saves ~0.010 pJ/bit at the L1 point.
- **What has to come true:** Francis accepts 128-bit XTS keys for TME-MK domains. V1 says "AES-XTS" with no key length.
- **Not counted in the headline.**

## 3. Result
| Term | Start | Streams (bandwidth class, low rung) | Random (bandwidth class, low rung) | Latency class (fast rung) | Lever |
|---|---|---|---|---|---|
| Activation | 0.044 | 0.020 (full-page open, 0.8 V array) | 0.044 | 0.044 | Z1 / round 3 |
| Datapath | 0.06 | 0.03 | 0.03 | 0.03 | L4 |
| Vertical | 0.02 | 0.005 | 0.005 | 0.005 | L3 |
| Base die | 0.08 | 0.035 | 0.035 | 0.08 | L1 |
| XTS | 0.08 | 0.035 | 0.035 | 0.08 | L1, L5 |
| Link | 0.01 | 0.01 | 0.01 | 0.01 | decided |
| **Total, moved bit** | **0.29** | **0.135** | **0.159** | **0.249** | |
| Per user bit (÷1.3, L2) | 0.22 | **0.104** | **0.122** | 0.192 | L2 |

- **Blended (80% bandwidth class, 20% latency class):** **0.158 pJ/bit** per moved bit, **0.12** per user bit. The 20% share matches round 5's latency-class cap.
- **X9:** at 42 TB/s that is ~53 W, and at 64 TB/s ~81 W. Compare ~403 W at the decided 1.2 pJ/bit.
- **In-Stack Decode** pays no link and no controller: in-stack bits cost activation + datapath + vertical + XTS = 0.020 + 0.03 + 0.005 + 0.035 = **0.09 pJ/bit**.
  - At the 290 W envelope, that is ~400 TB/s, which is under round 2's 512 TB/s in-stack peak, so decode stays power-bound.
  - 70B INT4 then runs at **~11,400 tok/s** on X9. This is the stretch of the stretch; every condition in §2 must hold.

## 4. What has to come true (one list)
1. 06E logic at the 0.30 V rung runs AES and controller logic at ~0.5 GHz (L1).
2. 1.3% of the base die is acceptable for the extra XTS engines (L1). **This is the one area cost; it is flagged against Francis's rule.**
3. Hybrid-bond pad capacitance is no higher than round 2's TSV assumption, and a 100 mV eye survives 9 to 12 layers (L3).
4. Receiver offsets stay under 30 mV after calibration in existing refresh and scrub slots (L3, L4).
5. Round 3's activation conditions hold: local wordline drivers per 32 B segment and a 0.8 V array.
6. The compressor reaches the kept 1.3× in whole 32 B slots (L2).

## 5. Open questions for Francis
1. Adopt the Two-Rung Base Die (L1) at ≈1.3% base-die area?
2. 128-bit XTS keys for TME-MK (L6), or keep 256-bit?
3. The headline energy for the page: 0.158 per moved bit (all-in, blended), or 0.12 per user bit?

## Sources
- Rounds 2, 3, 5 and 6 of this series (energy split, activation model, QoS caps, XTS sizing).
- nodes/06E: Vmin Ladder (LOW-VOLTAGE-0.2V.md, post-lock) and per-island regulators (ELECTRICAL.md §7b).
- V1 ZAM tile page: "prioritises requests based on source tile and workload class".
- SemiEngineering on hybrid bonding vs microbumps (round 2 §1).
