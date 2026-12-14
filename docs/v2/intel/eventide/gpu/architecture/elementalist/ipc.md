# Xe5 IPC research (V2)

IPC gains cost little power compared with clock gains; these also feed Druid V2.

- **Kept: runtime uniform/affine value detection (research).** Hardware spots same-value or simple-stride lanes and executes them once on the scalar unit. Precedent: Collange 2009; Kim et al., MICRO 2013. Not shipped anywhere.
- **Kept: register-file cache with operand reuse (grounded).** A tiny operand cache beside the ALUs serves most reads, guided by compiler reuse hints. Precedent: modern NVIDIA cores (arXiv 2503.20481).
- **Kept: fiber-style thread-register decoupling, all shaders (research).** Threads become lightweight PCs sharing the register pool; active count changes mid-kernel. Precedent: FIBER (arXiv 2608.19628), 1.4–2.5× on AI kernels, <0.1% area, simulated. Graphics gains unproven.
- **Kept: zero-skipping lazy loads (research).** Precedent: LazyGPU (ISCA 2025): 1.08× average, 1.28× at 50% sparsity, 1.52× LLaMA 7B, ~0.009% area, simulated.
- **Kept: 4-issue per XVE (semi-grounded).** Up to 4 instructions per clock from up to 4 threads: FP, INT/math, XeAVX, scalar. Needs ~12 operands per clock per XVE from the register-file cache and 4 ready threads.
- **Kept: register-interval prefetch for GRF-L4, plus LPNPU prediction.** Precedent: LTRF (arXiv 2010.09330): +31–34% with an 8× larger, 6.3× slower main file, within 5% of ideal; simulated.
- **Kept: decoupled affine warp per Xe5 core (research).** Precedent: DAC (ISCA 2017): +40.7% geomean, −20% energy, ~1% area; simulated.
- **Kept: multi-path divergence execution (research).** Precedent: ElTantawy et al. (HPCA 2014): +32% harmonic mean, up to 7×; simulated.
- **Kept: hardware work-graph scheduler (grounded).** On-chip queues let Xe5 launch its own follow-up work (D3D12 Work Graphs, mesh nodes).
