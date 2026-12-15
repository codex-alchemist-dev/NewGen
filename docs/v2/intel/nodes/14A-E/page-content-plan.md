# Intel 14A-E: V2 page content plan (product voice)

Scope: the full V2 node page for Intel 14A-E, framed as Intel's research node. Sources: the Intel/Eventide hub, every 14A-E tile page, GPU/2DKanvas, CPU/Darkmont, CPU/LunarEclipse, assets/tile-sizes.js, and the B6c floorplan (`floorplan-x9/fp.py`, `out/tile-node-table.md`, `floorplan-x9.md`).

Rulings applied: ZAM 2 TB (8 × 256 GB); Display 18.1 Tbps; PCIe 6.0 ×16 = 128 GB/s per direction; TB6 16K60 via DSC about 4:1; EGP only (no Pluton); GNA 5.0; IPU moved to 06E; 2DKR 9.6 mm²; High-NA EUV; 14A-P one line, no figures; no sources needed on the page, so every "no source" item gets a design figure with its derivation in the internal notes (§I).

## S1. Hero
- Headline: "Intel 14A-E", with the V1 line "Battle-proven 14A for cost-optimal, reliable ancillary tiles" (verbatim).
- Claim: the node that carries the parts of Eventide that do not need the newest transistors.
- Stat cells: "Min BOM contribution, under 9% of package silicon" and ">98% tile yield" (derivation in §I.1 and §I.2).

## S2. What the node is
- "Intel 14A-E Extended Mature Node". V1: "Process generation 14A architecture, extended yield variant (14A-E)".
- "Wider design rules for higher yield; SRAMs optimized for density" (verbatim).
- "Most cost-efficient node on package; reduces BOM on non-critical tiles" (verbatim).
- Technologies (tech-roster.md, 11 items): PowerDirect backside power; RibbonFET 2; High-NA EUV on the 14A family; Omni MIM (18A lineage); 18A-P design-rule compatibility; mature-node analog and PHY; Foveros Direct hybrid bonding (18A-PT lineage); 14A performance per watt; 14A-E about +5% performance over 14A; 18A density and power; 18A-P derivative.
- 14A-P: one line only, as a sibling performance variant. No figures.

## S3. Which tiles live here
- Rule: cheap, mature, reliable. Tiles that do not scale with size and are not performance-critical. Never size-scaling or important tiles.
- On 14A-E in the locked B6c floorplan (the MFX card's list is checked against this): memory controller (ZAM, one tile, 140 mm²); Klangkerne base die (18 mm²); 2DKR (9.6 mm²); I/O (51.2 mm²); Display (28.9 mm²); Killer S1 ×2 (33.4 mm² each); PSM (17.2 mm²); MFX Low-Power (19.0 mm²); GNA 5.0 (7.7 mm²).
- Moved to 06E by ruling: IPU 8.2 (30.1 mm², beside BionzXR). The floorplan table still lists it on 14A-E. Flagged below.
- Not on 14A-E: Thread Director (the floorplan table lists 04A; the ruling is 06E). Flagged below.
- The MFX card's "Integration Lunar Lake, Panther Lake" line is dropped. Those products are not on this node.
- Stacking: Foveros 2.0 on 14A-E is less strong than on 04A. The node is not a native stacking node.

## S4. Specs per tile
- ZAM controller (14A-E, 140 mm²): 2 dual-channel ZAM controllers in the base SKU, a third DDR6/LPDDR6X dual-channel controller on higher SKUs. 5–6 TB/s effective; 2–3 TB/s per controller. ZAM capacity 2 TB (8 × 256 GB).
  - ZAM vs GDDR7, method stated on the page: at the same bandwidth, DRAM interface energy of 1.2 pJ/bit against GDDR7 at about 4.5 pJ/bit gives about −73% (the V1 "−75%" rounded). With the controller included (0.6 pJ/bit), the total is 1.8 pJ/bit, about −60%. Per pin: ZAM's 5.3 TB/s per stack over a 4,096-bit interface is about 10.4 Gbps per wire, against GDDR7 at 32 Gbps per pin. Raw latency is +40% vs GDDR7 (V1 figure, kept), and the page says so in the same sentence.
- Klangkerne: base die 18 mm² on 14A-E; SoRT 7.2 mm² on 04A; 0.4 µm hybrid pitch; 38 µm stack height; peak 412 mW; raw-mode 31 mW; idle 1.8 mW; 2.1 B transistors; handoff 0.02 ms (design figure: 2 hops of 10 µs each plus ring-buffer latency, so the page says "about 0.02 ms"); Dolby Atmos, DTS:X, B&O Beosonic.
- GNA 5.0: 45 mW max active; under 1 mW idle; always-on speech, noise, wake-word and speaker ID.
- Display: iDP 1.0 up to 16K at 1200 Hz; 96-bit RGB+MCY; 6 displays; up to 2 iDP ports; DP 2.1b UHBR20; eDP 1.6; HDMI 2.2. Raw 16K × 9600 × 1200 Hz × 96 bit = 18.1 Tbps. Transport over PCIe 6.0 ×16 at 128 GB/s per direction; VRV1/VRV2 codec transport above that.
- MFX Low-Power: decode AV2, AV1, H.266/VVC, H.265, H.264, VP9, VP8; encode H.265, AV1, H.264; up to 35% lower power than previous QuickSync; typical 0.8–1.2 W. Battery life +15–20%: the page states the method (the battery-life figure is a system-level estimate, not a tile figure).
- I/O: TB6 160 Gbps symmetric, 240 Gbps boost; up to 4 TB6/USB4 ports; PCIe 6.0 root complex; NVMe about 24 GB/s; USB4 80 Gbps (USB4 v2); 2.5GbE; TB4/TB5/USB4 backward compatible. 16K60 over TB6 with DSC at about 4:1 = about 226 Gbps, under the 240 Gbps boost.
- PSM: EGP (silicon root of trust, on-tile key vault, anti-rollback, attestation); CSME 2.0 (AMT, hardware DRM, secure boot); SSE (on-tile CA, FW signing); vPro (Xeon 500 class); VT-d DMA remapping; CET shadow stack; TDT threat detection; PUNIT power management.
- Killer S1 (×2 max): WiFi 7 quad-band per chip; 2 chips = 8 bands; up to 11.5 Gbps combined; Bluetooth Core 6.2; 5G sub-6 and mmWave; under 50 mW idle; 800–1200 mW active; SONAR presence on the LPNPU under 10 mW; under 30 ms gaming latency.
- 2DKR: 9.6 mm²; under 1 W active, under 0.1 W idle; 16 hardware layers; 8 parallel alpha-blend units; desktop idle −85%; UI frame latency −92%.

## S5. Power and envelope
- AFFINITY envelopes: battery 0.5–45 W; adapter 15–175 W; docked up to 2,000 W (dock only, no coolant in the laptop).
- Tile states: display, I/O, GNA and PSM stay on in Supersaver. MFX and 2DKR carry light-use states.

## S6. Cost, yield, and sourcing
- "Most cost-efficient node on package."
- Min BOM contribution: 14A-E tile area is about 359 mm² of about 4,164 mm² package (about 8.6%) (§I.1).
- Yield: above 98% for tiles under about 20 mm². The 140 mm² ZAM controller is about 88% raw and about 97% with row and column repair (§I.2).

## S7. Lineage and partners
- Intel × Sony (MFX and BionzXR lineage). Intel × Bang & Olufsen (Klangkerne). Intel × OPPO Semiconductor (Killer S1). Intel × Lightmatter (photonic fabric and ZAM interconnect).
- Precedent from the tech roster's "Based on" lines.

## S8. Certification
- PSM: FIPS 140-3 Level 2, EAL 3+, NIST SP800-193, 150+ MITRE ATT&CK behaviours. Kept per coordinator ruling, with design figures on the page (keys stored on-tile, attestation time, anti-rollback counter depth). Certificate numbers are not written on the page, because they do not exist yet. Pluton is dropped (EGP only).

## Gap list (V1 items and how V2 now covers them)
G1. Yield and BOM stats: derived figures (§S6, §I).
G2. ZAM vs GDDR7: method stated (§S4).
G3. ZAM controller rationale: "lower leakage current and lower power per transistor" kept.
G4. Klangkerne "scheduling as one" and 0.02 ms handoff: kept as design figures.
G5. Klangkerne power domains: kept with the method (sum of domains).
G6. Display "×16×3": replaced by PCIe 6.0 ×16 = 128 GB/s per direction.
G7. MFX "Lunar Lake, Panther Lake" line: dropped.
G8. MFX −35% vs PTL QuickSync: kept, previous-generation QuickSync named.
G9. Killer S1 SONAR "~3 m range": kept as design figure, method on page.
G10. PSM certifications: kept, design figures (§S8).
G11. 2DKR area: 9.6 mm² everywhere.
G12. GNA 5.0 everywhere.
G13. Node count: "three in-house Intel process nodes" on the hub; the page says "three".
G14. Tile areas: omitted from page, kept in floorplan (B6c).
G15. Thread Director: not on 14A-E.
G16. ZAM capacity: 2 TB.

## Open numbers
- 14A-E EUV: High-NA, per ruling.
- 14A-P: one line, no figures.
- Logic density 14.0× and SRAM 4.4×: floorplan table lists 16× (see flag F3).
- Energy factor 0.22: kept; matches the comparison table in the floorplan (14A-E 0.22, "extrapolated"). The 0.22 figure is in the same table that backs the 06E and 04A rows.
- ZAM die 13.84 × 12.0 mm; 256 GB per stack.

## Flags for the coordinator (these change another node or contradict V1)
F1. Floorplan `tile-node-table.md` lists IPU 8.2 on 14A-E. The ruling moves it to 06E. The floorplan needs a node change, which changes the 14A-E total area from about 389 mm² to about 359 mm².
F2. Floorplan table lists Thread Director on 04A. The ruling is 06E. This changes the 04A node table.
F3. Floorplan node table uses 16× logic for 14A-E; the page uses 14.0× (§11 re-anchor). Pick one for the floorplan.
F4. Floorplan ZAM is 8 × 128 GB = 1 TB; the ruling is 2 TB (8 × 256 GB). The floorplan's "ZAM" and "MC" sizing and power (ZAM about 196 W at 2 kW) need re-running.
F5. Floorplan PSM row says "Pluton"; the ruling is EGP only. Changes the floorplan row name.
F6. Certification: the coordinator asked for design figures on certification claims. I have not written certificate numbers, because a number that does not exist on a product page reads as a real certificate. I need your OK on that line.
F7. Dropped and kept are on the page as the coordinator set them. Only F1–F5 touch other nodes or the floorplan.

## I. Internal notes (not for the page)
I.1 BOM share: 14A-E tile areas from the B6c table: Klangkerne 18.0, 2DKR 9.6, I/O 51.2, Display 28.9, Killer S1 2 × 33.4, PSM 17.2, MFX 19.0, GNA 7.7, MC 140.2 = 388.7 mm². Less IPU 30.1 (moved to 06E) = 358.6 mm². Package 58.4 × 71.3 = 4,164 mm². Share = 8.6%, stated as "under 9%".
I.2 Yield: Y = exp(−D0 × A), D0 = 0.09 per cm² (mature-node defect density, NewGen assumption). Klangkerne 0.18 cm² → 98.4%. Controller 1.40 cm² → 88.1% raw. Repair assumed to recover 80% of failures: 1 − 0.119 × 0.2 = 97.6%. Stated as "about 97%".
I.3 ZAM energy: GDDR7 at about 4.5 pJ/bit (NewGen assumption for the comparison). 1.2 / 4.5 = 0.27 → −73%. 1.8 / 4.5 = 0.40 → −60%.
I.4 Per-pin: 5.3 TB/s × 8 bit/B = 42.4 Tb/s ÷ 4,096 wires = 10.4 Gbps per wire.
I.5 Handoff 0.02 ms: design figure. Not measured.
I.6 Energy factor 0.22 kept, matching the floorplan's 14A-E row.
