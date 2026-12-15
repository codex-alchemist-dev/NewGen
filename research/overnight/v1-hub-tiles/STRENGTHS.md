# What V1 Eventide does best: strengths to carry into V2

Overnight research (not V2). This lists what V1 already does well, so that V2 keeps every one of these while it settles the open items. Each strength cites where it lives in V1 and why it works.

## 1. The big ideas
1. **One chip, many identities: 0.5 W → 2,000 W.** AFFINITY™ turns a power range into a personality: "the exact same silicon that sips 0.5W on a park bench becomes a 2,000W monster in its dock". Few product stories are this easy to remember. (Hub, Thread Director)
2. **"Every function. Its own silicon."** Each job gets a purpose-built tile with its own node, partner and tagline. That's a modular story that scales from a phone (Atom) to a mobile supercomputer (Xeon 9). (Hub tile mosaic, catalog)
3. **A cache at the heart of the package.** Kache Kore sits "at the physical center", shared by CPU, GPU and NPU at once. "How Intel Beats x3D" is a clean, competitive headline, and V2 has built on it with stacked SRAM + IGZO tiers. (Hub, catalog)
4. **Light instead of wire.** FOveros 2.0's physics holds up: RC-limited copper runs ~50 ps/mm and SiN waveguides ~7 ps/mm. Its real anchor is strong: Lightmatter's Passage M1000 already moves 114 Tbps across a ~4,000 mm² interposer, so 448 Tbps in 2028 is a believable step. (Hub, PARTNER-CHECKS)
5. **A scheduler good enough that more cores are never the problem.** The hardware Thread Director's sub-100 ns decisions, LPNPU co-pilot, and five (plus a sixth GPU-coupled) core classes embody Francis's "scalability through cores" principle. (TD page)

## 2. Craft and rigor
6. **Formula-true GPU tables.** Every E-series and D-series card rebuilds exactly from its unit counts: shaders = cores × 512, pixel fill = ROPs × clock, texture fill = TMUs × clock, constant TOPS per unit. E1080 AI TOPS land at exactly 5.06× the RTX 5090's 3,352. (DERIVED-NUMBERS, COMPETITOR-CLAIMS)
7. **SKU data that adds up.** The X9-599HKX's 20,992 KB L1, 388 MB L2 and 56 MB L3 rebuild exactly from the per-core figures on five CPU pages, and all five clock pairs match the hub. (CROSS-CHECKS §1)
8. **The audio page shows its work.** Klangkerne's "6.5 milliseconds, accounted for" motion-to-ear waterfall, "Every number justified", the 0.02 ms hybrid-bond handoff, 2.67 ms deadline, 118 mW typical vs 1,840 mW CPU, and "+38 µm" stack height are consistent across Klangkerne, Sonoral and the catalog. (Klangkerne, Sonoral)
9. **Honest framing devices.** The Sonoral line "DXR is the spec; RTX is the machine. Same architecture of trust, applied to sound." explains a whole spec/implementation split in one sentence. (Sonoral)
10. **Precise taglines with rhythm.** "Every Wire. Every Protocol. One Tile." · "Eight Bands. One Intelligence." · "Security Beneath the Software" · "Intelligence That Never Waits." · "Ray traced. In silicon." (V1-FRAMING-QUOTES)

## 3. Grounding: V1 was right where it counted
11. **ZAM is real.** "Z-Angle Memory" matches the real Intel + SoftBank SAIMEMORY program (announced Feb 2026, prototypes FY2028), which lands right in Eventide's 2028 window. (00-INDEX)
12. **AV2 encode as a world-first** is well-timed: the AV2 1.0 spec shipped May 2026 and no hardware encoder exists yet. (SUPERLATIVES)
13. **"First consumer chip with three in-house Intel nodes"** holds: Panther Lake uses two (18A + Intel 3). (SUPERLATIVES)
14. **GNA history is right**: GNA 1.0 in Ice Lake, and vision inference has a real precedent in GNA 3.1. (dossier 03)
15. **Beosonic, Ford × B&O, Dolby Vision 2, Intel Smart Sound, Panther Lake B390** are all real and correctly named. (PARTNER-CHECKS, COMPETITOR-CLAIMS)
16. **Kache "40× AMD V-Cache"** is correct against a single V-Cache die, and V1's "x3D tops out at 192 MB" matches the real 9950X3D2. (CROSS-CHECKS §1)

## 4. User-facing ideas worth keeping intact
17. **Supersaver's "Screen at 0Hz between page turns … The OS ticks only when you do."** It's a vivid picture of idle. (TD day-in-the-life)
18. **2DKR's "Zero 3D ALUs. Zero shaders. Zero Z-buffers."** A dedicated 2D die lets every 3D GPU power off at the desktop. That's a simple, provable efficiency story. (Hub, 2DKanvas, catalog)
19. **"Any GPU can output to any display, simultaneously, without MUX switching."** This fixes a real laptop pain point. (Display)
20. **SoRT's "0.0% GPU frame time"**: audio ray tracing that never steals RT hardware from rendering. (Catalog, Klangkerne)
21. **The LP power cluster**: Druid, BionzXR, LPNPU and LP Island "power up and down together but are physically separate dies". It's a clean way to describe an always-on domain. (Catalog)
22. **V8 HyperBOOST**: a car-culture metaphor (Ford V8 offset firing) for burst scheduling that people remember. (Hub, Solar Eclipse)
23. **Phone to 2 kW in one architecture**: Atom carries the same LP Island, Druid, 2DKR and Thread Director "rescaled for a phone chassis". DX dual-Killer "phone appears as two devices" is a memorable trick. (Hub Atom section, Atom Ultra)

## 5. Partner lineage done well
24. Each partner brings a recognisable heritage: **Sony** (BIONZ → BionzXR, IPU camera ingest), **Bang & Olufsen** (Klangkerne, Ford tuning lineage), **OPPO** (Killer S1 signal engineering, MariSilicon as precedent), **Lightmatter** (photonic fabric), **Microsoft** (Pluton, with Intel IPSE as the real precedent). This matches the NewGen rule that every page shows the lineage of its member companies.
