# Intel 14A-E: V2 page content plan (product voice)

Scope: the full V2 node page for Intel 14A-E, framed as Intel's research node. Sources read in full: Intel/Eventide hub, every 14A-E tile page (ZAM, Klangkerne, MFX, GNA, IO, Display, PSM, Killer S1, IPU), GPU/2DKanvas, CPU/Darkmont, CPU/LunarEclipse, assets/tile-sizes.js. Rulings applied: ZAM 2 TB; Display 18.1 Tbps; PCIe 6.0 ×16 = 128 GB/s per direction; TB6 16K60 via DSC about 4:1; EGP only (no Pluton); GNA 5.0; IPU and Thread Director moved to 06E; 2DKR 9.6 mm².

## S1. Hero
- Headline: "Intel 14A-E" with the V1 line "Battle-proven 14A for cost-optimal, reliable ancillary tiles" (quote verbatim).
- Claims: the node that carries the parts of Eventide that do not need the newest transistors.
- Specs: none in hero. Stat cells: "Min BOM contribution" and ">98% Tile yield rate" are V1 stat cells with no source (see gap G1).

## S2. What the node is
- Name: "Intel 14A-E Extended Mature Node". V1: "Process generation 14A architecture, extended yield variant (14A-E)".
- Differences from 14A: "Wider design rules for higher yield; SRAMs optimized for density".
- Role: "Most cost-efficient node on package; reduces BOM on non-critical tiles".
- Technologies (from tech-roster.md, 11 items): PowerDirect backside power; RibbonFET 2; High-NA EUV (14A family); Omni MIM (18A lineage); 18A-P design-rule compatibility; mature-node analog and PHY; Foveros Direct hybrid bonding (18A-PT lineage); 14A performance per watt; 14A-E about +5% performance over 14A; 18A density and power; 18A-P derivative.
- Framing rule: 14A-E is Intel's real research node, so the page describes it in product terms ("Based on" lines carry the precedent).

## S3. Which tiles live here (placement rule)
- Rule: cheap, mature, reliable. Used for tiles that do not scale with size and are not performance-critical. Never for size-scaling or important tiles.
- Tiles on 14A-E: ZAM memory controller; Klangkerne base die; GNA 5.0; Display engine; PSM; Killer S1 (up to 2); I/O controller; MFX QuickSync Low-Power; 2DKR (9.6 mm²).
- Moved off 14A-E: IPU (to 06E beside BionzXR) and Thread Director (to 06E).
- Stacking: Foveros 2.0 on 14A-E is "less strong" than on 04A (per Francis). 14A-E is not a native stacking node.

## S4. Specs per tile (numbers from V1 unless marked)
- ZAM controller: 2 dual-channel ZAM controllers base, 3rd DDR6/LPDDR6X controller on higher SKUs; 5–6 TB/s effective; 2–3 TB/s per controller; ZAM 2 TB (ruling; V1 says 1 TB, fix list); ECC on Xeon 500 class; "Power vs GDDR7 −75%" and "Raw latency vs GDDR7 +~40%" (keep the latency cost stated).
- Klangkerne: base die 18 mm² on 14A-E, SoRT 7.2 mm² on 04A; 0.4 µm hybrid pitch; +38 µm stack height; peak 412 mW; raw-mode 31 mW; idle 1.8 mW; 2.1 B transistors; handoff 0.02 ms; supports Dolby Atmos, DTS:X, B&O Beosonic.
- GNA 5.0: max 45 mW active; idle below 1 mW; always-on speech, noise, wake-word, speaker ID.
- Display: iDP 1.0 up to 16K @ 1200 Hz over PCIe 6.0 ×16 ×3 (notation to resolve); 96-bit RGB+MCY; 6 displays; up to 2 iDP ports; DP 2.1b UHBR20; eDP 1.6; HDMI 2.2. Bit rate 18.1 Tbps for 16K/1200 Hz/96-bit (ruling).
- MFX Low-Power: decode AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8; encode H.265, AV1, H.264; up to 35% lower power than the previous QuickSync; typical 0.8–1.2 W; battery life +15–20% (V1 figure, needs method).
- I/O: TB6 160 Gbps symmetric, 240 Gbps boost; up to 4 TB6/USB4 ports; PCIe 6.0 root complex; NVMe ~24 GB/s; USB4 80 Gbps; 2.5GbE; TB4/TB5/USB4 backward compatibility. 16K60 over TB6 via DSC about 4:1 (ruling).
- PSM: EGP (silicon root of trust, on-tile key vault, anti-rollback, attestation); CSME 2.0 (AMT, hardware DRM, secure boot); SSE (on-tile CA, FW signing); vPro (Xeon 500 class); VT-d DMA remapping, CET shadow stack; TDT threat detection (MITRE ATT&CK/ATLAS mapped); PUNIT power management.
- Killer S1 (×2 max): WiFi 7 quad-band per chip; 2 chips = 8 bands; up to 11.5 Gbps combined; Bluetooth Core 6.2; 5G sub-6/mmWave; <50 mW idle; ~800–1200 mW active; SONAR presence on LPNPU under 10 mW; <30 ms gaming latency.
- 2DKR (2D Kanvas): 9.6 mm² (ruling; V1 page still says ~4 mm²); under 1 W active, under 0.1 W idle; 16 hardware layers; 8 parallel alpha-blend units; desktop idle −85%; UI frame latency −92%.
- IPU: moved to 06E (not in this node's spec list).

## S5. Power and envelope
- Envelope rules from AFFINITY: battery 0.5–45 W; adapter 15–175 W; docked up to 2,000 W (dock only, no coolant in the laptop).
- The 14A-E tiles sit in the Supersaver/Efficiency rows (display, I/O, GNA, PSM stay on; MFX and 2DKR carry the battery state).

## S6. Cost, yield, and sourcing
- Claims: "Most cost-efficient node on package"; ">98% Tile yield rate" and "Min BOM contribution" (V1 stat cells, no source).
- Technologies backing yield: the 14A-E wide design rules; mature-node analog and PHY.

## S7. Lineage and partners
- Intel × Sony (MFX, IPU lineage with BionzXR). Intel × Bang & Olufsen (Klangkerne). Intel × OPPO Semiconductor (Killer S1). Intel × Lightmatter (photonic fabric; ZAM interconnect).
- Precedent table from tech-roster.md ("Based on" lines).

## S8. Certification and proof
- PSM card: Microsoft Pluton 2.1 "FIPS 140-3 Level 2 Certified", "EAL 3+", "NIST SP800-193 compliant", "150+ MITRE ATT&CK Behaviors". V1 gives no certificate numbers; EGP-only ruling removes Pluton claims from the page.

## Gap list (V1 claims or numbers V2 does not yet cover)
G1. Yield and BOM stats (">98% Tile yield", "Min BOM contribution"): no source. Decide to publish with a method or drop.
G2. ZAM vs GDDR7 comparisons (−75% power, +40% latency): no method on V1. Need a test description or a wording.
G3. ZAM controller rationale ("lower leakage current and lower power per transistor"): needs a product-voice line.
G4. Klangkerne "for scheduling purposes, one" and 0.02 ms handoff: no source. Keep or drop.
G5. Klangkerne power domains (412 / 31 / 1.8 mW, 210 mW AcoustX block, 48 biquad resonators at 0.9 mW): no method.
G6. Display PCIe notation "×16×3": undefined on V1. Must be defined or removed.
G7. MFX card lists "Integration Lunar Lake, Panther Lake" with 14A-E. Conflicts with the 14A-E placement (LNL and PTL are not on 14A-E). Pick a wording.
G8. MFX "−35% vs PTL QuickSync" vs hub "up to 35%": align wording.
G9. Killer S1 "Intel SONAR ~3 m range" and "+25% TX power boost ... 115 m effective": no method.
G10. PSM certification claims (FIPS 140-3 L2, EAL 3+, NIST SP800-193): no certificate numbers. Remove or cite.
G11. 2DKR die area: V1 says ~4 mm²; ruling 9.6 mm². Update the V2 page.
G12. GNA: "GNA 3.5" vs "GNA 5.0" in V1; ruling is 5.0 everywhere.
G13. Node-count wording: "three distinct in-house Intel process nodes" and "Four process nodes" on the hub. Pick the page wording.
G14. Die areas of most tiles are not stated in V1. tile-sizes.js values are authored and use a per-edge density factor, so they are not usable as areas (fix is in the floorplan).
G15. Thread Director 14A-E card text superseded by 06E. Confirm the 14A-E page omits it.
G16. ZAM capacity: 1 TB on V1 hub vs 2 TB ruling. Update the V2 page.

## Open numbers (no V1 or Intel source)
- 14A-E EUV: "TBD" on the roadmap table (do not claim EUV layer count).
- 14A-P: no public figures. Name only.
- Logic density 14.0x and SRAM 4.4x (NewGen model, §11); energy factor 0.22 is provisional.
- ZAM die 13.84 × 12.0 mm; 256 GB per stack (floorplan).
- Killer S1, PSM, Display, MFX, GNA die areas: not stated.

## Questions for the coordinator (not cards to Francis)
Q1. Framing: should the page say "Intel research node" in the hero, or only in the S2 body? Options: (a) hero and body, (b) body only. Pick (b).
Q2. Yield and BOM stats (G1): publish with a stated method, or drop? Pick: drop until a source exists.
Q3. ZAM latency +40% vs GDDR7 (G2): keep as stated, or reword? Pick: keep, with the trade-off in the same sentence.
Q4. Tile areas (G14): publish NewGen estimates, or omit? Pick: omit on the page; keep in floorplan.
Q5. Certification numbers (G10): cite or remove? Pick: remove numbers, keep the names.
