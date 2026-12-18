# I/O tile V2: questions for Francis

Work did not stop on any of these. Each has a proposed default that the design already uses. Nothing here is decided.

## A. V1 conflicts (V1 says two things; which wins?)

| # | Conflict (V1 quotes) | Proposed default |
|---|---|---|
| A1 | **Display path.** Tile: "reserves a portion of its PCIe 6.0 fabric for the iDP display protocol"; table: "iDP over TB6 tunnel"; Display tile: "iDP 1.0 over PCIe 6.0 ×16×3 is the native path"; SKUs: TB6 "supports Intel×Sony eDP 2.0 tunnel". | Internal panels: Display tile's ×16×3 (native). External: DP 2.1 / iDP tunnelled over TB6 by the I/O tile. The "eDP 2.0 tunnel" is the SKU name for the same external path. |
| A2 | **USB4 generation.** Tile and hub: "USB4 Gen 5 · 80 Gbps". SKUs: "USB4 Gen 4×2 (80 Gbps)". Real USB4 v2 runs Gen 4 lanes at 40 Gbps PAM3 ×2 = 80 Gbps. | "USB4 Gen 4×2 (80 Gbps)" is the real-world name; "USB4 Gen 5" stays as Eventide's product name for the same port. |
| A3 | **PCIe tunnel figures.** TB5 "PCIe Gen 4 tunnelling (32 Gbps per ×4)"; TB6 "PCIe Gen 5 tunnelling (64 Gbps per ×4)". Intel's TB5 announcement says "Double the PCI Express data throughput" of TB4, which is 64 Gbps; PCIe 5.0 ×4 is 128 Gbps raw. | Keep V1 wording; V2 docs quote PCIe 5.0 ×4 = 128 Gbps raw for TB6 tunnels. |
| A4 | **Port sharing.** Tile: TB6 "4" ports and USB4 "2 (shared with TB6)"; hub: "Up to 4× TB6 / USB4 Gen 5 ports". | Four Port Cores total; any of them runs TB6 or USB4 (IO-A). |
| A5 | **Lane counts.** Two independent PCIe 6.0 ×4 NVMe slots = 8 lanes; SKU "Max # of PCI Express Lanes" 16 / 28 / 64. | SKU figures count physical lanes; tunnelled ×16 over Light Dock is extra (IO-F). |
| A6 | **Thunderbolt version for Sony cameras.** Hub BionzXR: "Sony α-series and Cinema Line plug-and-play via USB-C and Thunderbolt 5." I/O tile ports are Thunderbolt 6 with "full backward compatibility with Thunderbolt 3, 4, 5". | Cameras are Thunderbolt 5 devices running on TB6 ports; no change. |
| A7 | **Throttling owner.** Tile: the PSM is "dynamically throttling lower-priority I/O". Rule since Dec 17: HWTD gates everything. | PSM monitors and requests; HWTD decides (coordinator ruling). |

## B. New V2 items needing Francis

| # | Question | Proposed default |
|---|---|---|
| Q1 | Light Dock at 2.4 Tbps per direction (12 wavelengths). Keep it, or size to a dock bandwidth you have in mind? | 2.4 Tbps: carries a full ×16 eGPU plus all four TB6 ports' worth of devices at 70% load. |
| Q2 | Internal-slot eGPU (PCIe 6.0 ×16 over Light Dock, 12.8× V1's eGPU figure). Wanted? | Yes, Tier 4 as V1. |
| Q3 | UFS 5.0 host for the phone tiers on the I/O tile (no V1 page names its home). | Yes, as a UFS Port Core. |
| Q4 | Input (keyboard, pointer, pen) inside Need Technologies Tier 1 with display, or a sixth tier? | Inside Tier 1, keeping V1's five tiers. |
| Q5 | Do SKU lane counts stay physical-lane counts? | Yes. |
| Q6 | Which thread owns the fibre route from package edge to the chassis connector (Light Dock)? | Packaging / FOveros 2.0. |
| Q7 | Service-replaceable I/O tile (your Dec 16 repairability route): how is it swapped? | Left open; no design yet. |
| Q8 | Echo Lane: is "secure fields never echo + PSM lane-kill bit" enough, or should echo be opt-in per app? | Default on, secure fields excluded. |
| Q9 | Light Dock fast-mode receive (release before tag check) as an option? | Strict mode only. |
| Q10 | Default stripe: Mirror-Read (48 GB/s reads, 24 GB/s writes, survives a drive failure) or RAID-0 (48 GB/s both ways, no redundancy)? | Mirror-Read (ROUND-2 §4). |
| Q11 | Core i500: gate the DP core per keypress (≈24 µs, ≈0.3 mW while typing) or hold it clock-gated (≈9 µs, ≈20 mW)? | Gate per key; Typing Hold as an HWTD choice (ROUND-2 §5). |

## C. V1 against Francis's own picks (listed for Francis; no recommendation)

| # | V1 says | Francis's pick |
|---|---|---|
| C1 | "Intel 2.5GbE · 2.5 Gbps · ×1 lane (PCIe Gen 3) · 1 · Ethernet 802.3bz"; hub: "Intel 2.5GbE on-package" | 10GbE on the I/O tile (14A-E standards baseline S4, approved Dec 16) |
| C2 | FOveros 2.0: "Modulation PAM-8 silicon photonic ring modulators; 1310nm wavelength" | Comb-fed coherent receive, 16-QAM primary, PAM-8 fallback (post-lock change, approved Dec 16) |
| C3 | "The Eventide PSM … tile works hand-in-hand with Need Technologies to monitor CPU demand and thermal state, dynamically throttling lower-priority I/O when the system approaches thermal limits." | Dec 17 rule: nothing is envelope gated; HWTD gates everything |
