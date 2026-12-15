# Category D (extra): platform glue that a laptop still needs outside Eventide

Not in the coordinator's three categories, but found while reading V1: chips that sit next to every laptop/phone processor today and that V1 never mentions. Folding them in fits "Eventide collapses six specialized silicon eras into a single, vertically integrated package" (V1 hub). Same G/S conventions. Ranked after the main list (27+), except D1 which I'd put around 16.

## D1. Integrated Embedded Controller (EC)
**What:** the small always-on microcontroller that runs fans, battery charging policy, keyboard matrix, lid switch, power button, thermal sensors and LEDs.
**Precedent (G):** every Intel/AMD laptop uses a separate EC chip (ITE, Nuvoton, Microchip MEC). Apple Silicon moved the SMC's job onto a coprocessor inside the M-series SoC, removing the chip.
**Why:** AFFINITY is "enforced in silicon" with "wake vetoes" and "envelope caps", but fans, charger and battery state live on an external EC that the HWTD can only reach over a slow bus. Integrating them lets the HWTD see battery current and fan headroom directly and makes Supersaver's 0.5 W floor easier to hold (no separate EC idle draw; exact EC draw varies by board, unverified).
**Fit:** a micro-core in the A2 sensor hub or in PSM (14A-E), <0.5 mm² plus GPIO/ADC pins. Touches HWTD, PSM PUNIT, A2, A4. Laptops only (phones use a PMIC + hub).

## D2. Battery charger + fuel gauge front end
**What:** charge-path control and coulomb counting.
**Precedent (G):** Lunar Lake put PMICs on the package; phones pair the SoC with a companion PMIC/charger; USB-PD controllers handle negotiation.
**Why:** AFFINITY profiles switch on "battery, power adapter, or docked". Knowing exact battery current and state of charge in hardware gives the HWTD a true power budget instead of an estimate. The high-current charger FETs stay off-package; only sensing and control move in.
**Fit:** analog front end on 14A-E next to D1/A4 control, ~0.5-1 mm². Low priority.

## D3. Trace and debug hub
**What:** a hardware trace aggregator for all tiles (Intel Trace Hub precedent, G).
**Why:** with 5 core classes, 3 GPUs, 2 NPUs and a hardware scheduler making sub-100 ns decisions, developers and the AFFINITY tuning tools need hardware trace of HWTD decisions. Ties to A3 telemetry.
**Fit:** in the HWTD or PSM tile, ~0.5-1 mm². Low priority, but cheap.
