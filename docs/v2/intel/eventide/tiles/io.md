# I/O Controller (Intel 14A-E): V1 framing, claims ledger, surpass list

## V1 framing (verbatim)
- "Every Wire. Every Protocol. One Tile."
- "All wired connectivity from a single isolated tile — Thunderbolt 6, PCIe 6.0, NVMe 3.0, USB4 Gen 5, and 2.5GbE — with Intel Need Technologies ensuring bandwidth is always allocated to what matters most."
- Badges: "160 Gbps Thunderbolt 6 Symmetric", "240 Gbps Bandwidth Boost Unidirectional", "24 GB/s NVMe 3.0 Sequential Read", "4 × Thunderbolt 6 Ports"
- "Intel Need Technologies is a proprietary QoS (Quality-of-Service) framework built into the I/O Controller tile."

## Claims ledger
| ID | V1 claim | Status | Note |
|---|---|---|---|
| O1 | TB6 160 Gbps symmetric, 240 Gbps boost | KEEP (S) | TB6 is not a shipping standard as of this writing. Label S; TB5 (80 Gbps symmetric, 120 boost) is G |
| O2 | "Built on the USB4 v2 foundation" | KEEP (S) | |
| O3 | PCIe 6.0 "~24 GB/s" for x4 | PROPOSED (awaiting Francis) | x4 at 64 GT/s is ~30 GB/s raw per direction, less after FEC. Say "about 24 GB/s usable" and label |
| O4 | "PCIe Gen 5 tunnelling (64 Gbps per ×4)" for TB6 | PROPOSED (awaiting Francis) | Mixes PCIe 5 tunnel with a PCIe 6 controller. Pick one |
| O5 | "PCIe 6.0 ... ×4 ... 2 ports" and "NVMe 3.0" | PROPOSED (awaiting Francis) | NVMe 3.0 is not a standard name, NVMe 2.x is current. Check |
| O6 | "16K@60Hz or 12K@120Hz over a single cable" | FLAG | Arithmetic: 16384 × 9600 × 60 Hz × 30 bpp ≈ 283 Gbps before blanking. That is above the 240 Gbps boost, so it needs compression. Label S and state the compression |
| O7 | "Need Technologies" tiers, "<100 µs display latency" | KEEP (S) | Name to confirm (Q12). "Need" reads like a typo of a brand name |
| O8 | "Klangkerne QoS keeps audio latency locked at <1 ms" | PROPOSED (awaiting Francis) | Audio QoS is in the I/O tile, the <1 ms is in the Klangkerne page. Keep one owner |
| O9 | "Intel vPro AMT extends security to the I/O layer" | KEEP | Matches PSM |
| O10 | "DP 2.1 UHBR20 tunnel 80 Gbps aggregated" | KEEP | UHBR20 is 80 Gbps per link |

## Kept decisions that touch I/O
- Tile-to-tile data is photonic. External TB6, PCIe-to-card, USB, Ethernet and display connectors stay electrical at the package edge. The I/O tile is therefore the photonic-to-electrical boundary (Q1).

## Surpass list
1. Photonic internal fabric so the I/O tile is never a bandwidth bottleneck between tiles (S). Lineage: Lightmatter (NewGen member, photonic fabric).
2. Frame-locked display QoS tier at the top of the priority stack (S). Lineage: CRT-VR's frame-locked motion rules (NewGen internal).
3. Lineage: Thunderbolt and USB4 are Intel-led standards (G for TB5).

## V1 verbatim additions (audit item 4)
- "Each port supports full backward compatibility with Thunderbolt 3, 4, 5, and USB4 v1.0 devices."
- "PCIe 6.0 introduces PAM4 (Pulse Amplitude Modulation 4-level) signalling and achieves 64 GT/s per lane"
- Interfaces: "M.2 2280 / U.2 Form-Factor"; "USB 3.2 Gen 2x2 / Alt Mode"; "PCIe Gen 4 tunnelling (32 Gbps per ×4)"; "DP 2.0 UHBR13.5 support".
