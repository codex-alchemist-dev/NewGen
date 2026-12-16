# Round 11: power delivery, battery and charging (all proposed)

This is research only, not V2. Francis decides every item. The numbers come from `power_model.py` / `.out`. **A** marks my assumption; **G** marks a public or V1 figure.

## V1 baseline (verbatim)

**Power delivery and control**
- Nodes: "PowerVia 2.0 backside PDN" (04A).
- Thread Director: "Frequency & voltage scale 10–100 ns · PMIC pre-programmed from predicted load" and "Full tile power-gate (FOveros 2.0) <1 µs".

**AFFINITY contexts (Thread Director page)**
- "ON ADAPTER 15W – 175W envelope".
- "IN THE DOCK Up to 2,000W … A specialized cooling + power-delivery dock feeds the package directly".
- X9 SKU: "Performance 176W Adapter … Unleashed 2000W Docked … requires a compatible power-delivery dock".
- V8 HyperBOOST: "External PSU + Cooler Required".

**Phones (Atom SKUs)**
- Battery-life figures assume "a representative 18.5Wh phone pack".
- Balanced and Performance are "On charger".
- Atom Ultra Performance "10W … Phone vapor chamber, throttles under sustained load".

**V1 grep** (all page text + 107 SKUs) found **zero hits** for: USB PD wattage or EPR, GaN, fuel gauge / state of charge, battery health or charge limit, wireless charging, reverse charging, IVR/FIVR, 48 V.

## Reference points (checked live)

- **USB PD EPR** ([Tom's Hardware](https://www.tomshardware.com/peripherals/usb/the-usb-power-delivery-pd-specification-everything-you-need-to-know-about-usb-pd)):
  - PD 3.1 added 28/36/48 V fixed and "240W when using an EPR cable".
  - AVS ranges reach 15–48 V at 5 A.
  - PD 3.2 "had no impact on any of the electrical standards".
- **Intel GaN** ([Intel newsroom, IEDM 2023](https://www.intel.com/content/www/us/en/newsroom/news/research-advancements-extend-moore-law.html)):
  - First "3D monolithic integration of silicon transistors with GaN transistors on the same 300 mm wafer".
  - "DrGaN" for power delivery. Intel's wording here is "potentially".
- **Find X9 Pro** ([OPPO spec page](https://www.oppo.com/en/smartphones/series-find-x/find-x9-pro/specs/)):
  - 7,500 mAh / 28.13 Wh.
  - 80 W SUPERVOOC, 80 W UFCS, 55 W PPS, 50 W AIRVOOC wireless.
- **Galaxy S26 Ultra** ([Samsung newsroom](https://news.samsung.com/global/samsung-unveils-galaxy-s26-series)):
  - 5,000 mAh.
  - "Super Fast Charging 3.0", up to 75 % in ~30 min with a 60 W adapter.

OPPO is already V1's Killer S1 partner ("Intel × OPPO"). So **SUPERVOOC is the natural NewGen charging lineage**, the same way Sony is for the IPU.

## Coverage and proposals

| Item | V1 coverage | Verdict | Proposed addition |
|---|---|---|---|
| **USB PD 3.2 EPR input** | "ON ADAPTER 15W – 175W"; no input standard or wattage named | **Partial** | **PW1. Dual-EPR input aggregation** across the TB6 ports. One 240 W EPR input runs X9 Performance (~221 W system: 176 W package at 90 % VR plus ~25 W platform, A), but leaves only ~19 W for charging, so V1's 70 Wh pack needs ~3.6 h (CC-equivalent; r46 fix, was 99 Wh). Two EPR inputs (480 W) give 1C charging alongside full Performance. AVS 15–48 V lets the input track the battery for bypass charging (PW4). Every laptop SKU; the dock stays the only 2 kW path. |
| **GaN charger story** | None | **Gap** | **PW2. One GaN story from wall to core.** A NewGen GaN EPR charger (240 W, or 480 W dual) plus **Intel DrGaN power stages for the on-package 48 V converter in A4**. At 2 kW that saves ~99 W of conversion loss (Si 88 % vs GaN 92 %, A), and ~9 W at 176 W. This turns A4 from "48 V in-package" into "48 V with GaN-on-Si, Intel's own 300 mm process". Xeon/dock first. |
| **Phone fast charging** | Balanced/Performance "On charger"; 18.5 Wh pack; no charge rate | **Partial** | **PW3. Charge-aware AFFINITY (SUPERVOOC lineage).** Charging heat and SoC heat share one skin budget (~5 W, from PH3). At 80 W the phone already dissipates ~4.7 W just charging (charge pump + pack I²R, A), leaving ~0.3 W for the SoC. At 30 W ~3.9 W stays available. The HWTD already predicts load, so it should allocate the skin budget between the charger and the tiles: fast-charge when idle, bypass when gaming. Phones and tablets. |
| **Bypass charging** | Not named | **Gap (small)** | **PW4. Bypass charging:** AVS/PPS powers the package directly while the battery sits idle at ~50-80 %. That avoids pack heat and cycle wear under sustained Performance on the charger. Mostly firmware plus a charger-IC path. Every battery SKU. |
| **Fuel gauge / battery health** | None | **Gap** | **PW5. Impedance-tracking fuel gauge in the PSM/LP Island domain**, with a learned state-of-health model on GNA (milliwatts) and an adaptive charge limit (e.g. hold at 80 % on a routine). It also feeds round 7's **PH5** brownout loop: I_max = (V_ocv − V_min)/R. A phone at 10 % and 0 °C is limited to ~19 W; at 50 % and 25 °C to ~80 W. A laptop at 10 % and 0 °C to ~400 W (A). Every family. |
| **Wireless / reverse charging** | None | **Not a tile** | Charger-IC and coil work (AIRVOOC/Qi2 class). Only a power-path hook is needed, the same one as PW4. Note only. |
| **Dock power** | "Dock power delivery only", 2 kW | **Covered** | Note: 2 kW at 48 V is ~42 A through the dock contacts. That is A4's domain, so no new item. |

## Short read

- **Biggest finding:** one USB-C EPR input can run the X9's 176 W Performance mode, but it can't charge the battery at the same time. PW1 (dual-EPR aggregation) fixes that with no new silicon beyond the PD controllers.
- **Best story:** PW2 ties a NewGen GaN charger to Intel's own DrGaN research, inside A4's on-package 48 V converter. That makes it one GaN chain from the wall to the core.
- **Phones:** PW3 and PW5 make charging part of AFFINITY. The skin budget is shared and the fuel gauge's impedance sets the brownout limit. Both lean on the OPPO SUPERVOOC lineage V1 already partners with.
- **Area:** PW5 is small logic in the PSM/LP Island, PW1/PW3/PW4 are mostly PD-controller and firmware work, and PW2 lives inside A4's converter. No new tile.

> **Update (round 106):** The laptop "~400 W" assumed 15 mΩ per cell including pack parts. Realistic values give ~55-120 W, pack-limited. This has no effect, because V1 X9 runs at 5.7 W or less on battery. See round106/111.
