# I/O tile V2, round 2: coordinator challenges (Dec 18 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC):** every V2 proposal in this file (IO-A to IO-S) is rejected for now: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". Kept as history only. See `V1-AUDIT.md` for what the V2 work missed or contradicted in V1. Decisions Francis made himself still stand.


Every item here is PROPOSED. Figures: `io_v2_round2.py` (CALC lines come from it; the rest are engineering estimates, EST). This round also corrects one round 1 claim (§2.1).

---

## 1. Idle with nothing plugged in: ≈1.6 mW (was ≈50 mW)

Round 1 kept every Port Core's PHY in retention with its PLL running (≈10 mW per port). Round 2 **power-cuts** every Port Core, PHY and PLL included, and leaves only plug detection awake.

| Always-on item | mW (EST) |
|---|---|
| USB-C plug detect, 4 ports (CC-line toggling at low duty) | 0.12 |
| Always-on wake island: wake state machine + 8 KB port-config retention | 0.50 |
| 10GbE energy detect (link-pulse sniff once per second) | 0.50 |
| Control link to HWTD and PSM, sleep state | 0.30 |
| Power-switch off-leakage across ≈50 mm² of gated cores | 0.10 |
| Input Core waiting on an I3C in-band interrupt (built-in keyboard) | 0.05 |
| Light Dock loss-of-signal photodiode | 0.05 |
| **Total** | **≈1.6 mW (CALC), under the ≤5 mW target** |

**Plug to link-up (USB-C / TB6), from cable insertion:**

| Step | Time | Basis |
|---|---|---|
| CC attach debounce | 100–200 ms | USB Type-C tCCDebounce, spec minimum 100 ms |
| Port Core power-up and PLL lock | ≤0.05 ms | EST; runs inside the debounce, so it adds nothing |
| Power Delivery contract | ≈30–50 ms | EST, typical PD exchange |
| USB4 / TB6 link training | ≤50 ms | EST |
| **Total** | **≈180–300 ms**, set by the USB-C spec, not by the tile | |

A device that stays plugged in and wakes from sleep skips the debounce: link back up in ≤1 ms (EST).

Must come true: 10GbE energy detect at ≈0.5 mW on 14A-E (a 10GBASE-T PHY's own detect mode is often far higher; the sniff duty cycle is what makes it fit).

## 2. Light Dock energy, idle and wake

### 2.1 Energy per bit, everything counted (corrects round 1)

| Part | pJ/bit (EST) |
|---|---|
| Optics: laser share, modulator, detector | 0.02–0.05 |
| Self-coherent receive (pilot tone sent as the local oscillator, so only light carrier recovery is needed) | 0.10–0.30 |
| AES-256-GCM | 0.20 |
| Tunnel framing and FEC | 0.10 |
| **Total** | **0.42–0.65 pJ/bit (CALC)** |

At full rate, 2.4 Tbps each way: **2.0–3.1 W** for the tile side (CALC). The same bits over copper at 4–6 pJ/bit cost 19–29 W, so Light Dock is **about 6–14× more efficient** end to end. **Correction:** round 1 said "about 200×" and "≈1.2 W". That compared optics alone and left out receive DSP and framing. The deck and V2-DESIGN now carry the corrected figures.

### 2.2 Power states while a dock stays connected

| State | What is on | Tile power | First-byte wake |
|---|---|---|---|
| L-Active | Wavelengths scale with demand (λ-Scale, §6) | up to 2.0–3.1 W | none |
| L-Idle | One wavelength up for control, time and keys; the other 11 parked | ≈0.11 W (CALC) | ≤0.1 µs: an 80 ns burst preamble (coherent burst-mode receivers use 52–80 ns preambles) |
| L-Dark | All wavelengths parked; the loss-of-signal photodiode and a 1 Gb/s OOK monitor stay up | ≈2 mW (EST) | ≤2 µs (EST): drivers and receivers power up; rings keep their tuning with no heater (decided athermal rings with NV trim), then the burst preamble |

HWTD drops to L-Idle after ≈1 ms without traffic and to L-Dark after ≈100 ms (EST policy). Basis: burst preambles of 52–80 ns from Photonics 12(1):68 (2025), "Coherent Optics for Passive Optical Networks".

## 3. eGPU on PCIe 6.0 ×16 over Light Dock

- **Cable:** one single-mode fibre carrying 12 O-band wavelengths, plus a copper pair for dock power. The connector sits at the chassis edge (Q6).
- **Reach:** 2 m standard, ≤10 m rated (EST). At 1310 nm, dispersion is negligible over this length, and fibre loss (≈0.35 dB/km) does not matter. The limit is the connector loss budget.
- **Retimers:** none on the link. Light replaces the copper channel that would need them. The dock's optical engine drives the GPU slot over a short trace (≤10 cm), so the dock needs no retimer either. A copper PCIe 6.0 ×16 cable at 2 m would need retimers, each a multi-watt part (EST).
- **Dock-side engine power:** about 0.9–1.3 W at the full ×16 rate, both directions (CALC: 0.42–0.65 pJ/bit × 2.05 Tbps). The dock decrypts the eGPU flow too, because every bit on the fibre is sealed.
- **Latency, one way (2 m):** 10 ns of fibre + 1 ns transmit + 55 ns per 16 KB tag unit + about 20 ns for the two engines ≈ **85 ns** (CALC). The round trip is ≈0.2 µs, which is 0.002% of an 8.3 ms frame (120 Hz). A command submit and a frame read-back each add about 0.1 µs.

## 4. The 48 GB/s stripe

- **Per slot:** PCIe 6.0 ×4, 64 GT/s, NVMe 3.0 (V1), ~24 GB/s sequential each. Two slots give 48 GB/s.
- **Tile power at 48 GB/s read:** PHY 1.5–1.9 W at 4–5 pJ/bit on 384 Gbps of read traffic; the return direction is narrowed by L0p (≈0.3 W) and the root complex plus VMD logic takes ≈0.3 W. **≈2.1–2.5 W** (CALC). SSD power is separate, and NVMe 2.3 Power Limit Config lets HWTD cap it.
- **Failure behaviour, proposed default "Mirror-Read":** VMD RAID-1 across both slots. Reads split across both mirrors at **48 GB/s**; writes go to both at **24 GB/s**. If one drive fails, the array keeps running on the other at 24 GB/s with no data loss. On a hot-swap replacement, it rebuilds a 4 TB drive in ≈170 s at full rate (CALC), or slower as Tier 5 background work.
- **RAID-0 (opt-in):** 48 GB/s for both reads and writes, with no redundancy. If one drive fails, the volume is lost. The PSM flags the volume at creation.
- **Degraded link:** if one slot trains down (for example to ×2), the stripe weights itself to each slot's measured bandwidth so the faster slot isn't held back. NVMe 2.3 Rapid Path Failure Recovery covers path loss.

## 5. Core i500 keypress

**Compared with V1:** V1 states no keypress path for i500. Its "classic always-on design" uses the conventional OS input stack, about 0.3 ms (the figure 2D Kanvas round 12 uses). The proposed path is faster:

| Path on i500 | Handler runs at | Wake energy per key |
|---|---|---|
| V1 conventional (OS input stack) | ≈300 µs | not stated |
| V2, DP core power-gated, woken per key | ≈24 µs (12× faster) | ≈20 µJ (EST: 15 µs restore + 5 µs handler at ≈1 W) |
| V2, DP core held clock-gated ("Typing Hold") | ≈9 µs | ≈3 µJ per key, but ≈20 mW of hold leakage |
| LP Island families (LPE core), for reference | 9–19 µs | ≈2 µJ |

**Input Core (new):** a small microcontroller core on the I/O tile, a Port Core like the others. It owns I3C/SPI input, debounce, key repeat, the Echo Lane record and the ring write. It raises the CPU interrupt at the same moment it fills the ring, which cuts the I/O-side share from ≤1 µs to ≤0.5 µs (EST). It cannot make the app's handler run without a CPU core, so it shortens the path but does not replace the core.

**Default, proposed:** gate per key. At 15 keys/s that costs ≈0.3 mW (CALC), against ≈20 mW for Typing Hold. Typing Hold stays as an HWTD choice for games and other uses that need ≈9 µs.

## 6. One fibre: dock, eGPU and display together

One Light Dock fibre carries every flow at once. Need Technologies runs **per flow**, and each flow has its own power state.

| Flow | Tier (V1 order) | Gbps worst case |
|---|---|---|
| Two 8K 240 Hz 10-bit panels on the dock, uncompressed | 1 | 478 (CALC) |
| Audio, input, time, control | 1–2 | ≈1 |
| Dock storage over TB6 tunnels | 3 | in the TB6 line |
| eGPU, PCIe 6.0 ×16 | 4 | 1,024 |
| Four TB6 ports' worth of dock devices | 3–5 | 640 |
| 10GbE | 5 | 10 |
| **Sum** | | **≈2,153 of 2,400 (90%)** (CALC) |

- **Per-flow QoS:** the Need Engine schedules flits from every flow onto all 12 wavelengths together. Display keeps a reserved slot, so it never waits behind the eGPU. I/O-added jitter stays ≤0.11 µs, as in round 1.
- **λ-Scale:** HWTD lights only as many wavelengths as total demand needs, in 200 Gbps steps. A dock with one 4K panel and a keyboard runs on one wavelength (L-Idle power). A panel sitting at Refresh on Demand near 0 Hz frees its share.
- **Per-flow power states:** each flow is Active, Idle (reserved slot kept, no traffic) or Parked (no slot; wakes in ≤2 µs through L-Dark rules). An eGPU between frames parks without dropping the PCIe link: the tunnel keeps PCIe L0p state across the park.
- **Return path:** if the eGPU renders for the laptop's own panel, frames come back up the fibre in the other direction (4K 240 Hz ≈60 Gbps), using the dock-to-laptop half of the link.
- Must come true: ≥90% sustained link efficiency with flit-level mixing of flows.

## 7. Items added this round (all PROPOSED)

- IO-O **Deep Port Cut**: every Port Core fully power-cut at idle; tile idle ≈1.6 mW.
- IO-P **Light Dock states** L-Active, L-Idle and L-Dark, with first-byte wake ≤0.1 µs and ≤2 µs.
- IO-Q **Mirror-Read** as the default stripe: 48 GB/s reads, survives a drive failure.
- IO-R **Input Core** on the I/O tile.
- IO-S **One Fibre**: every dock flow on one fibre, with per-flow Need Technologies, λ-Scale and per-flow power states.

New questions for Francis: Q10, Mirror-Read (survives a failure) or RAID-0 (48 GB/s writes too) as the default stripe; Q11, whether Typing Hold is ever the i500 default.
