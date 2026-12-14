# Shader performance (Xe5 V2)

Shader speed ≈ useful lanes per instruction × instructions issued per clock × share of clocks not stalled × clock. Each item attacks one term.

- **Kept: variable wave width, 4-thread base waves ganged to 8/16/32 at runtime (grounded + research).** Replaces V1's fixed 32-wide wavefronts; the compiler sets a default width per shader and hardware gangs or splits 4-thread base waves live. Precedent: Variable Warp Sizing (NVIDIA Research, ISCA 2015): +35% on divergent code, no loss on convergent, ~5% core area; simulated. The page's "32-wide wavefronts" line must change.
- **Kept: scalar/uniform datapath per XVE (grounded).** Runs wave-uniform math and branches, freeing vector lanes; makes the tier-0 uber-shader cheap. Precedent: AMD scalar ALU, NVIDIA uniform datapath (Turing).
- **Kept: cross-thread multi-port issue (semi-grounded).** FP, INT/math and XeAVX ports each fed every clock from different threads; no compiler pairing needed. Chosen over AMD-style in-thread dual issue. (Extended to 4-issue in ipc.md.)
- **Kept: out-of-order memory returns + async bulk-load engine (grounded).** Cache hits no longer wait behind misses (precedent: AMD RDNA 4). A copy engine streams tiles into L1/SLM while shaders run (precedent: NVIDIA Hopper TMA).
- **Kept: thread compaction for all shaders (speculative).** Hardware regroups threads by branch taken in any shader, not just RT. Proven for RT (Intel TSU, NVIDIA SER); general case is research-grade (dynamic warp formation, MICRO 2007).
- **Kept: low-latency inline XMX5 path for cooperative vectors (grounded).** Any shader calls XMX5 directly (Shader Model 6.9 cooperative vectors) for neural materials and neural texture decompression.
