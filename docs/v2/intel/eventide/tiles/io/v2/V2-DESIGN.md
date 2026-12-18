# I/O tile V2: design (I/O Controller · Intel 14A-E)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC):** every V2 proposal in this file (IO-A to IO-S) is rejected for now: "this does not inspire confidence that ANY of your threads ever even analyzed their V1s". Kept as history only. See `V1-AUDIT.md` for what the V2 work missed or contradicted in V1. Decisions Francis made himself still stand.


**Status before the Dec 18 rejection: every item was PROPOSED.** This is the per-tile V2 for the I/O tile alone. The earlier combined IO/Killer/PSM work (`../NOTES.md`, `../ROUND-3.md`, `../ROUND-4.md`) was rejected as a pitch on Dec 18; it is used here as material only, re-checked and re-proposed where it still holds. Nothing from it is lost: §9 maps every earlier item to where it lives now.

V1 framing, quoted: `V1-FRAMING.md`. Figures: `io_v2_figures.py` (CALC lines come from it). Sources: `SOURCES.md`. Questions: `QUESTIONS-FOR-FRANCIS.md`.

Rules followed: V1 figures stay (160 Gbps symmetric, 240 Gbps boost, ~24 GB/s NVMe, 4 TB6 ports, Need Technologies' five tiers in V1 order). Node is 14A-E (locked). HWTD gates every block; the PSM may request, HWTD decides. Every chip idles below 1 W. No page plans, no SKU pages.

## V1 technologies (every one stays unless V2 names what supersedes it)

Quoted from V1. Sources and full quotes: `V1-AUDIT.md`. "Carried" means V2 keeps it as V1 wrote it.

| V1 technology | V1 wording | V2 status |
|---|---|---|
| Process node | "I/O Controller · Intel 14A-E"; "3rd-gen RibbonFET with Backside Power Delivery"; "Wider design rules for higher yield; SRAMs optimized for density"; "Most cost-efficient node on package" | Carried (14A-E locked) |
| Interconnect | FOveros 2.0, "FiberOptic-VEROS Photonic Interconnect", "Co-developed with Lightmatter USA", "on-package optical mesh", "Up to 448 Tbps", "~0.08 pJ/bit", "copper used for low-latency control paths" | Carried. Francis's 16-QAM primary pick clashes with V1's PAM-8; listed in QUESTIONS-FOR-FRANCIS C2 |
| Core architectures the tile serves | Solar Eclipse (UHP), Sunset Cove (DP), Venusmont (SPE), Lunar Eclipse (UHE), Darkmont (LPE), steered by the Hardware Thread Director at "sub-100ns latency"; per family as on the family pages (i500: "Solar Eclipse (UHP) + Sunset Cove (DP) only") | Carried |
| GPUs on the I/O path | Arc Elementalist E1080 (up to ×4, "PCIe presentation single device"), Arc Druid; eGPU "Thunderbolt eGPU enclosure" | Carried |
| Hardware Thread Director | "a smart mux/demux layer between cache, cores, GPU command queues, and I/O. It receives telemetry from every tile" | Carried |
| Thunderbolt 6 | "160 Gbps symmetric", "240 Gbps Boost (unidirectional)", "Built on the USB4 v2 foundation", "×2 physical lanes (PAM4)", "PCIe Gen 5 tunnelling (64 Gbps per ×4)", "DP 2.1 UHBR20 tunnel", "4" ports, daisy-chaining | Carried |
| TB6 backward compatibility | "Thunderbolt 3, 4, 5, and USB4 v1.0" (tile); "TB4, TB5, USB4, USB-C" (hub) | Carried (the two lists differ; question for Francis) |
| Bandwidth Boost | "up to 240 Gbps unidirectional to that port" when "an external display with iDP or DP 2.1 UHBR20 is connected" | Carried |
| PCIe 6.0 root complex | "PAM4", "64 GT/s per lane", "×4 (NVMe) / variable", "2 (independent)", "NVMe SSDs and memory-attached devices", "external accelerators, media interfaces", "A separate lane pool from the TB6 controller" | Carried |
| iDP reservation | "reserves a portion of its PCIe 6.0 fabric for the iDP display protocol — a private, low-latency tunnel"; "iDP over TB6 tunnel"; Display: "unified display fabric via PCIe 6.0 ×16×3" | Carried (the path is open question A1) |
| NVMe 3.0 | "~24 GB/s sequential", "PCIe 6.0 ×4", "2", "M.2 2280 / U.2 Form-Factor", "hot-swap NVMe slots" | Carried |
| USB4 Gen 5 | "80 Gbps", "×2 physical lanes", "2 (shared with TB6)", "USB 3.2 Gen 2x2 / Alt Mode" | Carried |
| Ethernet | "Intel 2.5GbE · 2.5 Gbps · ×1 lane (PCIe Gen 3) · 1 · Ethernet 802.3bz"; "Intel 2.5GbE on-package" | V1 text restored; Francis's 10GbE pick (S4) clashes, listed in QUESTIONS-FOR-FRANCIS C1 |
| DisplayPort | "DP 2.1 UHBR20 · 80 Gbps aggregated · 2 (simultaneous)"; "16K@60Hz or 12K@120Hz over a single cable"; Display: "DP 2.1b UHBR20 and HDMI 2.2 serve as fallback bridges" | Carried |
| Intel Need Technologies | five tiers: "Display Tunnels (iDP / DP 2.1)" <100 μs; "Audio Streams (Klangkerne Protocol)" zero-dropout; "Storage (NVMe / PCIe SSDs)"; "PCIe Peripherals (GPUs, Accelerators)"; "USB Bulk Transfer (Mass Storage, Hubs)"; "The TB6 controller carries Intel Need Technologies" | Carried |
| PSM thermal I/O throttling | "dynamically throttling lower-priority I/O when the system approaches thermal limits" | Carried as V1 wrote it; clash with the HWTD rule listed in QUESTIONS-FOR-FRANCIS C3 |
| Klangkerne QoS | "Klangkerne QoS keeps audio latency locked at <1 ms" | Carried |
| VT-d / IOMMU | "isolates each TB6 port and PCIe device to a separate IOMMU domain"; "Per-Port Isolation" | Carried |
| TB6 DMA Security | "Intel DMA Security Certification", "whitelist validation and rate-limiting on each TB6 port" | Carried |
| PSM coordination | "monitors for DMA abuse … can hot-disable a port or enforce stricter rate-limits in real-time" | Carried |
| vPro AMT | "dedicated, encrypted channel", "out-of-band threat detection, remote diagnostics, and secure port management even when the main OS is offline" | Carried |
| CSME firmware signing | "All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME" | Carried |
| VMD (SKU pages) | "Hardware-level NVMe RAID and hot-plug management via the I/O tile." | Carried (SKU-sourced) |
| UFS 5.0 (SKU pages) | "~7 GB/s sustained · phone tiers use on-board UFS, not an NVMe slot" | Carried (SKU-sourced; no V1 page names the host tile) |
| DirectStorage 2.0 | "NVMe storage streams game assets at PCIe 6.0 speeds into DDR6 staging memory"; "zero CPU staging overhead and zero driver-managed buffer copies"; "~32 GB/s" | Carried, per family memory (i500 has no ZAM stage; Core 500 has no DDR6 stage) |
| Dock | "Specialized cooling + power-delivery dock", "liquid-assisted cooling", up to 2,000W | Carried under V1's own name; the rejected "Light Dock" is not this dock |
| Sony camera tethering | IPU "enumerates as a USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode"; "Single USIC" | Carried (TB5 vs TB6 naming is question A6) |
| Tile power-cut | "FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing)"; PSM "all-tile sleep/wake sequencing" | Carried |

## V1 restored (Dec 18, coordinator-approved)

Where the rejected V2 items above differ from V1, **V1 stands**. The list follows `V1-AUDIT.md` §5. Each line states V1's position, which every later V2 round starts from.

1. **The dock is V1's cooling + power-delivery dock:** "Specialized cooling + power-delivery dock", "DOCK PROVIDES POWER + LIQUID-ASSISTED COOLING", "up to 2,000W on the top Core™ Xeon® 9" (SKU pages: "Unleashed dock (liquid-assisted) or OEM cooler"). The rejected "Light Dock" is not that dock and does not reuse its name.
2. **Storage is NVMe 3.0:** "NVMe 3.0 · ~24 GB/s sequential · PCIe 6.0 ×4 · 2 · M.2 2280 / U.2 Form-Factor".
3. **The PSM throttles I/O:** "The Eventide PSM … tile works hand-in-hand with Need Technologies to monitor CPU demand and thermal state, dynamically throttling lower-priority I/O when the system approaches thermal limits." (How this sits with the HWTD rule is in QUESTIONS-FOR-FRANCIS §C.)
4. **Need Technologies Tier 1 is display only:** "Display Tunnels (iDP / DP 2.1) · Frame-locked and preemptive. Any display refresh cycle gets guaranteed latency <100 μs." The five tiers stand as V1 wrote them, with no input added.
5. **The TB6 controller carries Need Technologies:** "The TB6 controller carries Intel Need Technologies" (hub), a framework "built into the I/O Controller tile" (tile page).
6. **DirectStorage 2.0 is V1's:** "NVMe storage streams game assets at PCIe 6.0 speeds into DDR6 staging memory"; "zero CPU staging overhead and zero driver-managed buffer copies"; HWTD "coordinates the pre-fetch engine". It follows each family's memory as the family pages state it: i500 "no Z-Angle Memory"; Core 500 ZAM only; Atom "LPDDR6X primary memory — no ZAM, no DDR6".
7. **The DirectStorage NVMe figure is "~32 GB/s"** (ZAM page). The tile figure is "~24 GB/s"; both are V1 and stand as written.
8. **DMA monitoring and telemetry are V1's:** the PSM "monitors for DMA abuse (excessive memory access, latency anomalies) and can hot-disable a port or enforce stricter rate-limits in real-time"; the Thread Director "receives telemetry from every tile".
9. **Tile power-cut is V1's:** "FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing)"; PSM "all-tile sleep/wake sequencing".
10. **FOveros 2.0 is on-package:** "on-package optical mesh", "~0.08 pJ/bit", "Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides".
11. **The external GPU is V1's:** "160 Gbps TB6 bandwidth delivers 80+ Gbps sustained to a Thunderbolt eGPU enclosure"; on package, "up to ×4" Arc E1080 tiles with "PCIe presentation single device".
12. **TB6 DMA Security:** "All Thunderbolt 6 devices must pass Intel DMA Security Certification. The I/O tile controller enforces whitelist validation and rate-limiting on each TB6 port."
13. **vPro AMT:** "out-of-band threat detection, remote diagnostics, and secure port management even when the main OS is offline".
14. **CSME firmware signing:** "All tile firmware (compute, I/O, memory controllers) is cryptographically signed and verified by CSME before execution."
15. **The iDP reservation:** "reserves a portion of its PCIe 6.0 fabric for the iDP display protocol — a private, low-latency tunnel"; Display: "unified display fabric via PCIe 6.0 ×16×3".
16. **Display fallbacks:** "DP 2.1b UHBR20 and HDMI 2.2 serve as fallback bridges"; "HDMI Forum certification".
17. **PCIe 6.0 roles:** "NVMe SSDs and memory-attached devices"; "external accelerators, media interfaces"; "×4 (NVMe) / variable"; "A separate lane pool from the TB6 controller".
18. **Form factors:** "M.2 2280 / U.2 Form-Factor"; "hot-swap NVMe slots".
19. **Backward compatibility:** "Thunderbolt 3, 4, 5, and USB4 v1.0" (tile page) and "TB4, TB5, USB4, USB-C" (hub). Both are V1 text.
20. **Klangkerne naming:** "Audio Streams (Klangkerne Protocol)"; "Klangkerne QoS keeps audio latency locked at <1 ms".
21. **Display use case:** "true 16K@60Hz or 12K@120Hz over a single cable"; "DP 2.1 UHBR20 · 80 Gbps aggregated · 2 (simultaneous)".
22. **Sony camera path:** IPU "enumerates as a USB 3.2 Gen 2x2 device (20 Gbps) over Thunderbolt 5 alt-mode"; "Single USIC (Universal Serial Interface Controller)"; SKU "native USB-C / Thunderbolt sensor ingestion".
23. **USB negotiation for audio profiles:** "handshaken over the OPPO networking tile's BT/USB negotiiation" (Klangkerne page).
24. **Lineage and node:** "Intel Collaboration"; "I/O Controller · Intel 14A-E"; "3rd-gen RibbonFET with Backside Power Delivery"; "Wider design rules for higher yield"; "Most cost-efficient node on package".
25. **Coherent memory access:** "coherent, low-latency access to the ZAM unified memory pool from CPU, GPU, NPU, audio, display, and I/O domains".
26. **SKU-page I/O entries carried as written:** Core 500 "USB4 Gen 3×2 (40 Gbps)"; i500 F/T "Thunderbolt 6 (host, optional)"; all SKUs "Up to 4" TB6 ports, the listed PCIe configurations and lanes, and VMD "Hardware-level NVMe RAID and hot-plug management via the I/O tile."
27. **Per-family I/O:** no family page states it, so the SKU entries in item 26 are the only V1 source; they apply unless a family page says otherwise.

---

## What V2 adds, in one paragraph

Every port is a Port Core, every byte is scheduled by Need Technologies against HWTD telemetry, every link that leaves the package is sealed, and the tile drops to about 1.6 mW when nothing is plugged in (ROUND-2). Headlines and taglines for the V2 tile are Francis's to set; none are proposed here.

V2 figures (proposed):

| | V1 | V2 (proposed) |
|---|---|---|
| Thunderbolt 6 | 160 Gbps sym / 240 boost, 4 ports | same, plus Boost Flip in ≤1 ms and Lane-Scale |
| Light Dock (new) | none | 2.4 Tbps per direction over fibre, sealed |
| External GPU | "80+ Gbps sustained" | PCIe 6.0 ×16 over Light Dock: 1,024 Gbps, 12.8× |
| NVMe | ~24 GB/s per ×4 slot, 2 slots | 48 GB/s reads across both (VMD Mirror-Read) |
| Ethernet | 2.5GbE | 10GbE (decided S4), MACsec, hardware time |
| Display tier | <100 µs guaranteed | same guarantee; I/O-added jitter ≤0.11 µs |
| Idle, nothing plugged in | not stated | ≈1.6 mW tile |
| Tile bandwidth per direction | not stated | 1.16 Tbps copper, 3.56 Tbps with Light Dock |

---

## IO-A. Port Cores: the tile scales through cores (REJECTED Dec 18; was PROPOSED)

Eventide's principle is scalability through cores. The I/O tile follows it: every external port is a **Port Core**, one repeatable block with its own PHY lanes, protocol adapters, DMA engine, cipher, Need Technologies arbiter slice, VT-d context and telemetry. A SKU instances as many Port Cores as it needs, up to V1's "Up to 4" Thunderbolt 6 ports, plus two PCIe 6.0 ×4 storage cores, one Ethernet core and, on the phone tiers, a UFS core.

- One TB6 Port Core speaks Thunderbolt 6, USB4 v2, DisplayPort 2.1 tunnels, PCIe tunnels and USB 3.2 through the same PHY. That is how V1's "USB4 Gen 5 · 2 (shared with TB6)" works: the USB4 ports are TB6 Port Cores running USB4.
- Port Cores share nothing on the data path. One core's fault, flood or attack stays in that core, which makes V1's "If one port is compromised, the others remain isolated" a hardware fact.
- HWTD sees each Port Core as a core: it gates it, wakes it and gives it a power budget like any other core on the package.
- Based on: the decided 14A-E PHY lineage (64G multi-protocol PHY for PCIe 6.0 and CXL; 112G extended-long-reach SerDes; `nodes/14A-E/tech-roster.md`). Multi-protocol USB4/TB PHYs ship today.
- Area: no added area; it is how the existing 56.3 mm² tile (floorplan model, round 14) is organised.

```
 I/O tile (14A-E)
 ┌──────────────────────────────────────────────────────────┐
 │ TB6 Port Core ×4 │ PCIe6 ×4 Core ×2 │ 10GbE Core │ UFS Core│
 │  PHY·adapters·DMA·cipher·arbiter slice·VT-d·sensors       │
 ├──────────────────────────────────────────────────────────┤
 │ Need Engine (arbiter cores) ◄── HWTD telemetry & gating   │
 │ Light Dock Seal (AES cores) ──► FOveros 2.0 fibre attach  │
 │ Common Time  ·  Input Lane  ·  Port Watch ──► PSM         │
 └──────────────────────────────────────────────────────────┘
```

## IO-B. Lane-Scale and L0p: power follows traffic (REJECTED Dec 18; was PROPOSED; from IO-1, revised)

A TB6 port has two lanes per direction. HWTD runs a port on one lane at 80 Gbps or less and sleeps every lane on an idle port. PCIe 6.0 storage cores use PCIe 6.0's L0p mode the same way: width drops during idle gaps with at least one lane kept up, and full width returns at once.

- Fully loaded TB6 port: 1.3 to 1.9 W (CALC, 4 to 6 pJ/bit over 320 Gbps both ways). One lane: 0.64 to 0.96 W. Asleep: ≤10 mW.
- Lane change ≤50 ms on TB6 (USB4-class renegotiation); L0p width change has near-zero exit latency (Cadence).
- Based on: USB4 lane bonding; PCIe 6.0 L0p ([Cadence](https://community.cadence.com/cadence_blogs_8/b/fv/posts/understanding-pcie-6-0-power-state-l0p-vs-l0s-vs-l1)).
- Area: ≤0.02 mm² of control (EST).

## IO-C. Need Technologies 2.0: the Need Engine (REJECTED Dec 18; was PROPOSED; from IO-2, extended)

The five V1 tiers stay exactly as written and in V1 order. V2 adds the engine that runs them:

1. **Arbiter cores.** One arbiter slice per Port Core plus a small root arbiter. Decisions in ≤100 ns, the same class as HWTD's sub-100 ns decisions.
2. **Flit preemption.** A higher tier preempts at one 256-byte flit: 12.8 ns on a TB6 port, 8 ns on a PCIe 6.0 ×4 link (CALC).
3. **HWTD telemetry in, HWTD budgets out.** Queue depth, stall counters and per-port power go to HWTD every frame; HWTD hands back each tier's budget. The PSM monitors and may request throttling; HWTD decides (coordinator ruling, Dec 17).
4. **Input rides Tier 1.** Keyboard, pointer and pen reports join display tunnels in Tier 1 ("Frame-locked and preemptive"). Proposed as a detail inside Tier 1, not a new tier; question Q4.

- Display tier: I/O-added jitter ≤0.11 µs against V1's <100 µs guarantee, ≈890× margin (CALC).
- Audio tier: same ≤0.11 µs; V1's zero-dropout guarantee and "<1 ms" studio latency hold, now with Common Time (IO-J).
- Area: ≤0.3 mm² (EST).

## IO-D. Boost Flip: Bandwidth Boost in a millisecond (REJECTED Dec 18; was PROPOSED)

V1's Bandwidth Boost gives a display port 240 Gbps one way. USB4 v2 defines runtime transitions between symmetric and asymmetric links (three transmitters, one receiver). V2 makes the flip a Need Engine action: when a boosted display goes idle (V1 Refresh on Demand lets panels sit near 0 Hz), HWTD flips the port back to 160/160 for storage or an eGPU, and flips it to 240 again before the next frame needs it.

- Target flip time ≤1 ms (EST), well under one 120 Hz frame (8.3 ms).
- Based on: USB4 v2 symmetric/asymmetric transitions ([Cadence, USB4 v2 link configurations](https://community.cadence.com/cadence_blogs_8/b/fv/posts/usb4-version-2-0-link-configurations)).
- Must come true: the transition completes in ≤1 ms on our PHY; the spec text read here gives no timing.

## IO-E. Light Dock: 2.4 Tbps of sealed fibre (REJECTED Dec 18; was PROPOSED; from round 3 Dock Fibre Seal, raised)

A dock link leaves the package as light, through a FOveros 2.0 off-package fibre attach, and every bit on it is encrypted by the I/O tile before it leaves.

- **Rate:** 12 wavelengths × 200 Gbps 16-QAM = **2.4 Tbps per direction** (decided FOveros N5 lane format). Round 3 sized 800 Gbps; that could not carry a full-width eGPU, so V2 raises it.
- **What it carries at once:** PCIe 6.0 ×16 to an external GPU (1,024 Gbps), all four TB6 ports' worth of downstream devices (640 Gbps) and 10GbE: 1,674 Gbps, 70% of the link (CALC).
- **Energy (corrected in ROUND-2 §2.1):** 0.42 to 0.65 pJ/bit with optics, receive DSP, AES and framing all counted: 2.0 to 3.1 W at full rate both ways. The same bits on copper at 4 to 6 pJ/bit would cost 19 to 29 W: about 6 to 14× less energy (CALC).
- **Light Dock Seal (cipher):** AES-256-GCM, the cipher family of PCIe IDE, 256-bit keys per CNSA 2.0. Twelve AES cores per direction at 204.8 Gbps each = 2,458 Gbps (CALC). Area ≈0.35 mm² (CALC on EST gate area); power ≈0.96 W at full duplex rate, scaling with traffic, zero when gated.
- **Keys:** attach handshake with ML-KEM-1024 and ML-DSA-87 on the PSM's post-quantum engine; hitless rekey every 2 s at full rate by HKDF-SHA-384; full handshake every 60 min and at every attach; key slots zeroed on undock. Session keys reach the I/O tile over V1's "dedicated, encrypted channel" from the PSM.
- **Latency:** transmit +1 ns; receive +164 ns per 16 KB aggregated tag check at 800 Gbps, less at 2.4 Tbps (strict mode, default).
- **Standby:** the decided N7 spare fibre position gives the dock a standby path.
- Based on: FOveros 2.0 DECISIONS N5/N7; PCIe 6.0 IDE (AES-GCM, FLIT mode); CAST AES-GCM cores (217.6 Gbps class at 7 nm); NSA CNSA 2.0 FAQ; co-packaged optics cutting energy per bit by more than half against pluggables (SemiAnalysis, citing Meta).
- Must come true: a chassis-edge fibre connector and a dock with its own optical engine; 12 comb lines routed to the off-package attach. Who owns the fibre route from package to chassis is Q6.

## IO-F. Internal-slot eGPU (REJECTED Dec 18; was PROPOSED)

V1: "160 Gbps TB6 bandwidth delivers 80+ Gbps sustained to a Thunderbolt eGPU enclosure." V2 keeps that for copper TB6 and adds a second path: over Light Dock, an external GPU gets a full **PCIe 6.0 ×16 tunnel, 1,024 Gbps (128 GB/s) per direction**, the bandwidth of an internal ×16 slot. That is 12.8× V1's eGPU figure (CALC).

- The tunnel is a logical root port on the I/O tile with no package pins; Need Technologies keeps it in Tier 4 as V1 has it ("PCIe Peripherals (GPUs, Accelerators)").
- Added logic: one ×16 tunnel root port and its VT-d context, ≤0.1 mm² (EST).
- Must come true: SKU lane counts ("Max # of PCI Express Lanes 16 / 28 / 64") are read as physical lanes, so a tunnelled ×16 does not change them. Q5.

## IO-G. Straight-Line Storage (REJECTED Dec 18; was PROPOSED; from IO-3, extended)

- **48 GB/s striped.** V1 has two independent PCIe 6.0 ×4 NVMe slots at ~24 GB/s each and VMD ("Hardware-level NVMe RAID and hot-plug management via the I/O tile"). V2 states the combined figure: RAID-0 across both slots, **48 GB/s sequential** (CALC from V1).
- **Flit headroom:** 32 GB/s raw, 29.5 GB/s after flit framing; V1's ~24 GB/s is 81% of that, so V1 holds (CALC).
- **Straight to the stage.** DirectStorage 2.0 (V1: "a staged data path from DDR6 through ZAM to the Kache Kore bLLC") gets NVMe DMA that lands straight in the stage the driver names, with no bounce copy. Compressed assets stay compressed until the GPU's decompress-on-fill engine (kept Elementalist/driver decision) opens them; the I/O tile does not add a second decompressor.
- **SSD power under HWTD.** NVMe 2.3's Power Limit Config and Self-reported Drive Power let HWTD cap and read each SSD like an island.
- **Sealed hot-swap.** PCIe IDE on the hot-swap slots (V1 "hot-swap NVMe slots"), one AES core per ×4 storage core, ≈0.03 mm² each; off for soldered drives.
- Tile share of a 4 KB read: ≤2 µs (doorbell, fetch, DMA, completion), 128 ns of it on the wire (CALC). Flash time belongs to the SSD.

## IO-H. UFS Core for the phone tiers (REJECTED Dec 18; was PROPOSED)

V1 SKU pages: "UFS 5.0 · ~7 GB/s sustained · phone tiers use on-board UFS, not an NVMe slot" (49 SKUs). No V1 page says which tile hosts UFS. V2 puts the UFS 5.0 host on the I/O tile as one more Port Core, so the I/O tile stays the home of every wire.

- Interface ceiling 10.8 GB/s (JEDEC UFS 5.0); V1's ~7 GB/s sustained stays the stated figure.
- Area ≈0.4 mm² with its M-PHY lanes (EST). Gated to zero on SKUs with NVMe.
- Q3 asks Francis to confirm the home.

## IO-I. 10GbE Core (decided S4; V2 detail PROPOSED)

10GbE on the I/O tile is decided (14A-E standards baseline S4). V2 adds:
- **Laptop-class power:** ≤1 W active at 10 Gbps, ≤20 mW in Energy-Efficient Ethernet low-power idle (EST), against the 1.95 W of Realtek's RTL8127 card.
- **MACsec** (IEEE 802.1AE) in hardware, one small AES core, ≈0.002 mm², ≤3 mW.
- **Hardware time** (IEEE 802.1AS) feeding Common Time.
- Area for the PHY and MAC ≈1.5 mm² on 14A-E (EST; analog does not shrink).

## IO-J. Common Time: one clock for every wire (REJECTED Dec 18; was PROPOSED)

Every Port Core stamps traffic with the HWTD timebase the Echo Lane already uses. PCIe Precision Time Measurement carries it to NVMe drives and eGPUs, USB4's time sync carries it down TB6 daisy chains, and 802.1AS carries it over 10GbE.

- Target alignment ≤10 ns between Port Cores on the tile, ≤100 ns to devices (EST). 100 ns is 0.48% of one 48 kHz audio sample (CALC), so daisy-chained audio interfaces, MIDI and capture cards (V1's studio use case) stay sample-aligned, and Klangkerne sees one clock.
- Area ≈0.01 mm² (EST).
- Based on: PCIe PTM (hardware-timestamped link time distribution, [Electronic Design](https://www.electronicdesign.com/technologies/embedded/article/21276422/boost-time-synchronization-accuracy-with-the-pcie-ptm-protocol)); IEEE 802.1AS; USB4 time sync.

## IO-K. Input Lane and Echo Lane (REJECTED Dec 18; was PROPOSED; from IO-7, X3b, round 4)

Carried over unchanged in substance; these are dependencies other V2 threads use.
- **Budget rule (coordinator, Dec 17):** input time runs from receipt at the I/O tile; the device poll is outside it.
- **To 2D Kanvas:** ≤30 µs (doorbell input) or ≤40 µs (built-in keyboard, touchpad, pen and touch over SPI or I3C; plain I2C does not fit: 165 µs for a 16-byte report).
- **To an LPE core (X3b):** ≈9 µs awake, ≈19 µs gated, inside 30 to 40 µs.
- **Core i500 path (X3b-i500, new; family audit PR 723).** V1 Core i500 is "Compute Tile only, no LP Island" ("Solar Eclipse (UHP) + Sunset Cove (DP) only", "classic always-on design"), so it has no LPE core to take the key. Checked Dec 18 against all 20 V1 i500 SKU pages: each has "Compute Tiles 1", "Total DP Cores (Sunset Cove)" 2 (I3), 4 (I5) or 8 (I9), and "Total LPE Cores (Darkmont) Not present · no LP Island on Core i500". On i500, HWTD sends the key straight to a **Sunset Cove (DP) core on the Compute Tile**, the same way:

  | Stage | Budget |
  |---|---|
  | Need Engine arbitration | ≤0.1 µs |
  | Report decode and fan-out (2DKR copy + CPU copy) | ≤1 µs |
  | On-package hop to the Compute Tile | ≤1 µs |
  | HWTD picks the target DP core (V1 "sub-100ns") | ≤0.1 µs |
  | User-level interrupt straight to the app | ≤2 µs |
  | DP core leaves its clock/power gate on its per-island regulator and restores state | ≤15 µs (EST; 04A core, larger state than an LPE core) |
  | Event in the app's ring, handler runs | ≤5 µs |
  | **Total: core gated ≈24 µs; core awake ≈9 µs** | inside 30 to 40 µs (CALC) |

  Must come true: HWTD keeps at least one DP core able to take the interrupt while an input app runs (it may be gated, as costed). The Echo Lane is unchanged on i500, since i500 keeps 2DKR. Core 500 (no Compute Tile) uses the LPE path above.
- **Echo Lane (X3c):** a 16-byte key record reaches 2DKR's private ring in ≤1 µs; secure fields never echo; the PSM holds a lane-kill bit the OS cannot clear. ≤0.01 mm², ≤0.1 mW while typing.
- Wake from a keypress at idle: record in 2DKR at ≤1 µs, Display wake pulse fired in the same step, LPE core restored at ≈71 µs.

## IO-L. Trusted Ports (REJECTED Dec 18; was PROPOSED)

Each PCIe and TB6 Port Core supports PCIe IDE plus TDISP, so a device can be attached to a confidential VM with its link encrypted and its configuration locked. V1 lists TDX on Xeon 500 X7/X9 SKUs; Trusted Ports are what let a TDX guest own an NVMe drive or accelerator directly.

- Based on: TDISP, which builds on IDE's AES-GCM to attach a device securely to a trusted VM ([Synopsys](https://www.synopsys.com/designware-ip/technical-bulletin/tee-device-interface-secure-protocol.html)).
- Cost: shares the AES cores of IO-E and IO-G; ≈0.03 mm² per PCIe core that does not already have one.

## IO-M. Port Watch (REJECTED Dec 18; was PROPOSED; from IO-5, zero added hardware)

Every Port Core already reports BER, optical power, link power and DMA rate to HWTD. HWTD raises alerts to the PSM security tile within ≤1 µs (EST). A fibre tap shows as a loss step on Light Dock. This adds detail to V1's "The PSM tile monitors for DMA abuse … and can hot-disable a port"; the PSM still acts, HWTD carries the signal.

## IO-N. Service-replaceable edge (REJECTED Dec 18; was PROPOSED; open)

Francis's Dec 16 repairability route names service-replaceable edge tiles. The I/O tile sits on the package edge. A swap method is not designed here; Q7.

---

## Tile budget (PROPOSED; EST unless marked)

| Addition | Area (mm²) |
|---|---|
| Lane-Scale / L0p control | 0.02 |
| Need Engine | 0.30 |
| Light Dock Seal (24 AES cores) | 0.35 (CALC) |
| eGPU ×16 tunnel root | 0.10 |
| IDE on hot-swap storage (×2) | 0.06 |
| UFS Core (phone tiers) | 0.40 |
| 10GbE PHY + MAC + MACsec | 1.50 |
| Common Time, Input/Echo Lane | 0.02 |
| **Total** | **≈2.75 mm², about 5% of the 56.3 mm² tile** |

| State | Tile power |
|---|---|
| Nothing plugged in, all Port Cores power-cut | ≈1.6 mW (ROUND-2 §1; round 1 said ≈50 mW) |
| Desk use: one TB6 port on one lane, light NVMe | ≈0.7 to 1.0 W |
| Light Dock at full 2.4 Tbps each way, sealed | 2.0 to 3.1 W (ROUND-2 §2.1) |
| Four copper TB6 ports flat out | 5.1 to 7.7 W (CALC) |

---

## 9. Earlier material, where it lives now

| Earlier item (rejected combined pitch) | Now |
|---|---|
| IO-1 Lane-Scale | IO-B, with PCIe L0p added |
| IO-2 Need Technologies v2 | IO-C Need Engine, plus input in Tier 1 |
| IO-3 NVMe flit path; round 3 §3.3 | IO-G |
| IO-4 / round 3 Dock Fibre Seal (800 Gbps) | IO-E Light Dock, raised to 2.4 Tbps |
| IO-5 telemetry to security | IO-M Port Watch |
| IO-6 service-replaceable edge | IO-N |
| IO-7, X3b, round 4 Echo Lane | IO-K (unchanged in substance) |
| Round 3 §3.4 10GbE MACsec | IO-I |
| Round 3 IDE on NVMe | IO-G, IO-L |
| V1 conflicts list | `QUESTIONS-FOR-FRANCIS.md` §A |

## Family-page check (Dec 18)

Francis's ruling: the V1 SKU pages were generated and partly wrong, so where they conflict with a V1 family page, the family page wins. Every family fact this design uses was re-checked against `Intel/Eventide/Family/*/index.html`:

| Fact used here | Family page says | Result |
|---|---|---|
| i500 has no LP Island, so the key goes to a Sunset Cove (DP) core | Core i500: "Compute Tile only, no LP Island, no NPU, no ZAM"; "Solar Eclipse (UHP) + Sunset Cove (DP) only"; "No Low Power Island — classic always-on design" | Holds. The X3b-i500 path stands. |
| i500 memory is DDR6 | "Conventional DDR6 — no Z-Angle Memory" | Holds |
| Atom / Atom Ultra: no Compute Tile, LPDDR6X, no Kache | Atom 500 / Atom Ultra 500: "No Compute Tile, no Elementalist GPU, no Kache Kore"; "LPDDR6X primary memory — no ZAM, no DDR6" | Holds |
| Core Ultra: ZAM with optional DDR6 | "Z-Angle Memory + optional DDR6 expansion" | Holds |
| Xeon 500: up to 4 Compute Tiles, docked | "Up to 4× Compute Tiles … up to 2,000W docked" | Holds |

These facts come only from SKU pages. No family page states them, and none contradicts them, so they stay and are marked SKU-sourced: the i500 DP core counts (2/4/8), UFS 5.0 on the phone tiers, VMD, the PCIe lane counts (Q5), TDX on Xeon X7/X9, and "USB4 Gen 4×2", which is already outranked by the tile page's "USB4 Gen 5" (A2).
