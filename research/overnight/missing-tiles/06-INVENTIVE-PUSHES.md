# Inventive pushes: NewGen-original ideas that come from combining candidates with V1

Speculation loop output. Each idea combines a candidate with something V1 (or a Francis decision) already has. All are S (speculative) unless marked. Each lists what would have to come true. None is decided.

## 1. Burst-scheduled power (A4 × V8 HyperBOOST)
V8 HyperBOOST fires UHP octets in a known order (1-4-6-3-8-5-7-2) in 8-40 ms windows, pre-scheduled by the HWTD. Load steps are therefore known in advance. A regulator layer that pre-charges each core's rail a few µs before its turn can cut the voltage-droop guardband that chips normally carry for unpredictable steps (typically several % of Vdd, G as a general fact).
**Payoff:** that recovered margin goes to frequency or power. Rough rule: a few % of Vdd ≈ a few % of clock at fixed power, or ~2× that in power at fixed clock (P ∝ V²f).
**Must come true:** regulator response in µs (integrated VRs do this, G) and HWTD handing the schedule to the regulator (V1 already says it pre-programs the PMIC).

## 2. Decay-as-feature KV memory (C1 × Francis's IGZO 2T0C Kache tier)
Gain cells leak, so they need refresh. KV caches have tokens and bits of very unequal value (Kelle 2025, G as research). Refresh important tokens and MSBs; let unimportant LSBs decay. Memory that is "worse" than SRAM becomes better for this job.
**Must come true:** IGZO retention long enough (seconds-plus reported in literature) and accuracy holding at aggressive decay (Kelle shows small perplexity loss at its settings).

## 3. Beam-raced pose (A7 × CRT-VR raster scan × XeLL Pro+)
A raster display paints top to bottom; a kHz pose stream lets the Display Engine warp each scanline band with the freshest pose just before the beam reaches it. At 2,400 Hz panel refresh this is the only way tracking keeps up with the panel (deep/A7).
**Must come true:** Display Engine accepts sub-frame pose updates; IMU prediction over 1-3 ms is good (G).

## 4. Healthiest-octet V8 (A3 × V8 HyperBOOST × Venusmont spares)
Lifecycle monitors rank every UHP core's margin. The V8 sequencer picks the 8 healthiest for each burst and rotates wear. On Xeon 500 with 288+ SPE cores, a core that ages out is retired and the count drops by one invisibly.
**Must come true:** on-die margin agents accurate to tens of mV (proteanTecs-class agents, G).

## 5. Tags in the ECC (B1 × V1 inline ECC on Xeon 500)
Memory tags ride in metadata bits the inline-ECC layout already carries, so tagging costs no visible capacity on Xeon SKUs; the Kache SRAM hot tier caches tags so checks never wait on ZAM's +40% latency.
**Status update:** this turned out to be grounded, not speculative. AmpereOne already stores MTE tags in spare ECC bits (SECDED-128+4+9, or SymbolECC-64-14+2 with 99.98% unbounded-fault correction), arXiv 2511.17773. The NewGen part is only the Kache hot-tier tag cache.

## 6. Dark-lane photonics per AFFINITY profile (C3 × AFFINITY "dark fibre leaks nothing")
External optical link lanes light up per profile: dark on battery, UPI-class (1-2 Tbps) on adapter, full 64-128 Tbps docked. Keeps a 128-640 W link (at 1-5 pJ/bit) from ever existing outside the dock.
**Must come true:** laser/modulator wake in µs-ms (ring modulators need thermal tuning; lane wake time is the open question).

## 7. Post-quantum-signed silicon health (A3 × C2 × EGP attestation)
The chip signs its own lifetime health log (aging, margins, in-field scan results) with ML-DSA-87 inside the PSM. A fleet, a buyer of a used laptop, or an insurer can verify the silicon's condition cryptographically.
**Must come true:** nothing exotic; it is composition of A3 + C2 + EGP. Novel as a product feature (no one markets "verified chip health" today, as far as I found).

## 8. SONAR + UWB presence fusion (B4 × V1 SONAR)
V1 SONAR detects presence from Wi-Fi Doppler within ~3 m. UWB adds cm-accurate ranging and angle. Together: the machine knows who (paired phone/watch via UWB) is where, for lock-on-leave, spatial file handoff, and per-person audio zones in Klangkerne.
**Must come true:** UWB in Killer S1 (B4) and antenna placement for angle-of-arrival (G on phones today).

## 9. Spatial haptics from acoustic ray tracing (B6 × Sonoral/SoRT)
SoRT already computes per-source impulse responses at 0.0% frame cost. Low-frequency parts of those responses can drive haptic actuators, so a controller or palm rest "feels" where a sound came from, with B&O tuning the mapping. Sony DualSense proves audio-driven haptics sell (G).
**Must come true:** a haptic engine in Klangkerne (B6) and a mapping that feels right (tuning work, S).
