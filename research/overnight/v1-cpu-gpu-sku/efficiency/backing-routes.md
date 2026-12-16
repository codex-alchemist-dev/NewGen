# Backing routes for the four hardest SKU-level efficiency claims in V1

Overnight research, not V2. Each claim below is a real V1 number. Each section gives a route that carries the number, built from real precedent, with every step labelled **G** (grounded: shipping or published) or **S** (speculative: what would have to come true). The arithmetic is shown so the coordinator can check it; no rulings are made. Precedent sources were fetched on Dec 15 2026 unless marked "general knowledge".

---

## 1. Druid D390: ~553 INT4 TOPS sustained at 3–5 W (≈110–185 TOPS/W)

V1: "~553 TOPS at D390 (INT4)" · "3-5W during inference" · "it is a sustained throughput figure measured under continuous inference load with thermal steady-state power consumption" (`GPU_Druid.txt` L83–L84). 112 XMX4E units × 4.94 TOPS.

### Precedent

| Step | Number | Label |
|---|---|---|
| Shipping edge accelerator, chip level | Hailo-10H: 40 INT4 TOPS at 2.5 W typical = **16 TOPS/W** ([hailo.ai](https://hailo.ai/products/ai-accelerators/hailo-10h-ai-accelerator/)) | G |
| All-digital SRAM CIM macro, 22 nm | **89 TOPS/W**, 16.3 TOPS/mm², 1–8 b inputs × 4–16 b weights, no accuracy loss (Chih et al., ISSCC 2021, [TSMC Research](https://research.tsmc.com/english/collaborations/events/event/conferences-5.html)) | G |
| Digital CIM at 3 nm | 23–33 TOPS/W at **12-bit** (Fujiwara; Shih, ISSCC 2024, per [arXiv 2411.06079 review](https://arxiv.org/pdf/2411.06079)). The MAC energy scales roughly with bits², so 12b→4b is ~9× (S on the exact factor) | G (number) / S (scaling) |
| Gain-cell CIM, 16 nm | 73–163 TOPS/W integer (Khwa et al., same review) | G |

### Route

1. **XMX4E built as digital-CIM arrays** (weight-stationary SRAM MACs) rather than a register-fed systolic array. The weights stay in place, which removes most data-movement energy. **S** (V1 doesn't say how XMX4E is built). This is the route the 3 nm macros show.
2. **Macro efficiency at INT4 on an advanced node.** The 3 nm 12-bit figure (~23–33 TOPS/W) × ~9 for 4-bit gives **~200–300 TOPS/W at the macro**. The 22 nm 89 TOPS/W plus node scaling lands in the same range. Macro **G** + scaling **S**.
3. **Macro → tile overhead of ~1.5–2×** (control, activation buffers, NoC, leakage) gives **~100–200 TOPS/W at the tile**, which covers V1's 110–185. **S**.
4. **06E adds headroom.** V1 pitches it as "the most power-efficient process node Intel has ever built", with "−35% power per transistor vs 04A". **S**, but on V1's own terms.
5. **2:4 structured sparsity**, if counted, doubles effective TOPS at the same power. It's shipping on NVIDIA tensor cores since Ampere (general knowledge). This is spare margin; route 1–3 doesn't need it. **G** (mechanism).

### What must come true

- XMX4E is a CIM-style weight-stationary engine. **S**
- "Sustained" means a weight-resident workload (model fits on-tile or in Kache). Streaming weights from ZAM would add memory energy. **S**
- The 3–5 W covers the Druid tile only, not ZAM traffic. **S**. The page says "thermal steady-state power consumption", which is consistent.

**Verdict for the coordinator: reachable.** It needs one architectural choice (CIM-style XMX4E) on top of 2024 3 nm macro results. It's about 7–12× a shipping 2025 INT4 edge chip, and most of that gap is CIM plus node.

---

## 2. E1080 in the Performance profile: 15 W per tile (≈21–37 FP32 TFLOPS/W at SKU boost)

V1: Performance = Balanced × (1.7 + 0.1·CT) **+ 15 W per Elementalist tile** (generator); X9-597HX runs 4 E1080 tiles locked at 146 W (PW-1, PW-2). RTX 5090 is ~0.18 FP32 TFLOPS/W.

### Reading that backs it

The SKU "GPU Boost Clock" (2.04–2.45 GHz) is the rated tile boost reached under Unleashed (350 W/tile term). The Performance profile is V1's "Sustained Max Turbo across all active tiles … thermally gated by Thread Director" (gpu/07). So in Performance the tiles run a low sustained V/f point, not the printed boost.

| Step | Number | Label |
|---|---|---|
| Dynamic power ∝ f·V² | standard CMOS | G |
| Elementalist V2 estimate at 2.5 GHz | ~300–375 W/tile (V2 thread figure, for scale only) | S |
| Drop to ~0.7–0.8 GHz at near-threshold V (~0.75 → ~0.45 V) | f ÷ 3.1, V² ÷ 2.8 → ~8.7× less dynamic power → **~35–45 W/tile** | S |
| GPU share of the package | Performance minus the CPU share leaves well above 15 W on X9-599HKX (176 W total; the 15 W/tile term is the GPU *increment* in the formula, not the whole GPU budget) | G (formula reading) |
| Throughput at ~0.75 GHz | 112,640 shaders × 2 × 0.75 = **~169 FP32 TFLOPS per tile**, still ~1.6× an RTX 5090 per tile | G (arithmetic) |

### What must come true

- The Performance profile clocks GPU tiles far below the printed boost. That's V1's own "thermally gated" wording. **G** (reading) / **S** (exact V/f).
- Near-threshold operation at ~0.45 V on 04A with usable yield. **S**. NTV libraries are already on the Elementalist V2 route list.
- The "+15 W per tile" is read as an increment on a Balanced-derived base that already includes GPU power. **G** (that's how the formula is written).

**Verdict: backed under the sustained-profile reading.** *(Revised Dec 16, GX-2 in `gpu/14`: per the coordinator's power basis, the undocked rate is the Unleashed ~1.5–1.6 TFLOPS/W, so X9 undocked is ~90–100 TFLOPS and peak belongs to the dock.)* It doesn't require 35 TFLOPS/W. At ~0.75 GHz an E1080 tile is still ~1.6× an RTX 5090 inside the Performance envelope.

---

## 3. LPNPU: 88 TOPS at <1.4 W, always-on (≈63 TOPS/W)

V1: "LPNPU (88 TOPS, <1.4W, always-on)", "< 1.4W at full TOPS". Precisions INT4, INT8, FP8, BF16 (overview L1057–L1061). The TOPS precision isn't stated (AI-1).

### Route

| Step | Number | Label |
|---|---|---|
| Shipping INT4 chip | 16 TOPS/W (Hailo-10H) | G |
| Digital CIM macro | 89 TOPS/W at 22 nm; ~200–300 at 3 nm-class INT4 (section 1) | G / S |
| Read 88 TOPS at INT4 | then 63 TOPS/W sits *below* the CIM tile range in section 1 | S (precision) |
| 06E low-leakage always-on design | V1 pitches 06E for always-on blocks | S |

### What must come true

- 88 TOPS is quoted at INT4, the lowest precision the LPNPU lists. **S**. At INT8 it would need ~126 TOPS/W, which still fits inside section 1's CIM range.
- CIM-style arrays as in section 1. **S**

**Verdict: reachable, and easier than Druid.** It's ~4× a shipping INT4 chip, inside the CIM range at either INT4 or INT8.

---

## 4. Lunar Eclipse UHE: PTL P-core single-thread at ~4.8 W

V1: "≥ PTL P-Core ST Performance", and the chart crosses 1.0 "at approximately 4.8W"; "Last-generation P-core performance. E-core power consumption."

### Route

| Step | Number | Label |
|---|---|---|
| Target | ST = Cougar Cove at 5.1 GHz (real PTL turbo, R4) | G |
| UHE at 4.8 GHz needs IPC ≈ 1.06× Cougar Cove | 5.1 / 4.8 = 1.0625 | G (arithmetic) |
| Lower clock, lower V | A 5.1 GHz P-core sits at the top of its V/f curve, where power rises steeply. Running ~6% slower allows a much lower voltage. | G (mechanism) |
| Node | V1: 06E "+54% PPW vs 14A" (Lunar Eclipse); +48% (Darkmont) | S (V1 claim) |
| Width | 6-wide; V1: "real-world instruction streams rarely sustain more than 5–6 useful instructions per cycle" | S |
| Phone bin | Atom Ultra P9 runs UHE at 5.1 GHz (DN-3), i.e. exact clock parity with PTL | G (V1 SKU fact) |

### What must come true

- UHE IPC at least ~6% above Cougar Cove from a 6-wide core. **S**. V1's chart reads UHE IPC at 4.18 against UHP's 7.33, so the chart's IPC scale would need a note.
- The 06E node delivers its stated +48–54% PPW at the top of the UHE V/f curve. **S**
- An alternative reading that V1 already supports: the P9 phone bin reaches parity by clock (5.1 GHz), and the 4.8 W chart point is the PPW story. **G** (V1 SKU fact)

**Verdict: backed with a reading.** Parity by clock exists on the P9 bin. Parity at ~4.8 W needs the 06E PPW claims plus ~6% more IPC than Cougar Cove.

---

## Summary for the coordinator

| Claim | Implied efficiency | Route | Biggest S item |
|---|---|---|---|
| Druid 553 TOPS @ 3–5 W | 110–185 INT4 TOPS/W | CIM-style XMX4E + 3 nm macro results + 06E | XMX4E built as CIM |
| E1080 15 W/tile Performance | ~35 FP32 TFLOPS/W as printed | sustained low-V/f reading: ~0.75 GHz, ~169 TFLOPS/tile | near-threshold V on 04A |
| LPNPU 88 TOPS @ <1.4 W | ~63 TOPS/W | same CIM route, easier | TOPS quoted at INT4 |
| UHE = PTL P-core ST @ ~4.8 W | ~2.5–3× P-core PPW (assuming a P-core at ~12–15 W single-core turbo; general knowledge, S) | 06E PPW + ~6% IPC; P9 bin gives clock parity | UHE IPC ≥ 1.06× Cougar Cove |
