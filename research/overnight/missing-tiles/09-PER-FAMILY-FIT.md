# Per-family fit: which candidates belong in which Eventide family

> **Correction (round 8 pre-pass):** V1 GNA already does "continuous, microwatt-class signal classification — telemetry, audio events, sensor streams" (Thread Director page) and V1 has Connected Standby (Darkmont page). A2 is re-scoped to sensor I/O, batching and fusion *feeding GNA*; it adds no new NPU. H5 DCIM is an implementation option for GNA/LPNPU, an addition, not a fix.

Research only (not V2). Every row is a **proposal for Francis**, not a decision. Evidence is the V1 SKU pages (107 pages, read from `main`), summarised per family below by script (`/tmp/v1/SKU_*.txt`).

## What the V1 SKU pages say about each family

| Family (SKU prefix) | Use (V1) | Base / turbo power | Compute tiles | E1080 | Memory | Kache Kore | NPUs | Tiles on package | Notes from the SKU pages |
|---|---|---|---|---|---|---|---|---|---|
| Atom 500 (A, 24 SKUs) | Phone / Tablet | 1-2 W / 2-3 W | 0 | 0 | LPDDR6X on-package | none | LPNPU 88 + GNA | 13 | UFS 5.0; 5G; Wi-Fi 7; no ZAM |
| Atom Ultra 500 (P, 25) | Phone / Tablet | 3-7 W / 5-12 W | 0 | 0 | LPDDR6X on-package | none | LPNPU 88 + GNA | 14-15 | UFS 5.0; P9-599HF is the 14-tile top part |
| Core 500 (C, 12) | Tablet / Laptop | 3-9 W / 5-15 W | 0 | 0 | ZAM | 0.5-3 GB | HNPU ~31 + LPNPU 88 + GNA | 14 | "V" = always-connected |
| Core i500 (I, 20) | Laptop | 14-72 W / 25-130 W | 1 | 0 (Druid only; F = none) | DDR6 / LPDDR6X (conventional) | 1-4 GB | **none** ("HNPU and LPNPU both disabled"); GNA only | 12-13 | V8 HyperBOOST, needs external PSU + cooler |
| Core Ultra 500 (U, 20) | Premium laptop | 5-24 W / 9-53 W | 1 | 0-1 | ZAM | 2-4 GB | HNPU up to 166 + LPNPU 32 + GNA | 17-18 | V8 HyperBOOST on top SKUs |
| Core Xeon 500 (X7/X9, 6) | Workstation laptop | 34-55 W / 87-176 W (2 kW docked) | 2-4 | 1-4 | ZAM 2 TB + DDR6 1 TB | 3-4 GB | HNPU 256 + LPNPU 88 + GNA | 19-24 | QAT/DSA/IAA/DLB, TDX, SGX, UPI 24 GT/s ×4 (1S-8S) |

Every family carries, on its SKU pages: LP Island, Thread Director, IPU, BionzXR, Killer S1, PSM (AMT/vPro, TME-MK, Boot Guard), 5G, Wi-Fi 7, Thunderbolt.

## Fit matrix

● ship in the family · ◐ cut-down or top SKUs only · ○ leave out. Counts follow file 05 ("scalability through cores").

| # | Candidate | Atom | Atom Ultra | Core 500 | Core i500 | Core Ultra | Xeon 500 | Why (SKU evidence) |
|---|---|---|---|---|---|---|---|---|
| A4 | On-package power delivery | ◐ LP bank | ◐ LP bank | ◐ | ● | ● | ● + 48 V dock stage | Current scales with turbo: 3 W ≈ 4 A, 130 W ≈ 160 A, 176 W ≈ 220 A, 2 kW ≈ 2,400 A. Only the 25 W+ families need the full layer. |
| B1 | Memory tagging (tags in ECC bits) | ● | ● | ● | ● | ● | ● | Every family lists inline ECC, which is where the tags live (zero capacity cost). |
| C1 | LLM context engine | ◐ slim slice on LPDDR6X | ◐ | ● 1 slice | ◐ GPU-side only | ● 2 | ● 4-8 | Needs Kache Kore tiers for full value; Atom has no Kache; i500 has no NPU. |
| C2 | PQC engine | ● | ● | ● | ● | ● | ● + bulk lanes | PSM is on every SKU; Xeon adds TDX/SGX traffic that wants bulk PQC lanes. |
| A2 | Sensor hub + micro-NPU | ● (dual) | ● | ● | ◐ | ● | ◐ | Phones and "V" always-connected parts gain most (LPE wake for sensors costs 18-36 % of the 0.05 W Supersaver budget vs ~1 % for a hub; file deep/ATOM-PHONE-GAP.md). |
| A1 | Home tile for QAT/DSA/IAA/DLB | ○ | ○ | ○ | ○ | ◐ DSA + crypto only | ● 1 complex (X7), 2 (X9) | V1 lists these engines on X7/X9 SKU pages only. |
| A3 | Silicon lifecycle monitor | ● per cluster | ● per cluster | ● | ● per core | ● per core | ● per core (376 cores on X9) | Every family; most valuable where V8 HyperBOOST runs (I, U, X) to pick the healthiest octet. |
| C3 | Photonic external I/O | ○ | ○ | ○ | ○ | ◐ dock SKUs | ● 1-2 | Only Xeon lists UPI (4 links, 1S-8S); C3 is that at photonic bandwidth. |
| A7 | XR vision unit | ◐ | ● | ◐ | ○ | ● | ● | Atom Ultra / Core Ultra / Xeon already list VRV1/VRV2 codec transport; i500 has no NPU and no E1080. |
| C5 | ZAM logic-layer PIM | ○ | ○ | ◐ | ○ | ● | ● | Only families with ZAM (C, U, X). Atom and i500 use LPDDR6X / DDR6. |
| C6 | GNSS triple-band + NB-NTN | ● | ● | ● | ○ | ◐ | ◐ | Phone and tablet families; laptops only where the 5G option is fitted. |
| B3 | NAND controller + per-file keys | ○ (UFS 5.0 already) | ○ | ◐ keys only | ● | ● | ● | Atom families already have UFS 5.0 in V1, so only the per-file key part applies there. |
| C7 | MRAM state retention | ● | ● | ● | ◐ | ● | ◐ | Value is in idle power: Atom Supersaver 0.05 W, X9 0.5 W. |
| B4 | UWB + Thread + NFC | ● | ● | ● | ◐ | ● | ◐ | Phone-class radios; Killer S1 is on every SKU, so the host exists everywhere. |
| C8 | CGRA fabric tile | ○ | ○ | ○ | ○ | ◐ top SKUs | ● 1-4 | Needs a new tile (27.5 mm²): only fits Xeon's slack (fit study). |
| C9 | Wi-Fi 8 readiness | ● | ● | ● | ● | ● | ● | Killer S1 on every SKU; V1 lists Wi-Fi 7. |
| C10 | Neuromorphic event vision | ● | ● | ● | ○ | ◐ | ◐ | Always-on camera wake: phones and V parts; needs LPNPU (absent on i500). |
| A8 | High-speed Ethernet / RDMA | ○ | ○ | ○ | ◐ | ◐ | ● | Workstation and multi-socket only. |
| A5 | DLB inside HWTD | ◐ | ◐ | ◐ | ◐ | ◐ | ● | V1 lists DLB on Xeon only; folding it into the HWTD (0.5 mm²) would let every family have it. Francis's call. |
| C4 | CXL home agent | ○ | ○ | ○ | ◐ | ◐ | ● | Memory expansion beyond 3 TB; Xeon first. |
| A9 | Camera privacy engine | ● | ● | ● | ● | ● | ● | IPU is on every SKU. |
| B5 | iSIM | ● | ● | ● | ◐ | ◐ | ◐ | Every family lists 5G; laptops only where the modem is fitted. |
| B6 | Haptic waveform engine | ● | ● | ● | ◐ | ◐ | ◐ | Phones and tablets first. |
| B9 | AMT over 5G | ● | ● | ● | ● | ● | ● | AMT/vPro and 5G both on every family; wiring and firmware only. |
| C11 | Contactless health sensing | ● | ● | ● | ○ | ● | ● | Models on LPNPU, which i500 disables. |
| C13 | Photonic compute (moonshot) | ○ | ○ | ○ | ○ | ○ | ◐ research | Not sized. |

## Patterns worth flagging to Francis
1. **Core i500 is the odd family.** It has no NPU, no ZAM and no E1080, so 6 candidates are ○ there (C5, C10, C11, A7, C6, A1). If Francis wants i500 to get C1 or A7, it would ride on Druid or the Compute tile instead.
2. **Phones gain the most per mm².** Atom and Atom Ultra get 18 ● with almost no area, because most of their rows fold into existing tiles (LP Island, Killer S1, PSM, IPU).
3. **Only Xeon needs new tiles.** C3, C8 and A1 are the only candidates that need their own silicon, and all three are Xeon-first. The fit study (fit/FIT-STUDY.md) shows they fit in X9's B6c slack.
4. **A4 is the only candidate whose size depends on the family.** It is a thin LP-only bank on 1-15 W parts and a full layer under every tile on 25 W+ parts.
