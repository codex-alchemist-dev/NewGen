# Elementalist V2: open questions for Francis (Dec 18)

V1 conflicts found by the verbatim audit (V1-AUDIT.md §4). Francis decides each one. No recommendation is given (coordinator, Dec 18).

- **Q1.** **XMX5 baseline.** The body says "2× the per-clock throughput of XMX4E", but the stat says "2× TOPS/unit vs XMX2 per clock" and the gen-on-gen box says "+340%" vs XMX2.
- **Q2.** **XeSS version.** The SKU pages say "XeSS 3 (XMX5-accelerated)". The hub and the Elementalist page say XeSS 5.0.
- **Q3.** **XeSS engine.** The hub says XeSS 5.0 is "powered by HNPU XMX5", and the HNPU page runs it on the HNPU. The Elementalist page says XMX5 "generates whole intermediate frames" for XeSS 5.0.
- **Q4.** **API.** The hub says "DirectX 13 … OpenCL 3.1". The SKU pages say "DirectX 12 Ultimate (FL 12_2) … OpenCL 3.0".
- **Q5.** **Clocks.** The hub's E1080 boost is "2.5 GHz". The SKU pages give 2.04–2.45 GHz.
- **Q6.** **AI TOPS.** The hub has ~67,830 (×4), ~16,958 per tile. The SKU pages have 67,584 and 16,896.
- **Q7.** **Balanced profile.** The hub says "Arc E1080 1 tile; others sleep". The TD page's 15–45 W row says "E1080 tiles dark", and its low-power gaming row says "LPiGPU only (E1080s gated)".
- **Q8.** **iGPU vs dGPU.** The Sonoral page says "an Elementalist dGPU"; every other page says iGPU.
- **Q9.** **VR output hardware.** The tile catalog says VRV1/VRV2 "output hardware" is on every Elementalist tile. Francis's V2 rule says no scan-out hardware in a GPU.
- **Q10.** **Xe2 shaders.** "256 in Xe2/Xe4E" is wrong: Xe2 has 128 per core (already in v1-reconcile).
- **Q11.** **BVH width.** "industry-standard two" is wrong: Xe2 is 6-wide (already in v1-reconcile).
- **Q12.** **FOveros bandwidth.** "3.2 TB/s" bisection vs the hub's "448 Tbps" (already in v1-reconcile).
