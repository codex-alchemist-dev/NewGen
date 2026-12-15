# Headline routes: how V1's boldest claims come true

*2026 evidence for the 8 most speculative routes (1, 3, 4, 9, 10, 23, 24, 25) is in [SPECULATION-LOOP-2.md](SPECULATION-LOOP-2.md).*

Overnight research (not V2). This is internal ammunition: for each bold V1 headline, the most inventive grounded route that makes it true. Each one gives:
- the real precedent it builds on
- how hard it pushes
- what must come true

Labels: **(G)** = grounded (real, shipped or published); **(S)** = speculative (a push past today). These labels are for internal research only and never go on pages. Nothing here is decided; Francis decides. Where the V2 work already has a ruling, it's named, not re-proposed.

---

### 1. "448 Tbps of aggregate bandwidth at 0.08 pJ/bit — a 31× efficiency gain" (Hub, FOveros 2.0)
- **Precedent (G):** Lightmatter's Passage™ M1000 already moves 114 Tbps across a >4,000 mm² photonic interposer (Mar 2025). Microring modulators with WDM are standard silicon-photonics building blocks.
- **Route:**
  - 448 Tbps is about 4× M1000. One route: ~42 waveguide buses × 64 wavelengths × ~168 Gb/s PAM-8 (V1's own modulation). **(S on the λ count, G on PAM-8 rings.)**
  - At 0.08 pJ/bit, the whole fabric at full load costs 448 Tb/s × 80 fJ ≈ **36 W**. That's a small share of 2 kW. V1's "dark fiber-optic interconnects leak nothing" gates it to ~0 in Supersaver.
- **Must come true:** ~80 fJ/bit end to end, including laser wall-plug and SerDes (S). Comb lasers and thermal-tuning-free rings are the two levers. The V2 work already carries a 10 fJ/bit "attojoule" stack as a stretch input.
- **The 31×:** it holds against the hub's own 2.5 pJ/bit electrical baseline. Against UCIe's 0.25–0.5 pJ/bit it's 3–6× (COMPETITOR-CLAIMS row 21). Framed "vs equivalent electrical links *at this bandwidth and reach*", the 31× is the right comparison, because UCIe at package-scale reach and 448 Tbps needs repeaters and retimers.

### 2. "Tile-to-tile signaling latency drops by ~70%" (Hub)
- **Precedent (G):** RC-limited unrepeated copper runs ~50 ps/mm. SiN/Si waveguides run ~7 ps/mm (group index ~2).
- **Route:** across a ~30 mm package diagonal, flight time is ~1.5 ns on copper vs ~0.2 ns on light, which is −87% on flight alone (G). Modulator, driver and receiver add tens of ps. V2 carries FOveros at 25–30 ps fixed at every reach, so an end-to-end −70% leaves margin (G/S).
- **Must come true:** E/O and O/E conversion stays under ~100 ps per hop (S, near today's best).

### 3. "Kache Kore™ … 4 GB … functions as cache-latency DRAM for the entire APU" / "40× AMD V-Cache" (Hub)
- **Precedent (G):** AMD stacks 64 MB SRAM per CCD die. The Ryzen 9 9950X3D2 reaches 192 MB (Mar 2026, verified). Hybrid-bonded SRAM tiers are shipping technology.
- **Route:**
  - V2 already rules on this: SRAM hot tier + IGZO 2T0C gain-cell tiers, central, about 3–4× SRAM capacity per area (S).
  - Address-interleaved slices put the nearest slice one photonic hop from every tile. Hot-line promotion keeps ~8 ns on the SRAM tier (S).
  - The "40×" is exactly right against one 96 MB V-Cache die (4,096/96 = 42.7). Against the 192 MB part it is ~21×, still an order of magnitude.
- **Must come true:** IGZO tiers hold lines for seconds with refresh hidden by promotion (S). Each tier's power density stays within the V2 stacking study's limits (G from V2 HotSpot).

### 4. "V8 HyperBOOST … an effective 10 GHz across 8–40ms burst windows" (Catalog, Solar Eclipse)
- **Precedent (G):**
  - Computational sprinting (Raghavan et al., HPCA 2012)
  - Activity migration for thermal relief (Heo, Barr & Asanović, ISLPED 2003)
  - Slipstream processors (Purser & Rotenberg, 2000)
  - Real cores reach 6.2 GHz (i9-14900KS)
- **Route:** one thread rides the octet in the firing order 1-4-6-3-8-5-7-2. Each core sprints while the previous one cools, so the thread always sits on a cold core at peak clock (G concept).
  - The rest of the "effective" comes from the idle octet members running a slipstream/runahead copy that pre-resolves branches and prefetches.
  - Then a ~6.5 GHz core (the V2 Solar Eclipse turbo) delivers 10 GHz-equivalent throughput on burst-friendly code (S).
- **Must come true:**
  - Migration under ~100 ns, with state carried via the shared L0/L2 and the hardware Thread Director (S).
  - "Effective 10 GHz" is defined as performance-equivalent, which V1's word "effective" already does.

### 5. "Max Turbo 6.0 GHz" (Hub, Solar Eclipse)
- **Precedent (G):** the i9-14900KS's 6.2 GHz (Intel ARK). V2 has 6.5 GHz.
- **Route:** the V1 number sits inside shipped history. The V2 6.5 GHz is a +5% step on a 2028 node with backside power (G/S).

### 6. "Scheduling latency <100ns hardware" / "OS dependency: None" (Hub, TD)
- **Precedent (G):** GPU warp schedulers decide every cycle. Intel's real Thread Director already does hardware classification and hands hints to the OS. V2 has HWTD as scalable "director cores".
- **Route:** at ~2 GHz, 100 ns is 200 cycles. That's ample for a classify→pick→steer pipeline that keeps per-core telemetry in SRAM. Context movement is the slow part, so the TD pre-warms (V1's "cache pre-warming before threads become runnable") (G/S).
- **Must come true:** the OS exposes run queues the hardware can own. A custom OS ("NewGen's custom OS" in V1) is the vehicle (S).

### 7. "The exact same silicon that sips 0.5W on a park bench becomes a 2,000W monster in its dock" (TD)
- **Precedent (G):** per-tile power gating (Lunar Lake, Meteor Lake tiles). Datacenter accelerators already run around 1 kW per package.
- **Route:**
  - Low end: everything except the LP Island, LPNPU and display path is power-cut. FOveros links go dark.
  - High end: per the V2 floorplan HotSpot, the canon VC-fin dock (pumpless, wick-loop vapor chamber) holds the locked B6c layout at **94.7 °C at 2 kW** (G as a model result, S as hardware).
- **Must come true:** a 4,000:1 power range through one package's power delivery. Per-tile VRs (FIVR lineage, G) plus the dock's external supply (V1: V8 HB "requires external PSU + cooler") cover it.

### 8. "Supersaver 0.8W · Reading on the train … Screen at 0Hz between page turns … The OS ticks only when you do." (TD)
- **Precedent (G):**
  - Panel Self Refresh
  - LTPO panels at 1 Hz
  - Memory-in-pixel LCDs and e-paper that hold an image at 0 Hz
  - Linux NO_HZ tickless kernels
- **Route:** POWER-BUDGET found V1's always-on parts at ≈0.84 W. The route to 0.8 W and below is already in V1: hand wake-on-voice to the **GNA at 45 mW** instead of the 0.5 W LPE path. That saves ~0.45 W, giving a ~0.4 W floor (G arithmetic on V1 numbers). The Thread Director's own power parks to a single root director core (fits the V2 HWTD ruling) (S).
- **Must come true:** the display holds the page at 0 Hz in-panel (MIP-style, G). The TD's parked state draws in the tens of mW (S).

### 9. "256 TOPS" HNPU at "~6–8 W sustained" (HNPU)
- **Precedent (G):** Lunar Lake's NPU is 48 TOPS INT8. HNPU's own table shows **120 TOPS INT8**, which is already 2.5× Lunar Lake on a like-for-like basis.
- **Route:** INT2 packs ~4× the MACs of INT8 in the same datapath area and energy (G, first-order). 04A density plus a 32 MB scratchpad that keeps weights on-die removes most DRAM energy (G/S).
- **Must come true:** about 32–43 TOPS/W at INT2 at the system level (S, near published low-precision accelerator results).
- **Copilot+:** "6.4×" is INT2 vs an INT8 bar. The like-for-like figure is 120/40 = **3× Copilot+** at INT8, still a strong line (G).

### 10. "88 TOPS. Under One and a Half Watts." (LPNPU)
- **Precedent (G):** published compute-in-memory macros report hundreds of TOPS/W at 4-bit (ISSCC literature).
- **Route:** 88 TOPS / 1.4 W ≈ 63 TOPS/W at its lowest listed precision (INT4). Near-memory or in-SRAM MACs on 06E (the efficiency node) close the gap between macro and system (S).
- **Must come true:** about 63 TOPS/W at the system level, including data movement (S).

### 11. "The Engine That Never Sleeps" / "Sub-mW Idle Power" (GNA)
- **Precedent (G):** Intel's GNA has run always-on audio and vision inference since Ice Lake at milliwatt power.
- **Route:** GNA 5.0 on 14A-E at 45 mW active, <1 mW idle, as V1 states. It is the cheapest always-on listener on the chip, which is why it also closes route 8 (G).

### 12. "~67,830 TOPS" across 4× E1080 / "~5× RTX 5090" (Hub)
- **Precedent (G):** RTX 5090 = 3,352 TOPS (FP4, sparse).
- **Route:**
  - 16,958 TOPS per tile is 5.06× the RTX 5090 at matching precision.
  - V2 has each E1080 at 305–309 mm² of 04A logic split over 2 tiers. 04A's density step (V2: 85×-class) plus a constant 9.635 TOPS per XMX5 unit across 1,760 units per tile gives the figure (G as arithmetic on V1 data, S as node density).
- **Must come true:** the 04A density and energy targets (V2 node threads). FP4 sparsity as the stated precision.

### 13. "Enables 4× E1080 tiles to present as single render device" (Hub)
- **Precedent (G):** three shipped multi-die GPUs.
  - Apple M1 Ultra joins two dies through 2.5 TB/s UltraFusion and shows one GPU.
  - AMD MI300X runs 8 XCDs as one device.
  - NVIDIA B200 joins two dies through a 10 TB/s die-to-die link.
- **Route:** 448 Tbps = **56 TB/s** aggregate, which is 5.6× B200's die-to-die link (G arithmetic). The hardware arbitration V1 names is the MI300X-style approach (G).

### 14. "The first Arc tier to decisively surpass dedicated desktop flagships … in every metric" (Hub)
- **Route (G, from V1's own numbers):**
  - FP32: 5.4× RTX 5090.
  - Pixel fill: ~1.9×.
  - Memory bandwidth: ZAM 5–6 TB/s vs the RTX 5090's 1.79 TB/s, ~3×.
  - Memory capacity: 2 TB (V2 ZAM) vs 32 GB.
  - Every listed metric is ahead.
- **Must come true:** list the metrics with the claim, since raw fill is the slimmest margin.

### 15. "3W floor" / "no shutdown" (Druid)
- **Precedent (G):** per-shader and per-EU power gating on Intel and AMD iGPUs.
- **Route:** one EU stays live at ~3 W while the rest gate (V1: "Min active 3W (single EU)"). The Thread Director's power-cut in Supersaver is the separate, deeper state (G/S).

### 16. "Zero 3D ALUs. Zero shaders. Zero Z-buffers." / "<1W active" (2DKR)
- **Precedent (G):** the blitter lineage (Amiga, IBM-PC era), display hardware overlays and Windows Multi-Plane Overlay, which composites the desktop without 3D.
- **Route:** a fixed-function scanline compositor needs only a few mm² and well under 1 W. V2's floorplan proposes ~10 mm² for full V1 parts. That lets every 3D GPU sleep at the desktop (G).

### 17. "16K at 1200Hz on a single cable" (Hub, Display)
- **Precedent (G):** VESA Display Stream Compression (visually lossless, ~3:1) is shipped.
- **Route:** active pixel rate is 16,384 × 9,600 × 1,200 Hz = 188.7 Gpx/s. That gives:
  - **3.77 Tbps** at 20 bpp (10-bit 4:2:2)
  - **4.53 Tbps** at 24 bpp (8-bit RGB)
  - **5.66 Tbps** at 30 bpp (10-bit RGB)
  - Blanking adds a few percent on top (CVT reduced blanking).
  - With DSC 3:1, even 30 bpp is ≈1.9 Tbps, which fits V1's 3.07 Tbps PCIe 6.0 ×16×3 (G arithmetic).
- **Push (S):** a single optical cable using the FOveros WDM lineage carries it uncompressed.
- **Must come true:** a monitor that accepts it.

### 18. "Below the industry 1Hz floor to true refresh-on-demand" (Hub, AFFINITY)
- **Precedent (G):** LTPO panels reach 1 Hz. Memory-in-pixel panels and e-paper hold images at 0 Hz.
- **Route:** combine in-panel image hold with self-refresh, so the link idles between updates (G).

### 19. "World-first AV2 hardware encode" (Hub, BionzXR)
- **Precedent (G):** the AV2 1.0 spec shipped May 2026, and no hardware encoder exists yet (SUPERLATIVES).
- **Route:** reuse AV1 encode blocks (motion search, transforms) and add AV2's new tools. A 2028 ship date beats the usual 2–3 year spec-to-silicon lag (G/S).

### 20. "Full ProRes hardware encode at 8K120" (Hub)
- **Precedent (G):** Apple's M-series media engines encode ProRes in hardware at 8K. ProRes® is Apple's registered mark (Reg. 6916630). Third parties ship under Apple's authorized-products program.
- **Route:** licensing (G) plus BionzXR's 8 cores on the Xeon tier (G/S).

### 21. "201 Megapixels. Zero Compromise." (IPU)
- **Precedent (G):** 200 MP phone sensors ship today (Samsung ISOCELL 200 MP family).
- **Route:** IPU 8.2 processes one sensor generation ahead (G).

### 22. "Eight Bands. One Intelligence." (Killer S1)
- **Precedent (G):** Wi-Fi 7 Multi-Link Operation runs several bands at once. OPPO's MariSilicon line (Zeku closed 2023) shows OPPO's RF-silicon history.
- **Route:** two radios with MLO across bands add up to eight. On Atom Ultra DX, two full-size S1s bond (V1) (G/S).

### 23. "Real acoustic ray tracing … for 0.0% frame cost" (SoRT, Klangkerne)
- **Precedent (G):** AMD TrueAudio Next, NVIDIA VRWorks Audio and Steam Audio all trace sound, but on the GPU or CPU.
- **Route:** a dedicated 04A die hybrid-bonded under the DSP. GPU frame cost is then 0% by construction (G). Audio tracing needs far fewer rays than graphics and updates at audio-block rate, so 118 mW typical is plausible (S).
- **Must come true:** the RT die fits the area (open item: 4 × 7.2 mm² vs 18 mm²; V2 floorplan note).

### 24. "Z-Angle Memory … 5–6 TB/s" (Hub, ZAM)
- **Precedent (G):** ZAM is real (Intel + SAIMEMORY, prototypes FY2028). HBM3E runs about 1.2 TB/s per stack today.
- **Route:** 8 stacks at ~0.7 TB/s each already gives 5–6 TB/s, a conservative figure. V2's 256 GB/stack (2 TB total) is the capacity push (S).

### 25. "0.4nm-class GAA w/ GaNSi gate material" / "peak 850 W/m·K" (Hub, 04A)
- **Precedent (G):**
  - GaN alone is ~130–230 W/m·K.
  - Boron arsenide measured ~1,300 W/m·K (2018).
  - CVD diamond (~2,000) is bonded to GaN in RF transistors today.
- **Route:** "peak 850" fits a GaNSi stack with a BAs or diamond spreading layer near the channel. V2 already renames the transistor as RibbonFET 3 (2D CFET) (S).
- **Must come true:** a high-κ spreading layer that bonds at back-end temperatures (S).

### 26. "+22% IPC uplift vs 14A at same frequency" (06E)
- **Route:** V2 ruled 06E an IPC-focused node: more FO4 per cycle at target clock, so a shallower pipe and lower cycle latencies. The 06E thread ran gem5 on it (V2 canon; not re-proposed).

### 27. "Tile yield rate >98%" (14A-E)
- **Route (G arithmetic):** Poisson yield Y = e^(−D₀·A). A 20 mm² tile at a mature D₀ of 0.1/cm² gives e^(−0.02) ≈ 98%. Small tiles on a mature node give the number directly.

### 28. "Five core types … 376 cores … complexity is managed by … silicon, not software" (Hub)
- **Precedent (G):** Xeon 6900E ships 288 E-cores in one socket. GPUs schedule thousands of warps in hardware.
- **Route:** the HWTD director-core hierarchy (V2: one per compute tile and one per GPU, with a root) scales like a GPU scheduler (G/S).

---

**Every headline has a route.** Most rest on shipped precedent (G); the speculative parts are pushes on known levers: fJ/bit photonics, IGZO tiers, INT2/INT4 efficiency, migration latency and high-κ spreaders. Each route also states what must come true.
