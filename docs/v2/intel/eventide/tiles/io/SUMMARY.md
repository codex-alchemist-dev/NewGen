# I/O Tile V2: start here (summary for Francis)

This page sums up `NOTES.md` (rounds 1–2, IO-1 to IO-7 and X3b), `ROUND-3.md` (Dock Fibre Seal, link figures, jitter bounds) and `ROUND-4.md` (Echo Lane). Every V2 item is PROPOSED and adds to V1; none changes the tile's point. Where an open question did not need a node decision, the default taken here is marked **(default)**.

## What V1 says (kept as is)
- "Every Wire. Every Protocol. One Tile." All wired connectivity from one isolated 14A-E tile: Thunderbolt 6 (160 Gbps symmetric, 240 Gbps boost, 4 ports), PCIe 6.0 (×4 NVMe ~24 GB/s), NVMe 3.0, USB4 80 Gbps, Ethernet.
- Intel Need Technologies: five QoS tiers. Display tunnels are "Frame-locked and preemptive" with "<100 μs" guaranteed latency; audio has a "Zero-dropout guarantee".
- VT-d domain per port, DMA Security Certification for TB6 devices, and the PSM can hot-disable a port.

## The V2 headline, in figures
- **Encrypted fibre dock:** 800 Gb/s per direction, AES-256-GCM at line rate, 0.29–0.59% overhead, about 0.4 W for 1.6 Tb/s of encrypted duplex traffic. The same traffic over copper TB6 would cost about 7 W.
- **Input path:** keyboard, pen and touch reach 2D Kanvas in ≤30–40 µs and an app's LPE core in ≈19 µs (core gated) or ≈9 µs (awake). Both are measured from receipt at the I/O tile.
- **Echo Lane:** key-down goes straight to 2DKR in ≤1 µs of I/O-side time, with no core wake. That leaves ≥34 µs of the 35 µs budget to 2D Kanvas.
- **Display and audio jitter added by I/O arbitration:** ≈0.11 µs, about 900× inside V1's 100 µs guarantee.
- **Idle:** four TB6 ports with their lanes asleep draw ≤40 mW, plus ≤10 mW of logic.

## Technologies
| Item | What it is | Key figures |
|---|---|---|
| IO-1 Lane-Scale TB6 PHY | HWTD drops a port to one lane at ≤80 Gbps and sleeps the lanes of idle ports | 4–6 pJ/bit, 1.3–1.9 W per full port; ≤10 mW idle port; ≤50 ms lane change |
| IO-2 Need Technologies v2 | V1's five tiers, fed by HWTD telemetry | ≤100 ns decision, 8–12.8 ns flit preemption |
| IO-3 PCIe 6.0 ×4 NVMe | Flit-mode accounting | 29.5 GB/s after the flit layer; V1's 24 GB/s holds; tile share of a 4 KB read ≤2 µs |
| Dock Fibre Seal (IO-4) | AES-256-GCM in the ports, 4 engines per direction, ML-KEM-1024/ML-DSA-87 handshake on the PSM | ≈0.12 mm², 0.32 W at full duplex; 2 s ratchet, 60 min re-handshake; 164 ns strict receive |
| IO-5 Port telemetry to security | BER and optical power go to HWTD, then to the security tile | no new hardware, ≤1 µs alert |
| IO-6 Service-replaceable edge | Edge tile swap (Francis's repairability route) | coupling method open |
| IO-7 Direct input path | Doorbell (A) or SPI/I3C (B) into the I/O tile, then to 2DKR | ≤30 µs (A), ≤40 µs (B); plain I2C doesn't fit |
| X3b | Same report fanned out to an LPE core | ≈19 µs gated, ≈9 µs awake |
| X3c Echo Lane | 16 B key record over the FOveros copper control path into 2DKR's private ring | ≤1 µs, ≤0.01 mm², ≤0.1 mW |
| 10GbE MACsec | One small AES core on the decided 10GbE port | ≈0.002 mm², ≤3 mW |
| PCIe IDE on NVMe | One AES engine per ×4 link | ≈0.03 mm² per link |

## Defaults taken (PROPOSED, so the work can go on)
- **Dock link rate (default):** 800 Gb/s per direction (4λ × 200G 16-QAM on the decided FOveros N5 lanes). It carries all four TB6 tunnels at full rate.
- **Receive mode (default):** strict, meaning frames are released after the tag check (164 ns). Fast mode stays an option for a later security review.
- **PCIe IDE on NVMe (default):** on for hot-swap slots and off for soldered SSDs.
- **Echo Lane (default):** on for every non-secure text field, with a per-app opt-out. Secure fields never echo, and the PSM kill bit closes the lane on the secure desktop.
- **Input bus (default):** I3C for the built-in keyboard and touchpad (~13 µs bus time), and SPI for pen and touch (6.4 µs).
- **Throttling (ruled):** the PSM may request it and HWTD decides.
- **Port sharing (default):** four physical ports, each TB6 and USB4 capable.
- **NVMe lanes (default):** two independent ×4 slots use 8 of the SKU's 16 lanes.
- **Dock fibre route to the chassis connector:** not designed here. It belongs with the FOveros 2.0 / package thread.

## On Francis's morning list (not settled here)
1. **Where iDP runs.** The options are a reserved PCIe 6.0 slice in the I/O tile (IO page), the Display tile's ×16×3 (Display page), or a "TB6 eDP 2.0 tunnel" (SKU pages). Proposed reading: the native panel link is on the Display tile, and the I/O slice carries external DP over TB6.
2. **USB4 naming.** The IO page says "Gen 5"; the SKU pages say "Gen 4×2". Proposed: Gen 4×2 (80 Gbps), which matches the SKU pages.
3. **TB6 PCIe tunnel figures look one generation low.** Proposed: Gen 5 ×4 = 128 Gbps raw, and TB5 Gen 4 ×4 = 64 Gbps.
4. **IO-6 service-replaceable edge.** Wanted for the I/O tile?
5. **Echo Lane privacy.** Is the default (on, secure fields excluded, PSM kill bit) enough, or should it be opt-in?
