# Round 170: P2 second pass (secure biometric mode on LPNPU)

> **Update (round 225):** Third pass: Windows ESS (MS Learn, Feb 2026) runs the face match as VBS code, no NPU path. P2 default = PSM-owned LPNPU match returning a signed result to VBS. Rank 22 unchanged (round225/248).

Research only; everything here is proposed. Francis decides. P2 is rank 21 (value 1.70, confidence 0.85, status E). It extends V1's PSM "Windows Hello Hardware Root" (credentials bound to Pluton).
- **First audit (r116, round116/121):** grounded P2 on Apple's Secure Neural Engine portion, Windows Hello ESS and Qualcomm SPU. It also added the time-shared-LPNPU scrub requirement.
- **Numbers re-checked across:** r5, r108 (A9 boundary), r116 and r162.

## V1 check (first)
- r116's grep stands. V1 protects the stored credential ("Biometric credentials are bound to Pluton hardware…") but names no protected *matching* path. P2 extends that; it is not a re-proposal.
- **A9 boundary is kept (r108, r162).**
  - A9 gates camera frames, the indicator, and (r162) PSM-signed camera firmware.
  - P2 isolates the *matching* compute that A9's sealed IR path feeds.

## A/S numbers still open
| # | Number | Label after r116 | Status |
|---|---|---|---|
| 4 | ~0 area (mode control, scrub, key unwrap) | A | Kept |
| 5 | **A time-shared LPNPU is safe with an SRAM/buffer scrub + no debug** | A, new requirement | **Weakest: checked this round** |

## Weakest item: is a scrub enough on a time-shared accelerator?
Fresh evidence says the scrub must be wider, and it must also cover timing.
1. **Residual state beyond SRAM.** "Whispering Pixels" (TU Berlin, Jan 2024) leaked data through **uninitialised registers** on Apple, NVIDIA and Qualcomm GPUs.
   - What leaked: pixel data, CNN intermediates and LLM output.
   - How much: 16 consecutive pixels per kernel on NVIDIA, 256 on Adreno.
   - Fix it proposes: clear the newly allocated register window in firmware.
   - **Lesson for P2:** the secure-mode entry/exit scrub must cover **register files, accumulators and pipeline latches**, not only SRAM and weight buffers.
2. **Power-gating timing channel.** GATEBLEED (NC State, MICRO 2025) uses **power-gating timing differences in Intel AMX** with an unprivileged timer program.
   - It infers training-set membership (81 %) and mixture-of-experts routing (100 %).
   - The authors say a real fix needs hardware redesign.
   - **Lesson for P2:** V1 Eventide power-gates aggressively (Darkmont "<1ns gate transitions"; never-sleeping LPNPU). During a biometric match, the LPNPU's power and clock state must be **pinned**, with no gating or DVFS transitions that other code can observe. The match should also run in **constant time** (fixed layer schedule, no data-dependent early exit).

- **Result:** #5 moves from A to a **G-motivated requirement set**. Proposed secure-mode rules:
  - (a) scrub SRAM, buffers, register files and accumulators on entry and exit;
  - (b) pin power and clock state during the match;
  - (c) use a fixed-schedule, constant-time match;
  - (d) no debug or trace (DBG1 PSM lock).
- **Apple's dedicated-portion route** (the r116 alternative) avoids (a) and most of (b) by construction. That makes it the safer default on SKUs where LPNPU area allows. Francis's call, unchanged.
- **Trade-off up front.** Pinning power during the ~tens-of-ms match costs a few mW for that window, which is negligible. Constant-time scheduling removes early-exit savings on easy matches.

## Verdict
- Confidence stays 0.85, value 1.70, rank 21.
- #5 is now grounded by two published attack classes, and the rule set is widened (register scrub, power pinning, constant time).
- No top-10 change, so MORNING-BRIEF and HANDOFF are untouched.

## Sources
- Pustelnik, Sass, Seifert, "Whispering Pixels: Exploiting Uninitialized Register Accesses in Modern GPUs", arXiv 2401.08881 (Jan 2024): https://arxiv.org/html/2401.08881v1 (fetched).
- NC State News, GATEBLEED (8 Oct 2025, MICRO 2025): https://news.ncsu.edu/2025/10/ai-privacy-hardware-vulnerability/ (fetched).
- Apple Secure Neural Engine, Windows Hello ESS, Qualcomm SPU (via r116).
