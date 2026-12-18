REJECTED pitch (Francis, Dec 18): combined-thread work, superseded by the per-tile V2 report.

# I/O tile (I/O Controller, Intel 14A-E): V2 notes

Status: round 1, PROPOSED items only. Nothing here is decided. Francis decides.
Owner thread: "Design IO, Killer S1 and PSM tiles V2". Scope: docs only.
Node: Intel 14A-E (locked for good; any node change needs Francis's explicit go-ahead).

Figure key: GIVEN = stated in V1. CALC = derived here from a stated formula. EST = order-of-magnitude estimate, not synthesised or measured. Precedent items cite a public source.

---

## 1. V1 framing (verbatim)

Source: `Intel/Eventide/Tile/IO/index.html`, plus the hub (`Intel/Eventide/index.html`) and SKU pages.

- Tile page headline: "Every Wire. Every Protocol. One Tile."
- Tile page: "All wired connectivity from a single isolated tile — Thunderbolt 6, PCIe 6.0, NVMe 3.0, USB4 Gen 5, and 2.5GbE — with Intel Need Technologies ensuring bandwidth is always allocated to what matters most."
- Stats row: "160 Gbps Thunderbolt 6 Symmetric", "240 Gbps Bandwidth Boost Unidirectional", "24 GB/s NVMe 3.0 Sequential Read", "4 × Thunderbolt 6 Ports".
- Tile page: "Thunderbolt 6 represents a generational leap from Thunderbolt 5. Built on the USB4 v2 foundation, TB6 delivers 160 Gbps symmetric bandwidth".
- Tile page comparison table: TB5 "PCIe Gen 4 tunnelling (32 Gbps per ×4)"; TB6 "PCIe Gen 5 tunnelling (64 Gbps per ×4)".
- Tile page: "PCIe 6.0 introduces PAM4 (Pulse Amplitude Modulation 4-level) signalling and achieves 64 GT/s per lane … PCIe 6.0 ×4 configurations deliver up to ~24 GB/s sequential throughput".
- Tile page: "The Eventide I/O tile also reserves a portion of its PCIe 6.0 fabric for the iDP display protocol — a private, low-latency tunnel that bypasses contention with storage and general I/O".
- Need Technologies: "a proprietary QoS (Quality-of-Service) framework built into the I/O Controller tile", with five tiers. Tier 1 "Display Tunnels (iDP / DP 2.1)": "Frame-locked and preemptive. Any display refresh cycle gets guaranteed latency <100 μs." Tier 2 "Audio Streams": "Zero-dropout guarantee". Tier 3 "Storage". Tier 4 "PCIe Peripherals". Tier 5 "USB Bulk Transfer".
- Tile page: "The Eventide PSM (Power & Security Management) tile works hand-in-hand with Need Technologies to monitor CPU demand and thermal state, dynamically throttling lower-priority I/O when the system approaches thermal limits."
- Interface table: "USB4 Gen 5 · 80 Gbps · ×2 physical lanes · 2 (shared with TB6)"; "Intel 2.5GbE · 2.5 Gbps · ×1 lane (PCIe Gen 3)"; "DisplayPort (via TB6) · DP 2.1 UHBR20 · 80 Gbps aggregated · 2 (simultaneous) · iDP over TB6 tunnel".
- Security: "Intel VT-d & IOMMU"; "All Thunderbolt 6 devices must pass Intel DMA Security Certification"; "Each TB6 and PCIe port has its own VT-d domain context"; "The PSM tile monitors for DMA abuse … and can hot-disable a port".
- Hub (`Intel/Eventide/index.html`): "Thunderbolt 6 · PCIe 6.0 · USB4 Gen 5 · NVMe 3.0 · 2.5GbE · Intel 14A-E"; "The TB6 controller carries Intel Need Technologies"; "Up to 4× TB6 / USB4 Gen 5 ports".
- Display page (`Intel/Eventide/Tile/Display/index.html`): "iDP is tunnelled over three independent PCIe 6.0 ×16 lanes — hereafter referred to as ×16×3 configuration." Native path: "iDP 1.0 over PCIe 6.0 ×16×3 is the native path; DP 2.1b UHBR20 and HDMI 2.2 serve as fallback bridges".
- SKU pages (all 107): e.g. A3-533U, "Thunderbolt 6 · 160 Gbps symmetric / 240 Gbps boost; supports Intel×Sony eDP 2.0 tunnel"; "USB4 Gen 4×2 (80 Gbps), USB 3.2 Gen 2×2"; "Thunderbolt Ports: Up to 4".
- HWTD page (`Intel/Eventide/Technology/ThreadDirector/index.html`): the scheduling tile "receives telemetry from every tile" and carries "thermal budget allocation".

### V1 conflicts (flagged for the coordinator, not resolved here)

1. **Display path.** The IO page says iDP runs on a reserved PCIe 6.0 slice inside the I/O tile, and the interface table says "iDP over TB6 tunnel". The Display page says iDP is three PCIe 6.0 ×16 lanes from the Unified Display Engine. The A3-533U SKU says TB6 "supports Intel×Sony eDP 2.0 tunnel". Three different paths, and the name differs (eDP 2.0 vs iDP 1.0).
2. **USB4 generation.** IO page: "USB4 Gen 5 · 80 Gbps". SKU pages: "USB4 Gen 4×2 (80 Gbps)".
3. **PCIe tunnelling figures.** IO page: TB6 "PCIe Gen 5 tunnelling (64 Gbps per ×4)". The same page gives PCIe 6.0 ×4 as "~24 GB/s" (about 192 Gbps). The Gen 5 ×4 figure should be about 128 Gbps raw, so the 64 Gbps figure looks one generation low. TB5 "32 Gbps per ×4" has the same offset.
4. **Throttling owner (coordinator ruling Dec 17: PROPOSED).** HWTD gates everything (Francis's rule). PSM can request throttling; HWTD decides.
   Original V1 text: IO page gives throttling to PSM ("dynamically throttling lower-priority I/O"). HWTD page gives thermal budget allocation to the scheduling tile. Owner needs one answer.
5. **Port count.** IO page: TB6 4 ports, USB4 "2 (shared with TB6)". Hub: "Up to 4× TB6 / USB4 Gen 5 ports". SKU: "Up to 4". Clarify whether the four ports are shared.
6. **NVMe lanes.** Interface table: PCIe 6.0 "×4 (NVMe) / variable, 2 (independent)". Two independent ×4 NVMe slots need 8 lanes. Check the root complex lane count against SKU "Max # of PCI Express Lanes 16".
7. **TB6 standard status.** Public reporting (March 2026) describes a next-generation Thunderbolt built on USB4 v2 with DisplayPort 2.1 (for example, [iClarified, Mar 22 2026](https://www.iclarified.com/87806/intel-announces-next-generation-thunderbolt-based-on-usb4-v2-displayport-21)). The 160 Gbps figure is not confirmed by the sources I reached. Check against Intel's own newsroom before any V2 page quotes TB6 numbers.

---

## 2. Proposed additions (PROPOSED, product voice)

Each item is an addition. None changes a V1 figure. Items marked "needs Francis" would touch a locked node or a locked decision.

### IO-1. Lane-Scale Thunderbolt PHY (PROPOSED)
Each TB6 port has two PAM4 lanes. When a port carries 80 Gbps or less, the port drops to one lane. The HWTD chooses the lane count.
- Gb/s: 160 symmetric with two lanes, 80 symmetric with one lane (GIVEN, then CALC).
- Power per active port: EST ~450 mW at 160 Gbps (about 2.8 pJ/bit), EST ~230 mW at 80 Gbps.
- Idle port with lanes asleep: EST ≤10 mW per port. Four idle ports ≤40 mW, which fits the Francis idle rule (chip idles below 1 W).
- Lane switch: EST ≤50 ms link rebalance (USB4-class renegotiation).
- Cores: each TB6 port is a scalable PHY core, instanced per port (Eventide principle: scale through cores).
- Based on: USB4 lane bonding. Needs HWTD telemetry (a V2 addition, not V1).

### IO-2. Need Technologies v2: telemetry-fed arbitration (PROPOSED)
The five V1 tiers stay exactly as written. The arbiter gets HWTD telemetry (stall and queue depth), so each tier's budget is checked per frame.
- Display tier: keeps the V1 guarantee of <100 µs.
- Audio tier: keeps the V1 zero-dropout guarantee.
- Arbitration decision: CALC ≤100 ns, same class as HWTD's sub-100 ns decisions.
- Area: not estimated (no V1 area and no synthesis run). EST ≤0.3 mm² for the arbiter.

### IO-3. PCIe 6.0 ×4 NVMe path with FLIT accounting (PROPOSED)
- Raw: 64 GT/s × 4 lanes = 256 GT/s, which is 32 GB/s per direction before overhead (CALC).
- Effective: 24 GB/s (GIVEN), so about 75% efficiency. The V2 figure is 24 GB/s sustained under mixed reads and writes (EST, not measured).
- Mixed-load latency: the storage tier keeps its V1 scheduling. Latency per 4 KB read: EST ≤20 µs at queue depth 1.

### IO-4. Inline link encryption for the dock fibre (PROPOSED, open question)
This is the known open item in `v2-notes/FUTURE-V2-PAGES.md`. Options, none chosen:
- Option A: AES-256-GCM inline on each TB6 tunnel. Gb/s: 160 full duplex. Power EST ~0.2 pJ/bit, so about 32 mW at 160 Gbps. Added latency EST ~1 ns.
- Option B: no inline encryption; rely on TB6 authorisation and the VT-d domain per port (GIVEN).
- Open facts: V1 does not say TME-MK covers the fibre exit. The fibre attach is unchecked. See `docs/v2/intel/foveros-2/SECURITY.md`.
- Needs Francis.

### IO-5. Telemetry to the security tile (PROPOSED, zero added hardware)
Each port's BER and power monitors report to HWTD. HWTD raises alerts to the security tile (see the PSM notes). Based on the FOveros 2.0 SECURITY.md zero-cost item.
- Alert latency: CALC ≤1 µs from monitor event to HWTD alert, EST.
- Added area: zero (firmware on existing telemetry).

### IO-6. Service-replaceable I/O edge (PROPOSED, needs Francis)
Francis's repairability route (Dec 16) names service-replaceable edge tiles. The I/O tile is an edge tile, and a swap method is untested here. Open question: coupling method for a swap (optical gap coupling is the candidate). No figures yet.

---

## 3. Open questions for the coordinator (round 1)

1. Which path carries iDP: the reserved PCIe 6.0 slice in the I/O tile (IO page), the ×16×3 Unified Display Engine fabric (Display page), or a TB6 eDP tunnel (SKU pages)?
2. USB4 Gen 5 or Gen 4×2 for the 80 Gbps port?
3. PCIe tunnelling figures: correct to Gen 5 ×4 = 128 Gbps raw?
4. Who throttles lower-priority I/O: PSM or HWTD?
5. Do all four TB6 ports share USB4 lanes?
6. Is IO-4 (inline encryption) wanted for round 2?

No cards go to Francis from this thread.

### IO-7. Direct input path to 2D Kanvas (PROPOSED, V2 detail, not a V1 point change)
Requested by the 2DKR thread: keyboard, mouse and pen input reach 2DKR within 0.1 ms. Ruling (coordinator, Dec 17): the 0.1 ms budget starts when the IO tile receives the report and ends at 2DKR. The device's own poll sits outside it; 2DKR counts a 1 kHz or 8 kHz USB poll separately. V1 states "<100 μs" only for display tunnels (Tier 1). This extends the same budget to input, as a V2 detail.

Latency breakdown (EST unless marked):
| Stage | Budget | Basis |
|---|---|---|
| Tile arbitration (Need Technologies v2) | ≤0.1 µs | IO-2 decision figure (CALC) |
| Tunnel framing and PHY | ≤5 µs | EST for a TB6/USB4 tunnel hop |
| On-package hop to 2DKR | ≤1 µs | UCIe D2D is under 2 ns (public UCIe bound), so the optical path adds fixed overhead only (see FOveros 2.0 notes) |
| 2DKR ingest and composition | ≤20 µs | EST |

Device poll (outside the budget, per ruling): 1 kHz or 8 kHz USB poll, counted by 2DKR separately.
Result, inside the budget: option A ≤30 µs covers all HID. Option B ≤40 µs covers the built-in keyboard, touchpad, pen and touch.

Options (PROPOSED, for round 2):
- A. Interrupt-driven input: a device raises a doorbell and the IO tile reads the packet at once. Removes the 125 µs wait. EST total ≤30 µs.
- B. Direct keyboard, touchpad, pen and touch input over SPI or I3C into the IO tile. EST total ≤40 µs. Correction (round 3): plain I2C does not fit. A 16-byte report at 1 MHz Fast-mode Plus takes about 165 µs on the bus (CALC: 18 bytes × 9 bits). SPI at 20 MHz takes 6.4 µs and I3C SDR at 12.5 MHz about 13 µs (CALC). If the bus transfer counts inside the budget, only SPI and I3C fit.
- C. Keep polled USB HID inside the tile. Not feasible: the host poll-to-tile step would sit inside the budget. Superseded by the ruling.

#### X3b. Key events to an LPE core within 30–40 µs (PROPOSED; 2D Kanvas round 12 need)
The same report fans out to two places at once: 2DKR (budget above) and the LPE core running the app, on the 06E LP Island. Budget runs from IO tile receipt to the app's handler on the LPE core.

| Stage | Budget | Basis |
|---|---|---|
| Tile arbitration (Need Technologies v2) | ≤0.1 µs | IO-2 (CALC) |
| Report decode and fan-out (one copy to 2DKR, one to the LP Island) | ≤1 µs | EST |
| On-package hop to the LP Island | ≤1 µs | as the 2DKR row above |
| HWTD picks the target LPE core | ≤0.1 µs | V1 HWTD "sub-100ns" decisions |
| Interrupt delivery straight to the app (user-level interrupt; Intel UINTR is the precedent, not re-read here) | ≤2 µs | EST |
| LPE core wake, if gated: the LP Island stays powered (V1: "the last domain to power down"); the core leaves its clock and power gate (V1 06E: "Clockgate + power gate in <1ns") and restores state | ≤10 µs | EST |
| Event written to the app's ring buffer and handler runs | ≤5 µs | EST |
| **Total, core gated** | **≈19 µs** | CALC sum |
| **Total, core awake** | **≈9 µs** | CALC sum |

Result: both cases fit 30–40 µs with at least 11 µs of margin. The fan-out adds nothing to the 2DKR path, since both copies leave the tile in the same cycle.
Must come true: HWTD keeps at least one LPE core able to take the interrupt while a 2DKR-input app runs (it may be gated, as costed above). Bus transfer for option B follows the SPI/I3C note above.

Open: which devices carry the 0.1 ms requirement, and whether 2DKR needs it for keyboard as well as pen. Needs Francis (the 2DKR requirement and any new input path).

## 4. Francis morning list (coordinator ruling, Dec 17)
Conflicts 1, 2, 3, 5, 6, 10, 11, 12 and questions a, b, c, e, f, g go on Francis's morning list. IO-7 (2DKR input) is added for round 2, with X3b (LPE core path) and the I2C correction. Not settled in this thread.
