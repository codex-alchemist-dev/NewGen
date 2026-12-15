# Surpass pass 2: Druid (06E), XeSS, 2DKR

Deeper pass requested by the coordinator (Dec 15). Eight to twelve more techs per page, each with precedent, the numbers it buys, and a label. Labels: G = grounded (precedent or arithmetic), S = speculative (mechanism needs checking). Numbers marked "est." are this thread's arithmetic, not measured. Rulings already recorded in OPEN-QUESTIONS.md apply (Q1 damage-limited 2DKR with worst-case row, Q3 interpolation latency stated, Q4 wake split by state, Q5 to Q10).

Arithmetic used here:
- 8K RGBA8 line = 7680 × 4 B = 30,720 B. The 2 MB line buffer holds about 68 lines.
- 8K taskbar strip, 48 px tall, RGBA8 = 1.47 MB. Fits in the 2 MB buffer.

---

## Druid (Xe4E, Intel 06E): 12 techs

| # | Tech | Precedent | Numbers it buys | Label |
|---|---|---|---|---|
| DP1 | Two-state sleep: clock-gated (1 to 2 cycle wake) and power-gated (about 1 µs, staged rails) | Clock gating is universal. Staged rail wake is used in shipping SoC power domains | Short idles wake in cycles. Deep idle pays about 1 µs, not a full context reload | G (clock gating) / S (1 µs staged rails, ruled Q4) |
| DP2 | Retention flops for EU architectural state in the power-gated domain | Retention flops are standard in mobile SoCs | Skips a reload from memory on wake. Saves the wake energy of a state restore (est., not measured) | G (cell) / S (energy) |
| DP3 | Reverse body bias on idle tiles (extends V1's Adaptive Body Bias) | Body bias is used in shipping CMOS | Cuts standby leakage on tiles idle for long periods. V1 states "<50 mW" standby for the full die; this is the knob that could meet it. Number is S | G (mechanism) / S (value) |
| DP4 | Drowsy register-file banks: a low-voltage retention state between active and gated | Drowsy caches are published (Flautner et al., 2002) | Lowers register-file leakage for banks that hold live state but are not accessed | G (method) / S (number) |
| DP5 | Register-file bank gating: unused banks per Xe4E core are gated | Banked register files with per-bank gating are used in GPUs and CPUs | Idle register file power tracks occupancy instead of capacity. Pairs with per-EU gating (V1) | G (method) |
| DP6 | Operand reuse cache in front of the register file | Operand collector and operand reuse caches are standard in GPU pipelines. The Elementalist RF cache (kept in notes) is the same idea | Fewer register-file reads per instruction. Register-file reads are a large share of shader energy (est., not measured) | G (method) / S (share) |
| DP7 | Scalar path for light work: a narrow scalar pipeline handles uniform and light instructions so the wide vector lanes stay gated | Scalar and uniform units exist in shipping GPUs. Elementalist shader-performance notes cover a scalar path | Light 3D and UI-like shading run without waking the wide lanes. Gives Druid's light-3D floor a real mechanism | G (method) / S (floor value) |
| DP8 | Wave compaction for light workloads: fewer, fuller waves so more EUs can gate | Wave compaction is standard in GPU schedulers. Elementalist notes cover it | Gating works per EU, so packing work onto fewer EUs lets more of them gate. Number depends on occupancy distribution | G (method) / S (number) |
| DP9 | Lossless delta color and depth compression on the Druid memory path | Lossless framebuffer and color compression is shipping on Intel and AMD GPUs | Cuts DRAM traffic. Est. 1.5 to 2× on UI and video-like content, not measured | G (method) / S (ratio) |
| DP10 | Fixed-function media decode on a path that bypasses the shader lanes | Hardware video decode is standard. The Druid page names "hardware video decode overlay" | Playback at sub-watt-class power (V1 does not give a number; S). Keeps the wide lanes gated during video | G (method) / S (number) |
| DP11 | Race-to-idle with HWTD budget: finish the burst at high clock, then gate | Race-to-idle is an established energy strategy on CPUs. Elementalist clocks.md uses HWTD budgeting | Energy per frame can fall when the burst is short. Depends on the V-f curve of 06E (coordinator physics) | G (strategy) / S (06E curve) |
| DP12 | ISA-level power hints: the compiler marks regions as low-power so the scheduler can gate ahead of time | Compiler-driven DVFS and power hints are published in CPU and GPU research | Lets gating start before the wake is needed, which hides part of the 1 µs power-gated wake | S |

## XeSS (5.0, XeFG 3.0, Xe-MFG 2.0, XeLL Pro+): 10 techs

| # | Tech | Precedent | Numbers it buys | Label |
|---|---|---|---|---|
| XP1 | Extrapolation-mode frame generation with an occlusion mask | Intel ExtraSS and GFFE (Elementalist notes) | No added buffering, so no latency penalty beyond the base frame. Keeps "≤ native" honest in extrapolation mode | G (precedent) |
| XP2 | Interpolation with the added latency stated: about half a frame minus what late-warp recovers | Ruled Q3 | Keeps interpolation's quality. The page states the cost instead of hiding it | G (ruling) |
| XP3 | Fallback to native render at disocclusions and scene cuts, per pixel | Common in temporal upscalers and frame generators | Avoids generated artifacts where history is invalid. Cost is the native pixels in those regions (est., not measured) | G (method) / S (fraction) |
| XP4 | Scene-cut detector that suppresses generation for that frame | Scene-cut detection is standard in video codecs | Saves HNPU or XMX work on frames that would be discarded. Prevents ghosting at cuts | G (method) / S (saving) |
| XP5 | Motion from the ray-tracing pass (RT motion vectors) for RT scenes | Ray-traced motion and reprojection are shipping in game engines | Better motion for RT-heavy frames. Needs no extra estimation pass (est.) | G (method) / S (cost saving) |
| XP6 | Structured 2:4 weight sparsity for the upscaler and frame model | Structured sparsity in Ampere and later GPUs | Halves weight traffic and doubles effective throughput at the same unit count (method G). The ratio for the XeSS model is S | G (method) / S (model) |
| XP7 | Microscaling weights (MXFP4 and FP8) for the upscaler | OCP Microscaling spec | Less memory per weight, more weights resident in on-die SRAM. Matches the dense FP4 headline used for XMX5 | G (format) / S (accuracy) |
| XP8 | Tile-resident weights: the model's weights stay in SRAM across a frame's tiles | Tiling and weight residency are standard in NPU and GPU matrix pipelines | Fewer DRAM weight reads per frame. Energy saving is S until the model size is fixed | G (method) / S (number) |
| XP9 | FP8 history buffer for temporal accumulation | Reduced-precision temporal buffers are used in shipping upscalers | Halves history bandwidth against FP16. Quality impact must be tested | G (method) / S (quality) |
| XP10 | Border-only inpaint after warp (XeLL Pro+), sized to the revealed area | Warp and fill is research-stage | HNPU work scales with the revealed border, not the frame (est.) | S (kept as research) |
| XP11 | Latency-aware generation: the generator uses the latest input when it is near the display time | Late-input techniques in shipping low-latency stacks (Reflex-class) | Lowers the input-to-display latency of generated frames without a new buffer | S |
| XP12 | Counted multiplier chain: one definition, output frames per rendered frame, per mode (ruled Q6) | None needed | Removes the 4× versus 2–4 generated conflict on the page | G (ruling) |

Note on XP5 and XP6: they change what the XMX units do, so the XeSS thread should confirm the model side. This file only gives the Eventide-side view.

## 2D Kanvas (2DKR, 14A-E; area pending Francis): 12 techs

| # | Tech | Precedent | Numbers it buys | Label |
|---|---|---|---|---|
| KP1 | Hardware damage-region tracking: a dirty bit per 64×64 tile, set by the command ring, so only changed tiles enter the blend chain (ruled route) | Tile dirty bits are used in GPU and display hardware | Blend work scales with damaged tiles. A 1000 × 300 window at 8K covers about 0.9% of the frame (ledger arithmetic) | G (method) |
| KP2 | Lossless layer compression: delta and run-length coding for UI layers (ruled route) | Framebuffer compression is shipping on Intel and AMD | Cuts the 127 to 255 GB/s worst case (ruling Q1). Est. 1.5 to 3× on UI content, not measured | G (method) / S (ratio) |
| KP3 | Static-layer residency: the taskbar strip (8K × 48 px × RGBA8 = 1.47 MB) stays in the 2 MB line buffer and is not re-read from DRAM (ruled route) | On-chip layer caching is standard in compositors and display controllers | Removes the DRAM reads for the taskbar, which is static most of the time. Arithmetic fits: 1.47 MB of 2 MB | G (arithmetic) / S (power value) |
| KP4 | Hardware scroll by display-plane offset: scrolling moves the layer offset, with no blends | Hardware scroll and plane offset are old and standard (display planes, VRR scroll) | 120 Hz scrolling costs no blend work per frame. Supports the "120Hz scroll smoothing <0.5W" claim with a mechanism | G (method) |
| KP5 | Hardware cursor plane on the display path, not in 2DKR | Hardware cursor planes are standard | Cursor motion costs no composition. Keeps cursor power near zero | G |
| KP6 | HDR tone-map through a fixed-function LUT in the blend output stage | Tone-map LUTs are standard in display pipelines | HDR composition without a shader stage. Power cost is S until measured | G (method) / S (value) |
| KP7 | Span-based blend gating: each of the 8 alpha units gates off on rows with no active span | Block gating (Druid DP5 pattern) | Idle units cost near zero on sparse frames (est.) | G (method) |
| KP8 | Premultiplied 8-bit integer blend path for UI layers, with a higher-precision path for HDR | Premultiplied alpha blending is standard | Fewer bits per blend on the common path. Power saving is S | G (method) / S (number) |
| KP9 | Command-ring run-length encoding for rectangle and scroll ops | Run-length command encodings are standard in GPU command streams | Less command bandwidth for repeated ops (for example, a scrolled list is one op) | G (method) |
| KP10 | Slow-layer rate division: a layer updated at 1 Hz (clock widget) is recomposed at 1 Hz, not at panel refresh | Per-region refresh is used in panel self-refresh with selective update | Most UI layers change slowly. Cuts blends on slow layers by the rate ratio (est. up to 120×) | G (method) / S (mix) |
| KP11 | Panel self-refresh handoff with selective update (kept from Z3) | eDP PSR2 | Static desktop below 0.1 W with 2DKR gated | G |
| KP12 | Hardware alpha blend with a per-layer "opaque above" shortcut: layers under an opaque layer are skipped | Occlusion culling is standard in compositors | Skips whole layers under opaque windows. Most windows are opaque most of the time (est.) | G (method) / S (mix) |

## Questions that change page claims

These are the only ones this pass adds. Each one changes a claim on a page, not just a doc.

1. **2DKR scroll claim.** The page could say "120Hz scrolling for under 0.5 W" with or without the hardware plane-offset mechanism (KP4). With KP4, the claim is about the display path, and the page must name the display tile. Options: (A) keep the number and name the mechanism (my pick), (B) keep the number with no mechanism, (C) drop the number.
2. **XeSS headline mode.** The page headline could lead with extrapolation (no added latency, XP1) or with interpolation (more quality per frame, XP2). Options: (A) extrapolation as default with interpolation as a selectable mode (my pick), (B) interpolation as default with the added latency stated, (C) both shown equally.
3. **Druid light-3D floor.** DP7 and DP8 give Druid's floor a mechanism. The page can state the floor per SKU, or state it only as "light workloads". Options: (A) per SKU, numbers from the ruling Q7 (my pick), (B) "light workloads" with no number, (C) drop the floor claim.

Everything else in this pass is a mechanism or method for the notes, and does not change what the pages say.
