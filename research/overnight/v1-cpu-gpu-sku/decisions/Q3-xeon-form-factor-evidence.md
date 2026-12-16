# TOP-10 #3 · Is Core Xeon a mobile chip, a socketed workstation/server chip, or both? Evidence brief

Research only (V1 analysis, not V2). No ruling. Sources: `Family/CoreXeon500/`, overview AFFINITY block, the 6 X SKU pages (rows from the SKU model). Related: Q31, M18, TS-4, and the Xeon-only datacenter tech list (QAT/DSA/IAA/DLB/TDX/RDT/UPI, see the coordinator note eventide-v1-sku-tech).

## 1. What V1 says, verbatim

**Mobile side**
- Family page: "No compromise. Mobile supercomputer." and "No-compromise. Mobile supercomputer, OEM/SI workstation channel."
- Family page: "2000W Unleashed, docked"; "Full AFFINITY™ + vPro + Pluton, up to 2,000W docked".
- Overview: "Even the monstrous Core™ Xeon® 9 can AFFINITY down to 0.5–5W — then wake up in its dock as a 2,000W machine." Battery context "0.5W – 45W", adapter "15W – 175W".
- All 6 X SKU pages: "Vertical Segment: Mobile (HX …/HK …/HKX …)".
- X9-599HKX power table: Performance 176 W "Active laptop cooling, fans audible"; Unleashed 2,000 W "Docked · Dock-fed ceiling with liquid-assisted cooling".

**Socketed / server side** (all 6 X SKU pages, identical)
- "Sockets Supported: FCLGA-Eventide-X (workstation/server)"; "Package Carrier: FCLGA".
- "Scalability: 1S / 2S / 4S / 8S"; "Max CPU Configuration: 1S / 2S / 4S / 8S".
- "Intel® UPI Speed: 24 GT/s"; "Max # of UPI Links: 4".
- "Thermal Solution Specification: Datacenter liquid / air, OEM-specified".
- Xeon-only accelerators on the SKU pages (QAT, DSA, IAA, DLB, TDX, RDT).

Every other family (101 SKUs) is "BGA (integrated, non-socketed)", FCBGA, no Scalability row.

## 2. How the two sides fit together today

| Topic | Mobile reading | Server reading |
|---|---|---|
| Package | 58.5 × 51 mm, laptop board | FCLGA in a socket |
| Cooling | laptop fans; dock for 2 kW | "Datacenter liquid / air" |
| Power | 0.5 W battery → 176 W adapter → 2 kW dock | rack power, no battery |
| Scale-out | one chip per laptop | 1S–8S over 4 UPI links |
| Channel | "OEM/SI workstation channel" | (fits both) |

Nothing in V1 says the same SKU is sold both ways; nothing says it isn't.

## 3. Readings V1 supports

1. **Mobile-first, workstation-capable** (Backed with a reading). The family page's own tagline pairs "Mobile supercomputer" with "OEM/SI workstation channel". The socket rows could describe a workstation variant of the same silicon.
2. **One silicon, two carriers** (Extend). Intel has sold mobile Xeons (BGA, laptop workstations) and socketed Xeons under one brand, as separate SKUs. V1's six X SKUs could split into BGA mobile parts and FCLGA workstation/server parts, or each code could have both carriers.
3. **Socketed laptop** (Extend). Desktop-replacement laptops with socketed desktop CPUs exist, so FCLGA in a laptop has precedent. Multi-socket (2S–8S) in a laptop has none.

## 4. Points that need a call

- **Is multi-socket real?** 1S–8S and 4 UPI links only make sense in a workstation or server board. If Xeon is laptop-only, they go; if a server variant exists, it needs its own power/cooling story (no battery, no dock).
- **Datacenter thermal row vs dock.** The X9 SKU page says both "Datacenter liquid / air" and "Dock-fed … liquid-assisted cooling". (TS-4.)
- **Datacenter accelerators.** QAT/DSA/IAA/DLB/TDX/RDT are server features. In a laptop they read as workstation/security extras; in a server they are expected.
- **Package size.** V1 gives one size (58.5 × 51 mm) for both readings.

## 5. Ways to settle it (options, not a ruling)

| Option | What it means |
|---|---|
| **A. Mobile only** | X = laptop + dock. BGA, 1S; UPI and 2S–8S rows go; thermal row becomes the dock. Matches the family tagline and AFFINITY. |
| **B. Both, as separate SKUs** | Keep the 6 mobile X SKUs (BGA) and add FCLGA workstation/server variants with 1S–8S, UPI and datacenter cooling. Matches "OEM/SI workstation channel" and the socket rows. |
| **C. Both, same SKU** | Each X code ships in BGA (laptop) and FCLGA (workstation) carriers; multi-socket only on FCLGA. Fewest new codes. |
| **D. Workstation only** | X becomes socketed; "Mobile" vertical segment and battery claims go. Conflicts with the family tagline and the AFFINITY battery story. |

## 6. Related

- power/tdp-vs-chassis.md (TS-2 desktop F/T SKUs, TS-4 thermal text), INCONSISTENCIES.md M18, DK-3 (Elementalist page "2,000 W workstation").
