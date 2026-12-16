# Storage and I/O: the per-SKU differences vs the real 2026–2028 timeline

This is research only, not V2. Hub-tiles `IO-LINK.md` already covers the I/O tile itself: NVMe 24 GB/s = 75% of PCIe 6.0 ×4, TB6 = 2× TB5, and the ≈1.47 Tbps aggregate. `gpu/12-io-lanes.md` (IO-1..4) and `gpu/06-display-io.md` (DI-4/5) cover the lanes, the iDP lane count, the USB split, the Xeon radio count and the phone TB6 ports. This file adds only the per-SKU differences and the real dates they land on (R40).

## Per-family differences (generator output)

| Family | Storage path (printed) | PCIe lanes / config | TB6 | USB |
|---|---|---|---|---|
| Atom, Atom Ultra (49) | "UFS 5.0 · ~7 GB/s sustained"; DirectStorage "UFS 5.0 → LPDDR6X hot data · no Kache Kore staging" | 16 / 1×8, 2×4 | "Up to 4" (IO-4) | USB4 Gen 4×2 (80) |
| Core 500 (12) | PCIe 6.0 NVMe ~24 GB/s; "NVMe → DDR6 staging → ZAM runtime → Kache Kore" (IO-3) | 16 / 1×8, 2×4 | up to 4 | **USB4 Gen 3×2 (40)** (DI-4) |
| Core i500 (20) | NVMe ~24 GB/s; "NVMe → DDR6 → Kache Kore bLLC" (no ZAM step) | 28 / 1×16, 2×8 | up to 4; **"host, optional" on the 8 F/T** | 80 |
| Core Ultra 500 (20) | NVMe ~24 GB/s; the full DDR6 → ZAM → Kache path | 28 / 1×16, 2×8 | up to 4 | 80 |
| Core Xeon 500 (6) | the same | 64 / up to 8×2; **PCIe 7.0 on the 2 four-tile SKUs** ("primary GPU tile interconnect") | up to 4 | 80 |

## Real timeline (R40)

- **UFS 5.0:** JEDEC targets sequential reads up to 10.8 GB/s (Oct 2025). Samsung announced the first UFS 5.0 part (10.8 GB/s read, 9.5 GB/s write) in June 2026, and Snapdragon 8 Elite Gen 6 supports it.
- **PCIe 6.0 SSDs:**
  - The first is Micron's 9650 (28 GB/s), a datacenter drive in mass production since early 2026.
  - TeamGroup also has a 28 GB/s Gen6 drive, also not for desktops.
  - Client Gen6 SSDs from Silicon Motion are expected in late 2027.

## Findings

- **SIO-1 (Backed): V1's storage numbers land on the real 2028 timeline.**
  - Laptop NVMe at PCIe 6.0 ~24 GB/s arrives just after client Gen6 SSDs (late 2027), so it is on time, and 24 GB/s sits below the 28 GB/s real Gen6 drives.
  - Phone UFS 5.0 at "~7 GB/s sustained" is 65% of the 10.8 GB/s peak, a plausible sustained figure for a part that shipped in 2026.
  - Neither number is aggressive.
- **SIO-2 (L): the DirectStorage path names differ by family, and the Atom and i500 paths differ from the "Intel DirectStorage 2.0" tooltip.** The tooltip on every SKU says "a staged data path from DDR6 through ZAM to the Kache Kore bLLC".
  - Atom: "UFS 5.0 → LPDDR6X · no Kache Kore staging".
  - Core i500: "NVMe → DDR6 → Kache Kore" (no ZAM).
  - Core 500: the full path, including DDR6 that it lacks (IO-3).
  - *Reading (Backed with a reading):* the tooltip describes the flagship path and each family prints its own. Only the Core 500 line is a real mismatch (IO-3).
- **SIO-3 (L): the "host, optional" TB6 label shows up only on the 8 i500 F/T SKUs.** It is consistent with their desktop vertical (TS-2) and with the Killer S1 being disabled on them (CN-5). Three "desktop" signals now cluster on these 8 SKUs, so one Use Conditions fix (TS-2) would settle all three.
- **SIO-4 (Strength / pointer): PCIe 7.0 is printed only where 4 GPU tiles need it.** PCIe 7.0 appears on X9-597HX and X9-599HKX as the "primary GPU tile interconnect". It ties to DI-2 (16K @ 1,200 needs VRV even on PCIe 7.0). The real PCIe 7.0 spec was released in 2025 (general knowledge), so a 2028 product is plausible.

## Extend openings

- **E-SIO-a.** Gen6 NVMe at 28 GB/s (the real Gen6 drive rate) instead of 24 on the 2028 laptops. That is a small, safe raise.
