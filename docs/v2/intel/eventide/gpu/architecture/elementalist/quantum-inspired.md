# Elementalist V2: quantum-inspired hardware (Dec 15)

Francis: take inspiration from quantum computing (not a real QPU). Assessment: a real QPU tile would be an Eventide tile, not Xe5, and gives no known gain for gaming/LLM inference (cryogenics, no known speedup, data-loading cost). Room-temperature quantum-inspired classical hardware does help.

## Kept (Francis, Dec 15)
- **p-bit sampling blocks, distributed:** in every Xe5 core (ReSTIR light sampling, stochastic filtering, denoiser sampling), the SoRT die (acoustic Monte Carlo) and the HNPU (diffusion/energy-based models, Bayesian uncertainty). Research (Purdue p-computers; Extropic TSU, ~10,000x energy claim is simulated). Big gains speculative.
- **Tensor-network native execution, plus textures/light:** XMX5 contracts tensor-train weights on the fly (CompactifAI: -93% memory, 2-3% accuracy loss); tensor-network textures and light fields decoded in the sampler (research).
- **Annealing (Ising) solver:** simulated-bifurcation unit for BVH treelet order, cross-tile placement, MoE expert balancing. Research (Toshiba SBM).
- **Randomness, split by purpose:** certified crypto TRNG + DRBG per CPU cluster and in the security tile, never shared across security domains (CrossTalk CVE-2020-0543 lesson); fast local entropy seeding Sobol/blue-noise generators in every Xe5 core, the SoRT die and the NPUs. Grounded (Intel DRNG).

Cross-tile items (SoRT, HNPU, CPU, security tile) were sent to the coordinator for their V2 pages.
