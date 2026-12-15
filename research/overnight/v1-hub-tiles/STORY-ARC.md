# The V1 story arc: how V1 pitches Eventide, end to end

Overnight research (not V2). This file collects V1's own narrative claims and taglines into one flow, in the order the hub tells them, with each tile page's line added where the hub hands off to it. Every quote is verbatim, and its source is in brackets. The only additions are the act titles and a few short notes on how the story is built; nothing is changed or proposed.

---

## Act 1. The promise
> "Intel® Core™ Architecture · Generation Eventide · 2028" / "EVENTIDE" / "Core Ultra 500 / Xeon 500 Series" *[Hub hero]*

> "Every function. Its own silicon. Eventide is not a monolithic processor. It is an orchestrated mosaic of purpose-built tiles — each manufactured on the process node optimal for its function, each operating independently or in concert. From always-on neural inference to 16K display output to zero-latency audio — this is what it means to build a complete platform from the silicon up." *[Hub, Tile Mosaic]*

## Act 2. The silicon foundation
> "Four process nodes. One package." *[Hub, Silicon Foundation]*

> "Eventide is the first consumer chip to leverage three distinct in-house Intel process nodes and a photonic tile interconnect simultaneously. Every tile is assigned its optimal manufacturing process — delivering performance, efficiency, and cost advantages that no monolithic design could achieve." *[Hub]*

## Act 3. Light replaces wire
> "FOveros 2.0 — FiberOptic-VEROS — is the result of a deep engineering collaboration between Intel and Lightmatter USA, the photonic interconnect IP company. Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper. Light replaces wire. The result: 448 Tbps of aggregate bandwidth at 0.08 pJ/bit — a 31× efficiency gain over equivalent electrical links. And because photons travel faster through the waveguide medium than electrons through copper at scale, tile-to-tile signaling latency drops by ~70%. This is what makes the 4× E1080 GPU multi-tile configuration possible — and what makes Kache Kore™ an effective bLLC for the entire SoC at once." *[Hub]*

*How it's built:* this act sets up the two acts after it. Light makes the 4-GPU flagship and the shared cache possible.

## Act 4. Five cores, one vision
> "Five core types. One unified vision." *[Hub, Core Architecture]*

> "Eventide introduces the most segmented core architecture in x86 history — each core type purpose-built for a specific performance regime. Complexity is managed by the dedicated Thread Director tile and FOveros 2.0 photonic scheduling bus, not software." *[Hub]*

> "SOLAR ECLIPSE" / "Ultra High Performance · P-core Evolution" and "LUNAR ECLIPSE" / "Ultra High Efficiency · Next-Gen Lunar Lake Heir" *[Hub core cards]*

> "Solar Eclipse (UHP) is the flagship single-thread core, home to V8 HyperBOOST — all 8 UHP cores firing in a Ford Mustang V8-inspired offset sequence (1-4-6-3-8-5-7-2) to sustain an effective 10 GHz across 8–40ms burst windows." *[tile-catalog.js, compute]*

> "Always-on. Always present. The tile that never sleeps." *[tile-catalog.js, LP Island]*

## Act 5. The cache at the heart
> "Kache Kore™ How Intel Beats x3D" *[Hub, Cache Architecture · Intel 04A]*

> "Kache Kore™ is Intel's counter-strike — a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path. It's not just more cache — it's cache at a scale that functions as cache-latency DRAM for the entire APU." *[Hub]*

> "Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB — and it's shared across CPU, GPU, and NPU simultaneously." *[Hub]*

> "Every tile's shortest path to everywhere else." *[tile-catalog.js, Kache Kore™]*

## Act 6. The intelligence that runs it all
> "Thread Director Unified Intelligence." *[Hub]*

> "Intelligence That Never Waits. The Hardware Thread Director is not a software scheduler. It is dedicated silicon — a purpose-built arbitration engine woven into the FOveros 2.0 photonic fabric, orchestrating Eventide's 5-class heterogeneous architecture at sub-100ns latency." *[Thread Director page]*

> "And through AFFINITY™, that same engine gives one physical chip many identities: the exact same silicon that sips 0.5W on a park bench becomes a 2,000W monster in its dock — without ever feeling like a different machine." *[Thread Director page]*

> "5-Class Core Arbitration" · "LPNPU Co-Pilot (AI-Assisted Scheduling)" · "V8 HyperBOOST Sequencer" · "Tile Sleep / Wake Orchestration" · "GPU Escalation + NPU Offload" *[Hub capability cards]*

## Act 7. Graphics for everything
> "Three GPU architectures. One for everything." *[Hub, Graphics Architecture]*

> "Eventide houses three distinct graphics architectures: Arc Elementalist for extreme performance, Arc Druid for sustained efficiency, and the 2D Kanvas Renderer for zero-cost desktop composition. Each operates on dedicated silicon — freeing every transistor to do exactly what it was designed for." *[Hub]*

> "The Arc 1000 Series. A new tier is born. … The 1000 Series is the first tier to leave dedicated desktop flagships behind — in every metric." *[Hub]*

> "Discrete-class graphics, integrated on package." (Elementalist) · "Always-on. Never asked to spin up anything else." (Druid) · "Purpose-built 2D silicon. Zero shaders. Zero waste." (2DKR) *[tile-catalog.js]*

> "Zero 3D ALUs. Zero shaders. Zero Z-buffers." *[Hub, 2DKR]*

## Act 8. A tile for every function (roll call)
Each tile page opens with its own headline *[tile pages]*:

| Tile | Headline | Catalog tagline |
|---|---|---|
| HNPU | "256 TOPS. On the World's Most Advanced Node." | "The world's most advanced node, built for matrix math." |
| LPNPU | "88 TOPS. Under One and a Half Watts." | — |
| GNA 5.0 | "The Engine That Never Sleeps" | "The engine that never sleeps." |
| BionzXR | "Camera-Grade. Codec-Complete." | "The flagship media engine. AV2, first to ship." |
| MFX | "Streaming Without the Tax." | "Streaming, without the power tax." |
| IPU 8.2 | "201 Megapixels. Zero Compromise." | "201 megapixels. Zero compromise." |
| Display | "One Controller. Six Displays. No Limits." | "One controller. Six displays. No limits." |
| I/O | "Every Wire. Every Protocol. One Tile." | "Every wire, every protocol, one tile." |
| Killer S1 | "Eight Bands. One Intelligence." | "Eight bands. One intelligence." |
| PSM | "Security Beneath the Software" | "Security beneath the software." |
| ZAM | "Z-ANGLE MEMORY" | "Memory, mounted vertically, on package." |
| Klangkerne | "Klangkerne™ / Ray traced. / In silicon." | "The base of Eventide's audio stack — DSP first, ray tracing bonded on top." |
| SoRT | — | "Real acoustic ray tracing, hybrid-bonded onto Klangkerne, for 0.0% frame cost." |
| Sonoral™ | "DXR is the spec; RTX is the machine. Same architecture of trust, applied to sound." | — |
| AcoustX | "The open, royalty-free API for hardware acoustic ray tracing." | — |

> "Eventide's always-on intelligence layer. Running at under 1.4W peak, the LPNPU never sleeps — monitoring ambient audio for wake-on-voice, co-piloting the Hardware Thread Director with predictive AI task dispatch, and running SONAR presence detection from WiFi signal analysis." *[Hub, LPNPU card]*

*How it's built:* the "never sleeps" line appears on three tiles (LP Island, GNA, LPNPU). Together they form the always-on layer under the whole story.

## Act 9. One generation, every tier
> "One generation. Four tiers. Zero compromise." *[Hub, Product Family]*

> "Eventide is a unique one-off generation — not a platform. Each tier is purpose-engineered for a specific use profile, from the ultra-portable Core 500 to the no-limits Core Xeon 500." *[Hub]*

| Family | Family page headline | Hub card closing line |
|---|---|---|
| Core 500 | "Fanless by design. Nothing to spare." | "Fanless designs; ultra-thin; extreme battery life." |
| Core i500 | "The classic tier. No LP complexity." | "Classic Intel performance tier; gaming + workstation without LP complexity." |
| Core Ultra 500 | "The everyday Eventide flagship." | "The everyday Eventide experience. Flagship laptop tier." |
| Core Xeon 500 | "No compromise. Mobile supercomputer." | "No-compromise. Mobile supercomputer." |
| Atom 500 | "Eventide, rescaled for your pocket." | "Everyday mainstream phones; extreme battery life." |
| Atom Ultra 500 | "Two radios. One phone." | "Signature dual-ISP WiFi bonding; the top phone tier." |

> "One architecture. Now in your pocket. Intel Atom returns as Eventide's phone/mobile SoC tier — the same LP Island, Arc Druid and Thread Director architecture as Core 500, rescaled for a phone chassis." *[Hub, Product Family · Phone]*

## Act 10. One chip, many identities
> "The AFFINITY™ System" *[Hub, Intelligent Power Management]*

> "Eventide's AFFINITY™ System is dynamic and user-choosable at the same time — the AI and the human share the wheel. … Enforcement happens in silicon — sub-millisecond transitions, wake vetoes, envelope caps." *[Hub]*

> "AFFINITY is also context-aware : the machine carries a completely different profile set depending on whether it runs on battery, on a power adapter, or docked. And it is not a TDP throttle — profiles optimize for smoothness first … 2D Kanvas keeps scrolling silky while GPUs sleep, FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing), the display drops below the industry 1Hz floor to true refresh-on-demand, and the OS itself stops ticking until the next event. Even the monstrous Core™ Xeon® 9 can AFFINITY down to 0.5–5W — then wake up in its dock as a 2,000W machine." *[Hub]*

> "Battery · Supersaver 0.8W" / "Reading on the train" / "LPE cores only. Screen at 0Hz between page turns. Compute tile, E1080s, and Druid all power-cut. The OS ticks only when you do." *[Thread Director page, "A Day In The Life · Core™ Xeon® 9 599HKX"]*

## Act 11. Pick yours
> "Eventide SKU Library" · "Atom SKU Library": "Filter Eventide SKUs by product family, series, suffix, and target price range." *[Hub]*

107 SKUs follow, from $85 to $10,999 *[Hub filter range; skus.json]*.

---

## How the arc is built (observations only)
- **It moves from foundation, through engines and orchestration, to the products.** Nodes → light → cores → cache → scheduler → graphics → tiles → families → power → SKUs. Each act sets up the next.
- **Light (Act 3) is the keystone.** The 4× E1080 configuration, the chip-wide cache, the tile power-gating in AFFINITY and the photonic scheduling bus all trace back to it.
- **Two refrains frame the whole pitch.** "Every function. Its own silicon." opens it; "one physical chip many identities" (0.5 W → 2,000 W) closes it.
- **The always-on layer** (LP Island, LPNPU, GNA, "never sleeps") quietly runs under every act. That's why the Supersaver scene lands.
