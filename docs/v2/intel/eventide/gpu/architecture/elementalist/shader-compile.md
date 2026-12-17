# Shader compilation on Elementalist V2

## Real-world baseline (grounded, Dec 2026)
- Shader compilation is software on the CPU. Front end (HLSL → DXIL/SPIR-V via DXC) runs at the studio; back end (IR → GPU ISA) runs in the driver on the player's CPU at PSO creation. Microsoft plans SPIR-V as the interchange format from Shader Model 7.
- Intel back ends: IGC (LLVM-based, vISA finalizer) on Windows; Jay in Mesa on Linux (default for Xe2/Xe3 from Mesa 26.3: ~10% faster runtime than BRW, compiles 55% faster than BRW and 66% faster than the Windows driver).
- Xe2 GRF: 8 threads per XVE × 128 regs × 64 B = 64 KB per XVE. Large GRF mode = 256 regs but half the threads. Xe3 adds Variable Register Thread (VRT) and 10 threads per XVE.
- Since Gen12, Intel uses software scoreboarding: the compiler encodes dependencies per instruction.
- Stutter mitigations shipping today: driver disk caches, Steam Fossilize, Intel Precompiled Shaders (cloud-compiled, 13 Steam games, 1.3× to 5×+ load time), Microsoft Advanced Shader Delivery (broadly available Oct 21 2026 on Intel/AMD/NVIDIA/Qualcomm).
- No shipping or published accelerator exists for shader compilation specifically. GPU-native compilation is only analytical estimates so far (arXiv 2512.11200, 2–5×).

## Where compilation runs on Eventide
- **Kept:** no CPU cores inside the GPU. FOveros 2.0 makes package CPU cores effectively as close (compile takes ms, the hop takes ns).
- **Kept:** HW Thread Director gets a shader-compile job class, steered to Arctic Wolf cores so compiles never preempt game threads. Arctic Wolf exists on every SKU, including Atom phones (Druid), so this covers all of Eventide.
- **Kept:** tiered compilation. A fast low-optimization version first, the optimized version swapped in a frame or two later. Precedent: JVM/V8 tiers, Mesa RADV fast-link then optimize.
- **Open:** compile-friendly additions to Arctic Wolf (allocation, hashing, wide bitset units for liveness/interference). Francis has a separate idea here; it goes through the coordinator.
- Caveat: a standalone Arc E-series card in a non-Eventide PC still compiles on the host CPU.

## Further compile-side levers (all kept, strongest first)
1. **Kept: fully dynamic pipeline state in Xe5, plus prolog/epilog parts (grounded).** Most compiles come from state baked into a PSO: vertex layout, blend, render-target format, sample count. The game still creates every PSO, but if Xe5 handles that state in hardware the driver reuses one compiled binary across PSOs that differ only in it, so a new PSO is a cache hit instead of a recompile. Where state must be compiled in, use small prolog/epilog shader parts (precedent: Mesa RADV). Precedent: Vulkan extended dynamic state and shader objects.
2. **Kept: OoO wave dispatch makes compiles cheaper (grounded).** Xe5's out-of-order wave dispatch and 512-entry ROB tolerate imperfect instruction order. The compiler can skip most scheduling and SWSB encoding, and quick-tier code runs close to optimized.
3. **Kept: three-tier ladder.** Tier 0 is a prebuilt uber-shader with zero compile, tier 1 a fast Arctic Wolf compile, tier 2 fully optimized. Xe5 runs uniform state branches on a scalar path so the uber-shader stays fast. Precedent: Dolphin emulator ubershaders.
4. **Proposed (Francis left the ISA wording to our discretion, Dec 17: "your discretion. Whichever is better."): Xe4E-compatible binaries run on both GPUs; Xe5-native binaries are Elementalist-only; caches survive driver updates.** Druid is Xe4E with its own instruction set (Francis: "Druid is build on... Not Xe5"). V1's Elementalist spec table lists "ISA compat Xe4E backwards", so one Xe4E binary runs on both Druid and Elementalist. Xe5-native binaries (512-lane cores, XMX5, RTU5 and other Xe5 features) run only on Elementalist; the driver ships or compiles them where Elementalist's own features matter. Cache entries are keyed on ISA (Xe4E or Xe5) and ISA version, not driver version, so they survive driver updates. The compile front end runs as the HWTD compile job class on the CPU cores; any shared shader IR is a driver-compiler detail, Proposed, not a V1 or hardware claim.
5. **Kept: profile-guided recompile from hardware counters (speculative).** Per-shader counters (register pressure, stall reasons, spills) feed the tier-2 recompile; XeAPO per-title profiles carry learned settings to the next launch. Needs: counters cheap enough to leave on.
