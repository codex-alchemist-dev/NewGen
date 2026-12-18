# I/O tile V2: sources read (Dec 18 2026)

Real-world facts used in V2-DESIGN.md. Each was opened in this round unless marked.

- Intel, Thunderbolt 5 announcement, Sep 12 2023: 80 Gbps bi-directional, 120 Gbps Bandwidth Boost, PAM-3, "Double the PCI Express data throughput", built on USB4 V2, DP 2.1, PCIe Gen 4. https://www.intel.com/content/www/us/en/newsroom/news/intel-introduces-thunderbolt-5-standard.html
- Tom's Hardware, "The future of USB connectivity (2026)", Jul 22 2026: USB4 v2 PAM3 40 Gbps per lane, 80 symmetric, 120 asymmetric; copper "approaching practical limits"; optical USB-C cables being commercialised; PD 3.1 240 W. https://tomshardware.com/peripherals/usb/usbs-next-decade
- Cadence, USB4 v2 link configurations: runtime transitions between symmetric and asymmetric (3 TX / 1 RX), Gen 4 only. https://community.cadence.com/cadence_blogs_8/b/fv/posts/usb4-version-2-0-link-configurations
- Cadence, PCIe 6.0 L0p vs L0s vs L1: width scaling with at least one lane active, near-zero exit latency. https://community.cadence.com/cadence_blogs_8/b/fv/posts/understanding-pcie-6-0-power-state-l0p-vs-l0s-vs-l1
- The Register, May 7 2026: PCIe 8.0 draft 0.5, 256 GT/s, PAM4 + flit, release on track for 2028; PCIe 7.0 hardware not before 2027. https://www.theregister.com/a/5234648
- CXL Consortium, CXL 4.0, Nov 18 2025: 128 GT/s, bundled ports, native ×2, 256B flit. https://www.businesswire.com/news/home/20251118275848/en/ (not used in the design: CXL stays a future option for Xeon; not proposed this round)
- Synopsys, TDISP for PCIe and CXL: trusted I/O virtualisation on top of IDE (AES-GCM). https://www.synopsys.com/designware-ip/technical-bulletin/tee-device-interface-secure-protocol.html
- NVM Express, NVMe 2.3, Aug 5 2025: Power Limit Config, Self-reported Drive Power, Rapid Path Failure Recovery. https://www.businesswire.com/news/home/20250805262591/en/
- JEDEC UFS 5.0: 10.8 GB/s sequential (announced Oct 2025; JEDEC update Feb 26 2026). https://www.businesswire.com/news/home/20260226710161/en/ (headline read from search results only)
- Electronic Design, PCIe PTM: hardware-timestamped time distribution from root to endpoints. https://www.electronicdesign.com/technologies/embedded/article/21276422/boost-time-synchronization-accuracy-with-the-pcie-ptm-protocol
- SemiAnalysis, CPO book: 800G DSP pluggable ~15–17 W vs CPO 4–5.4 W per 800G; CPO cuts energy per bit by more than 50%. https://newsletter.semianalysis.com/p/co-packaged-optics-cpo-book-scaling
- Carried from earlier rounds (opened then): Synopsys 112G PHY 2.5–3 pJ/b; CAST AES-GCM ASIC brief (217.6 Gbps, 257,711 gates, 7 nm); Synopsys PCIe 6.0 IDE module; NSA CNSA 2.0 FAQ; Guru3D RTL8127 1.95 W.
- Decided NewGen inputs: `nodes/14A-E/tech-roster.md` (PHY lineage, S4 10GbE), `foveros-2/DECISIONS.md` (N5 lanes, N7 spare fibre), `FRANCIS-DECISIONS.md` (idle <1 W, node lock), floorplan round 14 (I/O tile 56.3 mm²).
