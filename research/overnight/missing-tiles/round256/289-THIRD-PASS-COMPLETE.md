# Round 256: third pass complete (all 59 items)

Research only. Not V2. Everything is **proposed**; Francis decides. Third pass ran r205-r255: one movable assumption + one fresh source per item. Top 10 unchanged throughout.

## Re-ranks (2)
- **D1** (r220): conf 0.75 -> 0.8, rank 16 -> 14. Intel IIDT 2.0 + BOE per-region refresh.
- **PH1** (r241): conf 0.8 -> 0.7, stays rank 40. Measured 5G module sleep 22-35 mW vs assumed 6 mW.

## New proposed rules, ranks 11-59 (one line each)
- G1: offline SKUs only for L6 (Galileo HAS also over Internet). A2: one signed firmware + HID-sensor interface (Intel ISH). A9: PSM indicator plane blended last. D1: per-region refresh policy. TH4: dock fans first. P1: in-package ZAM narrows the interposer-attack exposure. AUD2: +3-6 dB stays A. CAM3-4: no S-Log on Xperia 1 VIII. PH1-Z: ZAM periphery sleep rail on the 06E base die. ST3: hibernate sooner below 10 %. P2: PSM-owned LPNPU match returns a signed result. PH2: no public training-ms figure. PH3+TH3: 43 °C design target, 48 °C compliance limit. ST1b: exposed as Druid's GPU path. D4: scale RGB and MCY zones equally (Puretone). B5: say eSIM today. R1: batch window follows the modem-reported inactivity timer. C1: lossy eviction opt-in, off for retrieval-heavy contexts. XB4: Hexa RAW as 6-colour CFA mosaic DNG (plane cap 4). PW3+PW4: forecast-driven bypass + shared skin budget is the novelty left. B6=AUD3: haptic WASAPI endpoint. P3: HWTD quota = whole NPU columns, time-share inside. H1: unchanged; HBM4 pJ/bit still unpublished. R1-R7: R8 row-hammer = ~0-runtime base-die counters. PW1: dock-side, ROG Flux lineage. B4: U1 4ab-ready to D04, ship 4z + FiRa. PH1: Wi-Fi/LP tier ~10.5 mW vs cellular tier ~25-40 mW. R2: park to EMLSR first (<=256+256 µs). DSP3: lineage = Sony per-primary RGB drive. CAM1: 3 C-PHY trios cover 55 Gbps. A5: HWTD messages end in director cores; xUI-style replies. A7: reach = tethered CRT-VR from Eventide devices. CAM5: ship quantised/restructured; power estimate optimistic. C7: HZO >10^10 meets 30-year life. H2: stays gated on the JESD. A4+PW2: narrowed to the 48 V input stage. XB2: AV2 spec final, no encoder; Q11 lean iDP + VDC-M. P4: certify partners at 16 GT/s. DSP1: display trio in standard C-PHY mode. ST2: ST2b is an Intel/Windows driver option. A1: two complexes on the Xeon I/O tile.

## Overlaps with Francis decisions logged during the night (read-only FRANCIS-DECISIONS.md)
These items now partly sit on kept decisions. Each becomes an extension of the kept item, not a separate proposal:
1. **A4+PW2** (r250): kept per-island regulators (<=2.4 V input) + replaceable regulator tiles. A4 = the 48 V input stage only.
2. **R1-R7 RAS**: kept "ECC and scrub on IGZO, ZAM and SRAM; upset counters to HWTD" covers R3 (patrol scrub) and R7 (Kache ECC). Kept "DICE-style hardened latches only at HWTD director state" **answers the R5 lockstep HWTD root question**: hardened latches, not a lockstep twin. R5 should be withdrawn in favour of the kept rule.
3. **A3+MF1** (rank 9): kept "ageing monitors feeding HWTD" and "idle self-healing" cover the monitor half. A3's remaining part is the agent/filter policy.
4. **TH1=T4, TH2** (ranks 2 and 5): kept Island Sense Mesh + HWTD thermal control (Tj <= 105 °C) and Francis's "sensors everywhere". TH1/TH2 become the thermal uses of that mesh (virtual hotspot, online R_th).
5. **PH1-Z** (rank 20): kept "ZAM long-retention 06E-M cells + active power-down states" covers the retention half. PH1-Z's remaining part is the sleep rail.
6. **PH3+TH3** (rank 24): kept operating range (-55 to 125 °C external, Tj <= 105 °C). Skin targets are separate and stand.
7. **C7** (rank 48): kept NV flops on 06E (known before); extension to 04A/14A-E stands.
8. **P1/P2** (ranks 16, 22): kept "zero-cost security only; anything needing area awaits Francis". Both need area, so both are Francis questions, as already listed.

## Open Francis questions (unchanged list plus two)
Morning-brief questions stand. New: (a) withdraw R5 lockstep in favour of the kept DICE latches? (b) A1 home on the Xeon I/O tile or a separate 06E Data Engine?
