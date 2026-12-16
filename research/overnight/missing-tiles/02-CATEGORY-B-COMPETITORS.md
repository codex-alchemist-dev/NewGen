# Category B: blocks competitors ship that Eventide V1 lacks

Same conventions as file 01 (G = grounded, S = speculative, sizes are estimates). Many competitor headline blocks are ALREADY matched by V1; that list is at the bottom so nobody re-proposes them.

---

## B1. Hardware Memory Tagging (Apple MIE / Arm MTE / x86 ChkTag) — RANK 2 overall
**What:** every 16-byte memory granule carries a small tag (4 bits); every pointer carries a matching tag; the hardware checks them on each load/store and traps use-after-free and buffer overflows. Always on, no software rewrite.
**Precedent (G):** Arm MTE (Pixel 8+, AmpereOne), Apple Memory Integrity Enforcement (always-on, A19 / M5 family; M5 Pro/Max release lists it), and **Intel + AMD announced ChkTag** through the x86 Ecosystem Advisory Group (Oct 2025), with Linux LAM work already preparing for it. So x86 memory tagging is an Intel roadmap item; Eventide would be the first Intel part to ship it.
**Why:** about 70% of serious CVEs are memory-safety bugs. V1 PSM already sells "Security Beneath the Software", CET shadow stacks and TDT anomaly detection; tagging is the missing piece that stops the bug class itself rather than detecting exploits afterwards. It is also the hardware that Apple now markets on every Mac page.
**Fit:** ISA + load/store unit change on all five core classes (UHP, DP, SPE, UHE, LPE), tag checks in the GPU/NPU MMUs optional. Tag storage: 4 bits per 16 B = 3.1% of memory. Two routes: tags in spare ECC bits (shipping on AmpereOne, zero capacity cost; V1 has inline ECC on Xeon 500 and in-band ECC on Atom), or a 3% carve-out plus a tag cache inside Kache Kore. Measured cost on AmpereOne: mid-single-digit % on most server workloads (deep/A1-B1-C2-deep-notes.md). Touches every core page, Kache Kore, ZAM controller, PSM.
**Overlap:** none. CET (V1) protects control flow; tagging protects data. Complementary.

## B2. Sensing Hub with eNPU (Qualcomm) — MERGED into A2
Qualcomm X2 Elite: dedicated Sensing Hub on a low-power island with **dual eNPUs and 9 MB of its own cache**. This is the strongest precedent for A2 and argues A2 should carry a micro-NPU and its own SRAM so the LPNPU (88 TOPS) can also sleep in Supersaver. Raises A2 to rank 5 overall (see 04-RANKED-SHORTLIST.md).

## B3. Integrated Storage Controller with per-file encryption (Apple SSD controller) — RANK 12 overall
**What:** the NAND flash controller lives in the SoC; the package drives raw NAND (or UFS on phones). Every file gets its own key, wrapped by the secure enclave; AES-XTS at line rate in the DMA path.
**Precedent (G):** Apple M-series and A-series (integrated storage controller + Secure Enclave per-file keys since A7/T2), Apple Data Protection classes.
**Why:** V1 stops at "NVMe 3.0 · PCIe 6.0 ×4 · ~24 GB/s" to an external SSD. ZAM's DirectStorage 2.0 claims "Intel controls every layer: the NVMe controller, the PCIe 6.0 PHY..." so owning the flash controller extends a V1 claim. Benefits: lower idle power (no SSD controller wake), the HWTD/memory scheduler can prefetch straight from flash, and EGP can bind per-file keys. Correction: V1 Atom SKUs already use UFS 5.0 (~7 GB/s) as their storage path, so the UFS host exists; the new part is the integrated raw-NAND controller on laptops/Xeon and per-file keys bound to EGP.
**Fit:** 14A-E, inside or next to the I/O tile, ~5-10 mm² (Apple's controller is a modest block). Touches I/O, PSM/EGP (keys), A1 compression engine, ZAM (DirectStorage tiers).

## B4. Short-Range Radio Cluster: UWB + Thread/802.15.4 + NFC — RANK 14 overall
**What:** ultra-wideband for cm-accurate ranging (digital car keys, find-my, spatial handoff), a Thread/Matter radio for smart-home, and NFC for payments/tap-to-pair.
**Precedent (G):** Apple U1/U2 UWB, Apple N1 (Wi-Fi 7 + BT 6 + **Thread** in one Apple chip, iPhone 17), Samsung/Google UWB, Qualcomm FastConnect, NXP Trimension. Car Connectivity Consortium Digital Key 3.0 uses UWB.
**Why:** Killer S1 has Wi-Fi 7 ×4 bands, 5G, BT 6.2 and SONAR, but no UWB, Thread or NFC. Atom phones need all three to be a flagship phone. Laptops gain UWB presence-lock and spatial device handoff; it also gives SONAR a second, precise ranging source.
**Fit:** add to Killer S1 (14A-E) as a radio block; RF front ends off-package. Digital baseband estimate 2-4 mm². Touches Killer S1, LPNPU (SONAR fusion), PSM (secure element for keys/payments).
**Overlap:** extends Killer S1; not a new tile.

## B5. Integrated SIM (iSIM) secure element — RANK 22 overall
**What:** the SIM lives inside the SoC's secure enclave instead of a card or eSIM chip.
**Precedent (G):** Qualcomm Snapdragon 8 Gen 2+ GSMA-certified iSIM; Thales/Qualcomm demos.
**Why:** V1 Killer S1 ships a 5G modem, but nothing provides the SIM. iSIM saves board space (Atom foldables) and fits EGP's "keys never leave the PSM tile" model.
**Fit:** inside PSM (14A-E), <0.5 mm². Touches PSM, Killer S1.

## B6. Haptic Waveform Engine — RANK 23 overall
**What:** a closed-loop actuator driver that plays haptic waveforms (trackpad clicks, game rumble, phone taps) with back-EMF sensing, in sync with audio.
**Precedent (G):** Apple Taptic Engine + Force Touch trackpad, Cirrus Logic CS40L haptic drivers, Sony DualSense haptics (audio-driven).
**Why:** Klangkerne already owns every audio path with B&O tuning; haptics is audio at 50-500 Hz. DualSense proves audio-rate haptics are a gaming differentiator, and Sonoral's acoustic ray tracing could drive spatial haptics. Small addition with real user-facing payoff (Sony lineage).
**Fit:** a DSP mode + amp-control interface inside Klangkerne (14A-E), ~0.3 mm²; the power amp stays off-package. Touches Klangkerne, Sonoral, ISH (A2) for touch force.

## B7. Hardware Optical Flow (NVIDIA OFA) — MERGED into A7
NVIDIA's Optical Flow Accelerator (Turing-Ada) fed DLSS 3 frame generation; DLSS 4 moved that work onto tensor cores, so as a gaming block it is fading. It still matters for VR reprojection, video frame interpolation and BionzXR motion estimation. Fold into A7 (Vision & XR unit) as its dense-flow engine rather than a separate block.

## B8. Off-package scale-up link (NVLink / NVLink-C2C) — MERGED into A8 + C (photonic I/O)
N1X/GB10 joins its MediaTek CPU die and Blackwell GPU die with NVLink-C2C at 600 GB/s; GB200 NVL72 joins 72 GPUs. Eventide's FOveros 2.0 already beats C2C on-package (448 Tbps). The gap is OFF-package: two docked X9s cannot be joined. Covered by A8 (network) and C-category photonic external I/O.

## B9. Out-of-band management over cellular (Snapdragon Guardian) — RANK 24 overall (feature)
Qualcomm X2 Elite markets remote lock/wipe/locate over the modem. Eventide has CSME 2.0 AMT and a 5G modem in Killer S1 but V1 never connects them. Feature: AMT reachable over 5G even with the OS off. A PSM + Killer S1 wiring item, no new silicon.

---

## Already matched by V1 (do NOT propose)
- Apple: unified memory (ZAM unified, HW coherent); Fusion two-die SoC (FOveros 2.0); ProRes engines (BionzXR ProRes 8K120); Neural Accelerators in each GPU core (XMX5 in Xe5); 16-core Neural Engine (HNPU 256 TOPS); per-port TB controllers (4× TB6 in I/O tile); CPU matrix (AMX on UHP/DP/SPE); Secure Enclave key vault (EGP); Always-On Processor (partly LPNPU/GNA; rest is A2).
- AMD: XDNA NPU (HNPU/LPNPU); Infinity Cache / 3D V-Cache (Kache Kore, 4 GB, "40×"); Infinity Fabric (FOveros 2.0); PSP (PSM/CSME); Xilinx AV1 media (BionzXR). Xilinx FPGA fabric is NOT matched: see C category.
- NVIDIA: NVENC/NVDEC (BionzXR + MFX); RT cores/tensor cores (RTU5/XMX5); Reflex/G-SYNC (XeLL Pro+, Display VRR); decompression engine (Elementalist V2 decompressor, already KEPT); Grace LPDDR5X (ZAM + DDR6).
- Qualcomm: Hexagon NPU (HNPU), X75 modem (Killer S1 5G), Spectra ISP (IPU 8.2 201 MP).
- Google Tensor: TPU (HNPU), Titan M2 / security core (EGP + Pluton).

## Category B ranking (within category; the overall order is in 04-RANKED-SHORTLIST.md)
1. B1 Hardware memory tagging (x86 ChkTag lineage, Apple MIE precedent)
2. B3 Integrated storage controller + per-file encryption
3. B4 UWB + Thread + NFC radio cluster (Killer S1 extension)
4. B5 iSIM, B6 haptics engine, B9 OOB over 5G (small extensions)
Merged: B2 → A2 (raises it), B7 → A7, B8 → A8/C.

Sources: Apple M5 Pro/Max newsroom (Mar 2026); Qualcomm X2 Elite deep dive (HotHardware); ServeTheHome RTX Spark N1X overview; Intel community blog "ChkTag x86 Memory Safety" and AMD/Intel x86 EAG anniversary blog (Oct 2025); TechInsights Apple N1 floorplan (Wi-Fi 7/BT 6/Thread).

> **Update (round 119):** B5 area is <1 mm² (shipping Snapdragon iSIM "less than 1 sq mm"), not <0.5. The integrated TRE needs a GSMA SGP.18 / PP-0117 certification (GSMA eSA or SOG-IS EUCC), separate from V1 PSM's FIPS 140-3 L2. See round119/124.
