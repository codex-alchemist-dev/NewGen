# Sizing addendum: XMX side of XP5 and XP6, and the 06E efficiency point

Follow-up to surpass-pass-2.md, per the coordinator's note (Dec 15). Sources: elementalist/xmx5.md (kept decisions), elementalist/headlines.md, V1 Druid and Eventide index (XMX4E), and docs/v2/intel/nodes/06E/README.md (on v2-docs).

## 1. XMX4E on Druid (D390, 14 Xe4E cores, 112 XMX4E units)

| Quantity | Value | Basis | Label |
|---|---|---|---|
| Dense 4-bit throughput | 553 TOPS | V1 ~553 TOPS INT4 | G (V1) |
| Per unit | 4.9 TOPS | 553 / 112 | G (arithmetic) |
| FP4 dense headline (Q8 ruling) | 553 TOPS, assumed | INT4 and FP4 at the same datapath rate. Not stated in V1, must be confirmed | S (assumption) |
| 2:4 sparse, FP4 | about 1,106 TOPS | 2× dense, if the XMX4E datapath has the 2:4 path | S (XMX4E sparse path not in V1) |
| Per-unit clock | about 2,060 ops/clk at 2.4 GHz | 553e12 / (112 × 2.4e9) | G (arithmetic) |

Note: the kept XMX5 decision includes 2:4 sparsity (xmx5.md, "2:4 structured weight sparsity (2x)"). The kept rule covers XMX5. It does not say the XMX4E has the same path. For XP6 on Druid, the datapath must be confirmed before the 1,106 figure goes on a page.

## 2. XMX5 on Elementalist (reference)

| Quantity | Value | Basis |
|---|---|---|
| FP4 dense per tile | 16,958 TOPS (per headlines.md V2) | G (V1 figure, precision assumed dense FP4) |
| FP4 2:4 sparse per tile | 33,900 TOPS | 2× dense, kept |
| Four tiles, FP4 dense | about 187 PF (ai-pf-target.md) | kept Rubin pass |

## 3. XP5: ray-traced motion as upscaler input

- Mechanism: RT motion vectors replace or augment estimated motion. The XeSS model gets one more input channel.
- XMX cost: the extra channel adds k² × C_out MACs per output pixel in the first layer. That is about 1/C_in of the first layer's cost. Upper bound only.
- Not sized: the repo has no XeSS model architecture (layer widths, C_in). So the cost fraction is **unsized**. The XeSS model owner needs to give C_in and the first layer shape.
- Label: G (method) / unsized (XMX cost). Do not put a cost saving or cost number on a page until C_in is known.

## 4. XP6: 2:4 weight sparsity for the XeSS model

- On XMX5: kept (xmx5.md), so the XeSS model can use it on the Elementalist path. Halves weight traffic. Throughput 2× on the sparse path.
- On XMX4E (Druid-only systems): depends on the datapath, see section 1. Until confirmed, the Druid-only XeSS path runs dense.
- Accuracy: sparse weights need retraining or fine-tuning. Quality impact is S until the XeSS model is tested.
- Label: G (method on XMX5) / S (Druid path, accuracy).

## 5. 06E efficiency point (for DP11 race-to-idle and the energy claim)

From docs/v2/intel/nodes/06E/README.md and the coordinator's ruling:
- 04A energy per op at nominal Vdd: 0.08 (model).
- 06E energy per op at its efficiency point: 0.65 × 04A ≈ 0.052 (V1 "−35%", applied as energy per switch). Coordinator ruling: 0.052 vs the 22 nm reference.
- 06E at nominal Vdd on the energy curve: 0.10 (model, unchanged).
- Caveats from the 06E README, which still stand:
  1. Energy must be quoted at a stated Vdd. Going from 0.22 to 0.10 needs about 0.57× V² at equal capacitance, so the 0.10 point is near-threshold-adjacent. It is an efficiency-point number at a stated low Vdd and frequency, not a peak number.
  2. V1's "−35% power per transistor" is at equivalent logic density and equal activity. Applying it to energy per switch assumes the same activity and frequency. Coordinator to confirm before the factor goes into the floorplan.
- For DP11: race-to-idle pays off only if the V-f curve is convex at the operating point. The V-f point is the coordinator's call. This thread has not picked one.
- Label: S (06E V-f curve, coordinator physics).

## 6. Correction to the Druid claims ledger (D19)

- 06E is **not** a stacking node (Francis, confirmed to the coordinator). V1 says the LP Island "bond[s] directly to the Compute Tile (04A) through FOveros 2.0".
- Reframe D19 as a package-level link between two dies, not a stacking or hybrid-bond claim on 06E. Coordinator to confirm the wording before the page uses it.

## Open for the coordinator
- Confirm the XMX4E 2:4 datapath, or accept dense-only for Druid-only XeSS (affects XP6 numbers).
- Give the XeSS model's C_in or first-layer shape, or accept "unsized" for XP5.
- Pick the 06E V-f point, if DP11 is to carry a number.
- Confirm the 0.65 factor applies to energy per switch (section 5, caveat 2).
