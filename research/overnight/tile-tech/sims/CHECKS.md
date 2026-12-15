# Sim check log (rounds 2–3)

Scaling rule for every CACTI result here: CACTI 7's smallest node is 22 nm. I convert to modern nodes with bit-cell area ratios:
- Intel 22 nm HD cell 0.092 µm² → 18A/N2 HD ~0.021 µm², so **÷4.4**.
- 04A 2D-CFET (speculative): about ÷9.
- Periphery is assumed to scale the same way (optimistic).

| # | Claim checked | Tool | Result | Verdict |
|---|---|---|---|---|
| C1 | IPU "256 MB SRAM + 1 GB eSRAM" on die (V1 IPU page) | CACTI 7, 22 nm, 64 MB point (69 mm², ~1.08 mm²/MB) | 1,280 MB ≈ 1,380 mm² at 22 nm. ≈ 310 mm² at 18A-class, ≈ 150 mm² at 04A-class. The V2 floorplan IPU is 8.7 mm². | The 256 MB fits only as a stacked tier, and the 1 GB has to be another technology. **Reconciliation (fits V1's wording):** read "eSRAM" as embedded gain-cell memory, i.e. 1 GB of IGZO 2T0C tiers stacked under the IPU (the same tech Francis chose for the Kache tiers, ~3–4× SRAM density, so ~4 tiers ≈ 20–25 mm²). For Francis. |
| C2 | HNPU 32 MB scratchpad | CACTI 22 nm (33 mm²) | ≈ 7.5 mm² at 18A-class, ≈ 3.7 mm² at 04A | Fine |
| C3 | Kache Sector Tags 22 MB (dossier 04) | CACTI 22 nm (25 mm², 4.6 ns) | ≈ 5.7 mm² at 18A-class; access ≈ 2–3 ns scaled | Fits inside V1's 9 ns round trip. Fine |
| C4 | Wave Lane 4.9 MB state (dossier 19) | CACTI 22 nm (7.5 mm²) | ≈ 1.7 mm² at 18A-class, ≈ 0.8 mm² at 04A. That is 11–24% of the 7.2 mm² SoRT die. | Keep the state streamed from Kache (~25 GB/s). Dossier 19 updated |
| C5 | FOveros ring tuning (dossier 20) | analytic, sims/foveros_ring_thermal.py | heaters 60–210 fJ/bit vs athermal + NV trim 0.1–0.3 fJ/bit | Enabler proposal |
| C6 | V8 HyperBOOST firing order and cycle length (dossier 01, round 2) | HotSpot 7 block model, transient. 8 cores of 2×2 mm in 2 banks, 40 W burst, duty 1/8 (sims/v8_firing_order_hotspot.py) | Peak over the even-spread case (63.1 °C): 40 ms +54.8 K, 8 ms +39.2 K, 1 ms +6.8 K, 0.2 ms +1.4 K. Coyote 1-3-7-2-6-5-4-8, 5.0 HO 1-5-4-2-6-3-7-8 and a neighbour snake differ by <0.2 K. | An independent tool confirms the round-1 finite-volume result: the cycle length is the thermal lever. The firing order is thermally neutral, so it is free to serve power delivery (see R2-CPU-1). Caveat: the block model lumps each core, so the grid model would resolve hot spots inside a core. |
| C7 | V1 Klangkerne 180 Hz Tiefton crossover | Schroeder frequency 2000·√(T60/V) (sims/schroeder_crossover.py) | living room (60 m³, 0.5 s) 183 Hz. Car cabin 327, bedroom 231, studio 89, hall 49, cathedral 28 Hz. | V1's 180 Hz is exactly a living room's Schroeder frequency, so the physics backs V1. It motivates R2-AUD-1. |
| C8 | 96-bit iDP needs ~6:1 compression (dossier 15) | Standards precedent | VESA DSC is visually lossless at ~3:1 (8 bpp from 24). VDC-M is about 4:1 at 6 bpp. VESA has an open AR/VR compression call for proposals. | 6:1 at 16 bpp from 96 bpp is plausible, because deeper bit depth carries more compressible LSB noise. It needs a new codec class: a "VDC-6P" proposal. |
| C9 | 2DKR Glass Unit ~10 mW at 4K120 (dossier 08) | analytic (sims/glass_unit_energy.py) | Full-screen glass: compute 3 mW. A separate blur pass through the fabric adds ~127 mW of memory traffic; doing it inline from the compositor line buffers adds ~6 mW. | The 10 mW claim holds **only if blur runs inline in the composition stream**. Refined in R2-2DKR-1 |
| C10 | HWTD Thermal Twin cost (dossier 02) | analytic | A ~200-node package RC model with sparse implicit steps (~10 nnz/row) at a 10 µs step costs ~0.4 GFLOP/s. | Trivial for one director core. Feasible |
