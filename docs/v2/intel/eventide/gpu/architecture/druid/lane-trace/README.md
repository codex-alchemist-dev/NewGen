# D2 lane-idle trace (proxy kernels, GPGPU-Sim 4.2)

- **Simulator:** GPGPU-Sim 4.2 (Software Heritage snapshot), SM75_RTX2060 config cut to 8 SMs, 4 sub-cores per SM. Each traced unit is one sub-core (32 lanes), 32 units in total.
- **Tracer:** `tracer-patch.txt` logs the OR of active masks of every non-memory instruction issued per sub-core per cycle. Idle runs are counted for the whole unit, 4-lane groups and 8-lane groups. A group is idle in a cycle only if no issued instruction uses any of its lanes, so interleaved warps are accounted for.
- **Gating model:** Warped Gates parameters: a 5-cycle idle-detect window and a 14-cycle break-even. A run pays back only if it is at least 19 cycles, and the gateable cycles are run − 5.
- **Proxies (`proxies.cu`):**
  - `pixel`: one block per draw. 60% of draws cover 16–127 px, 30% cover 128–255 px and 10% are full, so each draw's last wave has empty tail lanes. 1 in 8 pixels takes a long material branch.
  - `bvh`: 8–47 node visits per ray.
  - `post`: full-screen and fully packed.
  - `reduce`: a shrinking active set.
- Raw output is in `results.txt`.
- **Caveats:** this is CUDA on a Turing-like model, not graphics on Xe4E. A sub-core is not an XVE. Idle cycles include memory stalls. The pixel numbers depend on the draw-size mix above, which is assumed. Gateable lane-cycles are not energy; they scale static energy only.
