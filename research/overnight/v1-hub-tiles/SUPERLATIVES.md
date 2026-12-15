# V1 Eventide: "first / only / most" claims ledger (hub + tiles)

Overnight research (not V2). This lists every superlative on the hub, tile and technology pages and in the catalog, with a real-world check where one is possible (web-checked Dec 15, 2026).
Eventide is set in 2028, so a "first" counts as **defensible** if nothing real has done it as of today (Dec 2026). V2 would keep or reword these; that's Francis's call.

| # | Claim (page) | Real-world status | Verdict |
|---|---|---|---|
| 1 | "**World-first AV2 hardware encode**"; "Zero prior hardware implementations" (hub, BionzXR); catalog "AV2, first to ship" | AV2 v1.0 spec was released May 29 2026. As of then only reference/CPU software existed (AVM reference model, dav2d decoder), and Phoronix says new GPUs with AV2 support will take "a while" ([Phoronix](https://phoronix.com/news/av2-1.0-specification-released)) | **Defensible for 2028.** The spec date gives V1 a real anchor. |
| 2 | "World-First Consumer PAM-8 · 1310nm" photonic link; "World-first photonic tile interconnect in a consumer package" (hub) | No consumer chip uses an on-package photonic die-to-die fabric today. Lightmatter's Passage is datacenter-class | Defensible |
| 3 | "First consumer chip to leverage three distinct in-house Intel process nodes" (hub) | Panther Lake uses **two** in-house active nodes: 18A compute and Intel 3 for the 4-core GPU tile. Its 12-core GPU is TSMC N3E and its I/O tile TSMC N6, on a passive base of unstated node ([Notebookcheck on SemiAnalysis teardown](https://www.notebookcheck.net/Panther-Lake-teardown-reveals-Intel-18A-in-detail-TSMC-still-leads-in-density.1410032.0.html)) | **Holds.** Three in-house active nodes would be a first. |
| 4 | "The first iGPU to decisively surpass dedicated desktop flagships" (hub) | No real iGPU does | Defensible (and backed by V1's own E1080 numbers) |
| 5 | "The world's first camera-grade media engine integrated in a consumer…" (hub, BionzXR) | Phone SoCs carry flagship ISPs, and Apple silicon has ProRes engines. "Camera-grade" is subjective | Soft. Defensible as "Sony camera-grade". |
| 6 | "**First Non-Apple** ProRes RAW" (BionzXR codec table); "ProRes — First Non-Apple" (dossier 09) | **Not true in the real world:** Nikon Z9 records **internal 12-bit ProRes RAW** since firmware 2.0 (2022) ([Nikon](https://www.nikon.com/news/2022/0414_mirrorless_01.htm), [DIYPhotography](https://www.diyphotography.net/the-nikon-z9-gains-internal-12-bit-prores-raw-8k-12-bit-n-raw-and-other-new-features-in-v2-0-firmware/)), and Atomos/DJI recorders encode it too | **Wrong as worded.** Defensible version: "first non-Apple PC/APU with ProRes RAW hardware encode". |
| 7 | "World's first fully vertically integrated audio stack on a consumer…" (Klangkerne) | No real consumer SoC stacks an acoustic ray tracer on an audio DSP die | Defensible |
| 8 | "World's first shipping consumer sound-ray-tracing silicon" (catalog, SoRT) | AMD TrueAudio Next uses GPU compute; there is no dedicated audio RT silicon in consumer chips | Defensible |
| 9 | "A world-first scenario where the system draws as little as 1–5W" (hub, LPE) | Phones and many ARM laptops already idle and run light tasks in 1–5 W | **Weak.** Defensible only as "a 376-core x86 platform at 1–5 W". |
| 10 | "Intel 04A … the world's most advanced mobile node"; "The most advanced transistor node Intel has ever mass-produced"; HNPU "On the World's Most Advanced Node" (hub, HNPU, catalog) | In-fiction claims | OK (fiction). Watch the qualifier drift: "mobile node" vs "node". |
| 11 | "The UHP is Intel's fastest-clocking x86 core ever" (hub) | Real record: Core i9-14900KS 6.2 GHz. V1 UHP boost is 6 GHz (X9 SKU data), and V8 claims an "effective 10 GHz" | Holds only via the V8 "effective" figure. Plain 6.0 GHz is below the 14900KS's 6.2 GHz ([Intel ARK: "up to 6.20 GHz"](https://www.intel.com/content/www/us/en/products/sku/237504/specifications.html)). Context: Francis's V2 Solar Eclipse max turbo of 6.5 GHz (project memory) would clear it. |
| 12 | "Instruction throughput per mm² is unmatched in the x86 landscape" (hub, SPE) | Not testable | Fiction OK |
| 13 | "The highest-quality, lowest-latency gaming experience on any mobile platform" (hub) | Not testable | Fiction OK |
| 14 | "iDP 1.0 is the only mobile interface with bandwidth and color fidelity…" (Display) | iDP is fictional; the claim is self-referential | OK, but iDP's own bandwidth maths is off (dossier 07) |
| 15 | "Most power-efficient silicon in the package" (MFX) | Conflicts internally with 06E being the "Efficiency-First Node" and LPNPU/GNA power | **Internal conflict** (dossier 04 §6.6) |
| 16 | "DDR6-9600+ represents the fastest conventional memory standard" (ZAM) | DDR6 isn't finalised by JEDEC as of 2026 | Fine for 2028 fiction |

## Takeaways (no decisions)
- Most "firsts" are **defensible for a 2028 product**: AV2 encode, consumer photonic fabric, three in-house nodes, audio ray-tracing silicon.
- Two are **wrong as worded in the real world**: "First Non-Apple ProRes RAW" (Nikon Z9, 2022) and, for a plain clock, "fastest-clocking x86 core ever" at 6.0 GHz.
- One is **weak**: "world-first 1–5 W" without the "376-core x86" qualifier.
