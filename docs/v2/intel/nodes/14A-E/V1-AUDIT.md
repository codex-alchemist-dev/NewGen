# Intel 14A-E: verbatim V1 audit

**Status:** audit for the coordinator (Dec 18 2026). Not merged. Francis rejected all V2 proposals for now (Dec 18); his own decisions stand.

**Source:** V1 site on `main` at commit `e240fba` (Dec 1 2026). Every quote below is copied from the page text as rendered (HTML tags removed). Where V1 shows a label and a value in separate cells, both are given in a table, with no punctuation added between them.

## 0. Pages read

Every V1 file that contains "14A" was read, found with a full-repo search:

- Hub: `Intel/Eventide/index.html`
- Tile pages: `Tile/Display`, `Tile/GNA`, `Tile/IO`, `Tile/IPU`, `Tile/KillerS1`, `Tile/Klangkerne`, `Tile/MFX`, `Tile/PSM`, `Tile/ZAM`
- Deep dives: `GPU/2DKanvas`, `CPU/LunarEclipse`, `CPU/Darkmont`
- Data and scripts: `assets/tile-catalog.js`, `assets/tile-sizes.js`, `scripts/generate-eventide-skus.js`
- SKU pages: all 107 under `Intel/Eventide/SKU/` (generated from the script above)

These pages do **not** mention 14A or 14A-E: all six family pages (`Family/Atom500`, `AtomUltra500`, `Core500`, `CoreI500`, `CoreUltra500`, `CoreXeon500`), `Technology/ThreadDirector`, `Technology/AcoustX`, `Technology/Sonoral`, `CPU/SolarEclipse`, `CPU/SunsetCove`, `CPU/Venusmont`, `GPU/Druid`, `GPU/Elementalist`, `Tile/BionzXR`, `Tile/HNPU`, `Tile/LPNPU`. (`Sony/XCD-LED` matched "14A" but is unrelated.)

## 1. Hub: the 14A-E node card (`Intel/Eventide/index.html`)

Title and tagline:
- "Intel 14A-E"
- "Extended Mature Node"
- "Battle-proven 14A for cost-optimal, reliable ancillary tiles"

| Label (V1) | Value (V1) |
|---|---|
| Process generation | 14A architecture, extended yield variant (14A-E) |
| RibbonFET generation | 3rd-gen RibbonFET with Backside Power Delivery |
| Extension differences | Wider design rules for higher yield; SRAMs optimized for density |
| Cost role | Most cost-efficient node on package; reduces BOM on non-critical tiles |
| Tiles built on 14A-E | MFX QuickSync, IPU 8.2, 2DKR, vPro/Pluton, Network I/O, SmartSound, Wake-on-Voice, Display partial logic |

Stat cells: "Mature" / "High-yield baseline" · "Min" / "BOM contribution" · ">98%" / "Tile yield rate"

## 2. Hub: other 14A and 14A-E mentions (`Intel/Eventide/index.html`)

Hero node strip: "Intel 04A · 0.4nm" · "Intel 06E · 0.6nm" · "Intel 14A-E" (14A-E carries no nm figure).

Platform line: "Intel 04A · 06E · 14A-E"

04A card, stat cells: "+62%" / "Perf/mm² vs 14A" · "−48%" / "Active power vs 14A"

06E card:
- "IPC advantage" / "+22% IPC uplift vs 14A at same frequency"
- Stat cells: "+54%" / "PPW vs Intel 14A" · "−61%" / "Idle leakage vs 14A" · "+22%" / "IPC vs 14A node"

Thread Director card:

| Label (V1) | Value (V1) |
|---|---|
| Process node | Intel 14A-E (scheduler logic) |

2DKR card:
- "2DKR · Intel 14A-E · Dedicated 2D Silicon"
- "Process" / "Intel 14A-E · ~4 mm²"

MFX card:
- "LP Media Engine · Intel 14A-E"
- "Low-Power Decode Engine · Intel 14A-E · LP Island"
- "Process" / "Intel 14A-E"
- "Power Uplift" / "−35% vs PTL QuickSync"

IPU card:
- "Image Processing Unit · Intel × Sony · 14A-E"
- "201MP Camera Pipeline · Intel 14A-E · Sony Native Integration"
- "Process" / "Intel 14A-E"

Klangkerne card:
- "Audio Engine · Intel × Bang & Olufsen · 14A-E"
- "Intel® Klangkerne™ Audio Engine · Intel 14A-E · Co-developed with Bang & Olufsen"
- "Built on Intel 14A-E, the Klangkerne implements the Intel × B&O Sound API —"
- "Process" / "Intel 14A-E"

GNA card:
- "Gaussian & Neural Accelerator · Intel 14A-E"
- "Process" / "Intel 14A-E"

Display card:
- "Unified Display Controller · 14A-E"
- "Unified Multi-GPU Display Controller · Intel 14A-E · No MUX Required"
- "Process" / "Intel 14A-E"

Killer S1 card:
- "Wireless · Intel × OPPO/BBK · 14A-E"
- "Intel® Killer™ × OPPO SignalBoost S1 · Intel 14A-E · Up to 2× chips"
- "Process" / "Intel 14A-E"

I/O card:
- "Platform I/O Controller · Intel 14A-E"
- "Thunderbolt 6 · PCIe 6.0 · USB4 Gen 5 · NVMe 3.0 · 2.5GbE · Intel 14A-E"
- "all coordinated from a single tile on Intel 14A-E. Thunderbolt 6's"
- "Process" / "Intel 14A-E"

PSM card:
- "Platform Security & Management · Intel 14A-E"
- "Intel® CSME 2.0 · Silicon Security Engine · Intel® EGP · Microsoft Pluton · vPro® · Intel 14A-E"
- "security, management, and power control functions onto a dedicated 14A-E tile —"
- "Process" / "Intel 14A-E"

## 3. Tile and deep-dive pages

**`GPU/2DKanvas`**
- "Ancillary Tile · Intel 14A-E · 2DKR · Architecture Deep Dive"
- "By moving all 2D composition to a dedicated tile built on Intel 14A-E, the Eventide APU achieves something no competitor can: the desktop is completely invisible to the 3D GPU."
- "Process" / "Intel 14A-E"
- "Die area" / "~4 mm² (Intel 14A-E)"

**`Tile/Display`**: "Unified Display Engine · Intel 14A-E"

**`Tile/IO`**: "I/O Controller · Intel 14A-E"

**`Tile/PSM`**: "Platform Security & Management · PSM Tile · Intel 14A-E"

**`Tile/GNA`**
- "Audio Intelligence · GNA 5.0 · Intel 14A-E"
- "14A-E process node for minimum leakage power and always-on viability"
- "Process Node" / "Intel 14A-E (enhanced for minimum leakage)"

**`Tile/IPU`**
- "Image Processing Unit · IPU 8.2 · Intel × Sony · Intel 14A-E"
- "Manufacturing Node" / "Intel 14A-E (Lunar Lake / Meteor Lake era)"

**`Tile/MFX`**
- "LP Media Engine · MFX QuickSync · Intel 14A-E"
- "MFX QuickSync Low-Power on Intel 14A-E is the architectural heart of efficient media consumption, routing Netflix decode, video calls, and background capture review through purpose-built silicon while BionzXR focuses on what it does best: encode intensity and computational complexity."
- "That's where MFX QuickSync on 14A-E enters the picture. It handles all routine decode (streaming, video calls, background capture review) with the most power-efficient silicon in the package."
- "MFX QuickSync Low-Power on 14A-E delivers up to 35% lower power consumption than Panther Lake's previous-gen QuickSync, and maintains efficiency parity with BionzXR decode—without consuming a high-performance encode tile for routine video consumption."
- Chart: "1.2W" / "MFX QuickSync LP" / "(Intel 14A-E)"

**`Tile/Klangkerne`**
- "Audio Engine · Intel × Bang & Olufsen · Intel 14A-E + 04A"
- "18 mm²" / "Base die · Intel 14A-E"
- "An 18 mm² Klangkerne base die on Intel 14A-E, and a 7.2 mm² SoRT ray-tracing die on Intel 04A, joined by a Foveros 2.0 hybrid bond at 0.4 µm pitch. Total height added to the package: thirty-eight microns."
- "Base die" / "18 mm² · Intel 14A-E 2.1B transistors"
- Diagram label: "KLANGKERNE BASE · 18 mm² · INTEL 14A-E"
- Stack caption: "Foveros 2.0 hybrid bond, ASSI 2.0 signalling, 0.4 µm pitch."
- Spelling note: this page writes "Foveros" (lowercase o) all 6 times, each time for the base-die-to-SoRT hybrid bond. The hub and Killer S1 page write "FOveros 2.0" for the photonic interconnect. Both are quoted as written. The hub and Killer S1 page write "FOveros 2.0".

**`Tile/KillerS1`**
- "Wireless · Killer SignalBoost S1 · Intel × OPPO · Intel 14A-E"
- "The S1 re-engineers these OPPO innovations for Intel's 14A-E Eventide APU package,"
- "all converge in a single FOveros 2.0-integrated tile on Intel 14A-E."
- "Process Node" / "Intel 14A-E"
- Badge: "INTEL 14A-E"

**`Tile/ZAM`** (memory controller tile)
- "Intel 14A-E Controller"
- "CONTROLLER SILICON · INTEL 14A-E PROCESS"
- "The memory controller tile is the silicon brain of the Eventide memory subsystem, fabricated on Intel’s 14A-E efficiency process node."
- "The 14A-E process choice — rather than the 04A used for compute tiles — is deliberate: memory controllers are not frequency-bound workloads. 14A-E offers substantially lower leakage current and lower power per transistor, the right optimisation for silicon that runs continuously managing memory traffic."
- "14A-E" / "efficiency process node"
- "Process" / "Intel 14A-E"

**`CPU/LunarEclipse`** (14A as the comparison baseline)
- "The Intel 06E process node is the foundation for this. Purpose-designed for efficiency-first operation — FinFlex GAA architecture, efficiency-biased Vt (threshold voltage), ultra-low standby leakage under 0.3 nA/µm — it provides +54% performance per watt over Intel 14A at node level alone."
- "the Panther Lake LP-E core (Darkmont on Intel 14A) and the UHE Lunar Eclipse on Intel 06E"
- "The 06E node's process-level efficiency (+54% PPW over 14A) accounts for the majority of this gap"
- "Gen-on-Gen Performance · vs Panther Lake LP-E Core (Darkmont on 14A)"
- "Process node PPW (06E vs 14A)"

**`CPU/Darkmont`** (14A as the comparison baseline)
- "At the same voltage and frequency, Darkmont on 06E delivers +22% IPC over the identical architecture on Panther Lake’s 14A node. This improvement comes entirely from 06E’s superior transistor characteristics: lower interconnect resistance, tighter gate control, and reduced parasitic capacitance."
- "Darkmont on 06E against its direct predecessor (Darkmont on 14A in Panther Lake)"
- "LPE Darkmont (PTL 14A)"; "Gen-on-Gen · vs Panther Lake E-Core (Darkmont on 14A)"; "Node efficiency (06E vs 14A)"

## 4. Data files and scripts

**`assets/tile-catalog.js`**
- `node: "Intel 14A-E"` on: 2DKanvas, Klangkerne, I/O Tile, PSM Tile, Killer SignalBoost S1, IPU Tile, MFX Tile, GNA Tile, Display Tile. (SoRT is `"Intel 04A"`; ZAM is `"Foveros-mounted"`.)
- LP Island entry: "Sits in a cluster of independent 06E/14A-E tiles (Arc Druid, BionzXR, LPNPU) that power up and down together but are physically separate dies."

**`assets/tile-sizes.js`** (comment and code)
- "real 14A's headline advantage over 18A is power delivery (2nd-gen "PowerDirect" backside power), not raw density, which is why fabs keep I/O-class logic on cheaper/older nodes even when a denser one exists"
- "14A-E (every ancillary tile — I/O, PSM, Display, GNA, Killer S1, Klangkerne, IPU, MFX, 2DKanvas, Thread Director) is the least dense and sized up accordingly."
- `"14A-E": 1.4  // least dense — every ancillary/fixed-function tile`
- "Klangkerne base die: 18 mm^2 (Tile/Klangkerne)"

**`scripts/generate-eventide-skus.js`**: source of the SKU lines in §5.

## 5. SKU pages (all 107)

On all 107 SKU pages:
- "Lithography (Ancillary)" / "Intel 14A-E · MFX, IPU, 2DKR, I/O, Klangkerne, PSM, Killer S1, Display, GNA"
- 2DKanvas section: "Process Node" / "Intel 14A-E"
- GNA section: "Process Node" / "Intel 14A-E"
- Klangkerne section: "Die Size" / "18 mm²" · "Process Node" / "Intel 14A-E"
- Tile spec data: 2DKanvas "Node" / "Intel 14A-E"; Klangkerne "Base Die" / "18 mm² · Intel 14A-E"

On 95 SKU pages: "IPU Version" / "Intel IPU 8.2 (Intel 14A-E)". On the 12 Core 500 pages (C3, C5, C7, C9): "Not present · no camera pipeline on Core 500".

For comparison, the same SKU tables give 04A as "Intel 04A (0.4nm-class GaNSi GAA)" and 06E as "Intel 06E (0.6nm-class FinFlex GAA)". 14A-E has no class descriptor.

## 6. Coverage check: V1 item against the V2 docs

V2 docs checked: `README.md`, `tech-roster.md`, `ELECTRICAL.md`, `REPLACEABLE-EDGE-TILES.md`, `SECURITY.md`, `DECISIONS.md`.

| # | V1 item (page) | V2 status |
|---|---|---|
| 1 | "Extended Mature Node" (hub) | Covered: tech-roster, V1 section |
| 2 | "Battle-proven 14A for cost-optimal, reliable ancillary tiles" (hub) | Covered: tech-roster, V1 section |
| 3 | "14A architecture, extended yield variant (14A-E)" (hub) | Covered: tech-roster, V1 section |
| 4 | "3rd-gen RibbonFET with Backside Power Delivery" (hub) | **Superseded by Francis:** README §17 records "\"3rd-gen RibbonFET\" replaced by \"RibbonFET 2\"" (Dec 16 02:31 PH). 04A carries "RibbonFET 3". The V1 line was missing from the roster V1 section; added with the replacement named. (Corrected Dec 18: the first version of this audit missed the §17 row.) |
| 5 | "Wider design rules for higher yield; SRAMs optimized for density" (hub) | Covered: tech-roster, V1 section |
| 6 | "Most cost-efficient node on package; reduces BOM on non-critical tiles" (hub) | Covered: tech-roster, V1 section |
| 7 | Stat cells "Mature", "High-yield baseline", "Min BOM contribution", ">98% Tile yield rate" (hub) | Covered: tech-roster, V1 section. Yields revert to V1's ">98%" (coordinator, Dec 18); README derived yield figures no longer apply where they differ |
| 8 | "Tiles built on 14A-E" list (hub) | Covered. **Superseded in part by Francis (card, Dec 15):** IPU 8.2 moves to 06E beside BionzXR |
| 9 | Thread Director "Intel 14A-E (scheduler logic)" (hub; tile-sizes.js) | **Superseded by Francis (card, Dec 15):** Thread Director moves to 06E. Named in tech-roster V1 section |
| 10 | GNA "enhanced for minimum leakage"; "minimum leakage power and always-on viability" (Tile/GNA) | **Gap.** In README §12.1, missing from tech-roster. Added to the roster V1 section |
| 11 | "Intel’s 14A-E efficiency process node"; "substantially lower leakage current and lower power per transistor" (Tile/ZAM) | **Gap.** README §12.1 has "efficiency process node" and "not frequency-bound" but not the leakage sentence. Missing from tech-roster. Added to the roster V1 section |
| 12 | MFX "the most power-efficient silicon in the package"; "up to 35% lower power" vs PTL QuickSync; 1.2 W (Tile/MFX, hub) | **Gap.** README has the 35% and 1.2 W lines; the "most power-efficient silicon" line is missing. Added to the roster V1 section |
| 13 | 2DKR "~4 mm²" (hub, 2DKanvas) | **Open, V1 stands.** README §12.3 and the floorplan use 9.6 mm² (coordinator figure) and 10.8 mm² (proposed). Neither is a Francis decision. Added to the roster V1 section |
| 14 | Klangkerne base die "18 mm²", "2.1B transistors"; hybrid bond "0.4 µm pitch", "ASSI 2.0 signalling"; "thirty-eight microns" (Tile/Klangkerne) | **Gap.** README §12.1 has 18 mm², 2.1B, 0.4 µm and ASSI 2.0; it misses the 38 µm height. Roster item 7 gives Intel's real Foveros Direct "below 5 µm" and does not state V1's 0.4 µm. Added to the roster V1 section |
| 15 | Klangkerne spelling "Foveros 2.0 hybrid bond" (Tile/Klangkerne) | **Misquote in V2.** README §12.1 quotes it as "FOveros 2.0 hybrid bond". Corrected to the V1 spelling in README §12.1, with a note |
| 16 | Killer S1 "re-engineers these OPPO innovations for Intel's 14A-E"; "FOveros 2.0-integrated tile on Intel 14A-E" (Tile/KillerS1) | Covered: README §12.1 |
| 17 | ZAM controller on 14A-E; "not frequency-bound" (Tile/ZAM) | Covered: README §12.1 |
| 18 | tile-sizes.js "least dense", "PowerDirect", `1.4` factor | Covered: README §12.1 and §12.5 |
| 19 | LP Island cluster "independent 06E/14A-E tiles" (tile-catalog.js) | **Gap.** Not in any V2 doc. Added to the roster V1 section |
| 20 | 04A and 06E figures against 14A: "+62% Perf/mm²", "−48% Active power", "+54% PPW", "−61% Idle leakage", "+22% IPC" (hub, Lunar Eclipse, Darkmont) | Partly covered: README §12.1 has most of them. Missing: Darkmont's reasons "lower interconnect resistance, tighter gate control, and reduced parasitic capacitance". Added to the roster V1 section as the 14A baseline that 04A and 06E are measured against |
| 21 | "Panther Lake’s 14A node" (Darkmont, Lunar Eclipse) | **Coordinator ruling, not Francis:** README §12.5 rules it a slip, because Panther Lake ships on 18A. This needs Francis's sign-off before V2 uses 18A |
| 22 | IPU "Lunar Lake / Meteor Lake era" (Tile/IPU) | Open in README §12.5 (unsettled). IPU moves to 06E (Francis), so the line no longer applies to 14A-E |
| 23 | Hero "Intel 14A-E" with no nm figure; SKU tables with no class descriptor (hub, SKU pages) | Recorded in README §12.3; not settled |
| 24 | SKU "Lithography (Ancillary)" list (107 SKUs) | Covered in README §12.1. See §7 for the inconsistencies |
| 25 | PSM "security, management, and power control functions onto a dedicated 14A-E tile"; "Intel® CSME 2.0 · Silicon Security Engine · Intel® EGP · Microsoft Pluton · vPro®" (hub) | Covered in part: tech-roster says Pluton and EGP both stay. CSME 2.0, Silicon Security Engine and vPro are not named in any 14A-E doc. They are PSM tile content, so they belong to the PSM thread. Listed here so they are not lost |
| 26 | I/O "Thunderbolt 6 · PCIe 6.0 · USB4 Gen 5 · NVMe 3.0 · 2.5GbE" on 14A-E (hub) | Covered in part: tech-roster S4 names V1's 2.5GbE. The rest is I/O tile content (I/O thread) |

## 7. V1 inconsistencies found (not changed; for Francis)

1. The SKU "Lithography (Ancillary)" line lists IPU on all 107 SKUs, including the 12 Core 500 SKUs whose IPU row says "Not present · no camera pipeline on Core 500".
2. The SKU ancillary list omits the memory controller (ZAM page: "Intel 14A-E Controller") and the Thread Director scheduler logic (hub), although both are 14A-E on V1.
3. The hub card's "Tiles built on 14A-E" names "vPro/Pluton", "Network I/O", "SmartSound", "Wake-on-Voice" and "Display partial logic". The SKU line names PSM, I/O, Klangkerne, GNA and Display. The tile pages say "Display" and "I/O" are whole tiles on 14A-E, not partial logic.
4. Two spellings appear, each in its own context: "Foveros 2.0 hybrid bond" names the die-to-die bond between the Klangkerne base die and SoRT (Klangkerne page); "FOveros 2.0" names the photonic interconnect (hub, Killer S1 page). Recorded as written, with no change.
5. "Intel 14A-E (Lunar Lake / Meteor Lake era)" (IPU page) dates the node to products that shipped years earlier.
6. "Panther Lake’s 14A node" (Darkmont, Lunar Eclipse): Panther Lake ships on Intel 18A.

## 8. What this branch changes (not merged)

- Adds this file.
- `tech-roster.md`, V1 section: adds items 4, 10, 11, 12, 13, 14, 19 and 20 above, verbatim, with the page for each.
- `README.md` §12.1: corrects the Klangkerne quote to V1's "Foveros 2.0" spelling.

No other content is changed. No V2 proposal is re-proposed.

Follow-up (Dec 18, coordinator): proposal sections in README §6, tech-roster (research additions, inherited kit, beyond-kit items, on-package regulation line) and SECURITY §3 are marked REJECTED; yields revert to V1's ">98%"; row 4 corrected.
