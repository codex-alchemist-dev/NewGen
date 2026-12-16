# Round 41: speculation loop on ranks 46-59

Research only, not V2. Everything is **proposed**; Francis decides. Numbers: `loop_ranks46_59.py` / `.out` ((A) = assumption).
This loops every item never looped before: A7, CAM5, C7, XB2, C4, H2, ST2, DSP1, P4, D2, A1, C3 and A8. With this round, every ranked item has had at least one loop.

## Changes
| Item | What the loop found | Status |
|---|---|---|
| **C4** CXL 3.2 / 4.0 | The dock-memory half is the same thing as tile-tech **IO3** (CXL Type-3 tier in the dock, managed by tile-tech Z5 hardware tiering). Only the two-machine pooling idea is left, and it can ride tile-tech IO2 Dock Light Port. | N → **M** (C4=tile-tech IO3) |
| **CAM5** per-pixel night-video denoise | V1 IPU already has "Per-Scene Denoising" (multi-band NR whose strengths AI adapts per frame). CAM5 adds a per-pixel neural stage on video. At 4K60 it needs 10-25 TOPS, which is 11-28 % of V1's 88 TOPS LPNPU, or ~0.16-0.40 W at V1 LPNPU efficiency (used here only as a power reference; question 7's default still runs video denoise on the IPU's neural fabric). As a one-frame pipelined stage it adds 16.7 ms, which fits V1's 40 ms video path if the classic stages stay under ~23 ms (A). Complements tile-tech I4 (learned demosaic + denoise, stills only). | N → **E** (extends V1 Per-Scene Denoising) |
| **A8** high-speed Ethernet / RDMA | V1's I/O tile already lists Intel 2.5GbE (802.3bz). A8 is the Xeon step up: 100-400 GbE RDMA moves a 2 TB ZAM checkpoint in 0.7-2.7 min instead of ~109 min. Also answers v1-hub-tiles open question 36 ("Ethernet speed"). | N → **E** (extends V1 2.5GbE) |

## Narrowed or paired (no status change)
- **C7 MRAM retention** stays E (extends 06E Vault Ferro NV flops). SRAM-side retention is already covered by tile-tech L1 Island retention SRAM, K4 Still Kache and R2-IPU-1 IGZO eSRAM. So C7 narrows to **flop state on 04A and 14A-E tiles**: a few Mbit per tile (A), ~4-8 µJ per power-cut at ~1 pJ/bit (A).
- **A7 pose unit** stays E. Its kHz IMU path is the same feed that tile-tech R5-3 Audio Late-Latch uses (2 kHz IMU), so one IMU front end serves both. That ties A7 to A2's sensor front end.
- **H2 LPDDR6-PIM** stays N. Atom, Atom Ultra and Core i500 have no ZAM (V1 SKU pages), so tile-tech Z3 never reaches them. H2 is the only near-memory decode route for those families.
- **ST2 near-storage filter** stays N. It shares the I/O-tile path with tile-tech IO4 (storage → ZAM direct).
- **DSP1 one-lane iDP Lite** stays N, low priority. It is the phone-side counterpart of tile-tech DS4 iDP-O, the dock-side optical link.
- **XB2 AV2 display-stream encoder** stays N. Question 21 (AV2 vs VDC-6P) is unchanged.
- **C3 photonic external I/O** stays E. It complements tile-tech IO2 Dock Light Port: C3 is socket-to-socket and rack, IO2 is the dock.
- **P4, D2, A1**: no new overlap found; they stay E.

## Net effect
- One merge (C4 into tile-tech IO3), which makes 10 merges in total. Reconciled in round 49: 10 merges into tile-tech, r31-r41: 7 whole items (C2 → P1 is outside the 59 rows; C10, C5, TH1, XB1, C9 and C4 are the 6 M rows) and 3 partial merges whose remainders stay live (C6's NTN half → W2, leaving G1; CAM2 genlock → B3, leaving CAM3-4; ST1's P2P path → IO4, leaving ST1b). 59 rows − 6 M rows = 53 live.
- Two re-labels, N → E (CAM5, A8).
- Every ranked item has now been looped at least once.

> **Update (round 103):** endurance check: retention-grade STT eMRAM (10^6) allows only ~274 power-cuts per day over 10 years. C7 therefore saves NV state on deep cuts only (≤~100/day per tile), and shallow gating keeps retention latches. A high-endurance ferroelectric lifts the cap. See round103/108-C7-ASSUMPTION-AUDIT.md.
