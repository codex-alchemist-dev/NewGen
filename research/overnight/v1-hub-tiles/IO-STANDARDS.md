# I/O tile standards vs the real 2026–2029 roadmap (Round 50, reference only)

Research only, not V2. Covers OPEN-QUESTIONS #36: TB6 or TB5, PCIe 6 or 7, USB4 naming, the "Need" name, and Ethernet speed. Every real-world date below is web-checked. Nothing is ruled; Francis decides. Arithmetic is in [IO-LINK](IO-LINK.md) and naming conflicts are in [CROSS-CHECKS](CROSS-CHECKS.md).

## What V1 says (hub and I/O tile page, verbatim)
- Lede: "All wired connectivity from a single isolated tile — Thunderbolt 6, PCIe 6.0, NVMe 3.0, USB4 Gen 5, and 2.5GbE — with Intel Need Technologies ensuring bandwidth is always allocated to what matters most."
- "Thunderbolt 6 · 160 Gbps sym · 240 Gbps boost", 4 ports. The page puts TB6 on a "USB4 v2 foundation".
- "PCIe 6.0 · 64 GT/s per lane · ×4 (NVMe)", 2 ports; NVMe "~24 GB/s sequential".
- Hub: "The TB6 controller carries Intel Need Technologies — the platform's QoS arbitration framework that prioritises latency-critical tunnels (display, audio) over PCIe/USB bulk transfers when bandwidth is contested."
- Catalog (outlier): "Thunderbolt 5", "PCIe 7.0/6.0", "USB4 Gen 4×2".

## The real roadmap (web-checked)

| Item | Real status | Source |
|---|---|---|
| Thunderbolt 5 | Built on USB4 v2: 80 Gbps symmetric, 120 Gbps boost (display), 240 W charging. No Thunderbolt 6 has been announced. | Intel newsroom; Tom's Hardware (Jul 2026) |
| USB4 v2 | 80 / 120 Gbps. In 2026 only Apple and Intel (JHL9580) ship PC controllers. ASMedia targets late 2026 and Via Labs 2027, so PCs with them are expected from early 2027. | Tom's Hardware |
| USB naming | USB-IF now brands by speed: "USB 40Gbps", "USB 80Gbps", "240W". "USB4 Gen 5" and "Gen 4×2" are not real names. | Tom's Hardware (Jul 2026) |
| Beyond 80/120 | Copper is "approaching practical limits". Optical USB-C cables are being commercialised and could carry "future USB4 v3 or USB5" signalling. | Tom's Hardware (Jul 2026) |
| PCIe 7.0 | Final spec released June 2025: 128 GT/s per lane, 512 GB/s bidirectional on ×16. | Tom's Hardware |
| PCIe 8.0 | 256 GT/s. Draft 0.5 released May 2026, ahead of schedule; full spec targeted for **2028**. | ServeTheHome, The Register |
| Client PCIe 6.0 SSDs | Silicon Motion's client PCIe 6.0 controller: **25 GB/s** sequential reads, 3.5 M IOPS, client drives **2028–2029** (igor'sLAB: late 2027). The enterprise SM8466 reaches 28 GB/s. | Tom's Hardware, igor'sLAB |
| Ethernet | Realtek RTL8127 10GbE is a ~$10 chip drawing ~1.95 W, coming to consumer boards. ServeTheHome calls 2026 the 10GbE "tipping point". | Tom's Hardware, Guru3D, ServeTheHome |

## What it shows

1. **PCIe 6.0 + NVMe ~24 GB/s is exactly on the real 2028 client roadmap.** Real client PCIe 6.0 SSDs are announced at 25 GB/s for 2028–2029. V1's figure is realistic, not conservative-by-accident. It is a strength.
2. **Client PCIe 7.0 by 2028 is unlikely.** The spec has existed since mid-2025, but it is aimed at data centres. The catalog's "PCIe 7.0" would be early for client parts; the hub and I/O page's 6.0 matches reality. The Display catalog's "eDP 2.0 over PCIe 7.0" is the outlier.
3. **TB6 at 160 / 240 Gbps is a clean 2× of TB5, but it can't sit on a USB4 v2 foundation,** because v2 tops out at 80 / 120. Real sources point to a USB4 v3 / USB5 base and to **optical** cables for the next step. Optical fits NewGen's FOveros 2.0 photonic story.
4. **USB naming.** "USB4 Gen 5" is not a real name. The real labels are "USB4 v2" or, on boxes, "USB 80Gbps". If TB6 doubles, the matching USB label would be "USB 160Gbps".
5. **Ethernet.** 2.5GbE is what 2024–2025 laptops ship. By 2028, 10GbE is cheap (~$10, ~2 W) and common on desktop boards. 5GbE or 10GbE would read as current for a 2028 flagship; 2.5GbE suits the low-power families.
6. **"Intel Need Technologies"** has no real counterpart and V1 never expands "Need". Real precedent for the idea is Thunderbolt / USB4 tunnel bandwidth allocation and DisplayPort tunnel priority. The name is Francis's call. V1's five-tier priority list (Display <100 µs, Audio, Storage, PCIe, USB) is already a clear spec.

## Options for Francis (none chosen)
- **TB:** A keep "Thunderbolt 6 · 160/240" and change its base to "USB4 v3 / optical-ready"; B fall back to TB5 80/120 (real); C keep TB6 and add an optical-cable mode tied to FOveros 2.0.
- **PCIe:** A keep 6.0 everywhere and correct the catalog (matches the real client roadmap); B 6.0 for NVMe and 7.0 for the GPU / expansion port (aggressive for 2028).
- **USB name:** "USB4 v2 (USB 80Gbps)" if it shares TB5-class lanes, or "USB 160Gbps" if it follows TB6.
- **Ethernet:** 2.5GbE on Atom and Core; 10GbE on Ultra and Xeon (option), or 10GbE everywhere.
- **Need:** keep the name and add one expansion line, or rename. Both are Francis's call.

## Sources
- [Intel: Thunderbolt 5 standard](https://www.intel.com/content/www/us/en/newsroom/news/intel-introduces-thunderbolt-5-standard.htm)
- [Tom's Hardware: The future of USB connectivity (Jul 2026)](https://www.tomshardware.com/peripherals/usb/usbs-next-decade)
- [Tom's Hardware: ASMedia and Via Labs USB4 v2 controllers](https://www.tomshardware.com/peripherals/usb/asmedia-and-via-labs-are-developing-usb4-v2-controllers-still-18-months-away-from-launch)
- [Tom's Hardware: PCIe 7.0 spec finalized (Jun 2025)](https://www.tomshardware.com/tech-industry/pcie-7-0-spec-finalized-with-up-to-512gb-s-speeds-pci-sig-targets-1tb-s-for-8-0-as-exploration-phase-begins)
- [ServeTheHome: PCIe 8.0 draft 0.5 (May 2026)](https://servethehome.com/pci-sig-pcie-8-0-specification-draft-0-5-released/)
- [The Register: PCIe 8.0 at 256 GT/s](https://www.theregister.com/2025/08/08/pcie_8_spec_speed_announced/)
- [Tom's Hardware: Silicon Motion client PCIe 6.0, 25 GB/s, 2028–2029](https://www.tomshardware.com/tech-industry/silicon-motion-gives-a-glimpse-of-its-pcie-6-0-controller-for-client-ssds-25-gb-s-sequential-reads-3-5-million-random-iops-coming-2028-2029)
- [igor'sLAB: PCIe 6.0 client SSDs late 2027](https://www.igorslab.de/en/silicon-motion-pcie-6-0-client-ssds-late-2027-nvidia/)
- [Tom's Hardware: Realtek $10 10GbE](https://www.tomshardware.com/networking/realteks-usd10-tiny-10gbe-network-adapter-is-coming-to-motherboards-later-this-year)
- [Guru3D: Realtek 10GbE card at 1.95 W](https://www.guru3d.com/story/realtek-10gbe-pcie-network-card-consumes-just-195w-power/)
- [ServeTheHome: 10GbE in 2026 hitting the tipping point](https://www.servethehome.com/10gbe-in-2026-is-finally-hitting-the-tipping-point/)
