# Inversa

The 06E transistor. A gate-all-around nanosheet with a ferroelectric gate stack.

## How it works

A ferroelectric layer of hafnium zirconium oxide sits in the gate stack, in series with the gate oxide. As the gate voltage changes, the ferroelectric polarization leans around the matched point and never fully reverses. In this matched negative-capacitance mode it provides a negative capacitance. That amplifies the voltage seen by the channel, so the transistor switches more steeply than a standard MOSFET, below the 60 mV per decade limit.

The result is full switching of the transistor at a low supply voltage, with the drive current the processor needs for IPC.

## Why it matters for 06E

- **Efficiency.** Switching energy follows the square of the supply voltage. An Inversa is designed to reach full swing at 0.2 V, the node's voltage floor (Francis, Dec 16; see DEC16.md). The earlier 0.3 to 0.4 V figure is superseded, and the 0.2 V gain still needs measuring (LOW-VOLTAGE-0.2V.md).
- **IPC.** At low voltage, each cycle holds more logic. The short pipeline and single-cycle wakeup-select in the 06E core rely on that.
- **Leakage.** The gate stack keeps the off-state current in the ultra-low-leakage family.

## Based on

- Negative-capacitance theory, Salahuddin and Datta (2008).
- HZO ferroelectrics in production FeRAM and FeFET.
- Negative-capacitance FinFET and nanosheet demonstrations with sub-60 mV per decade swing.

## Process

The ferroelectric layer is deposited in the gate stack of the GAA nanosheet, with the PowerDirect backside power network underneath, and is matched to the oxide capacitance across temperature and process spread. Endurance is set for the switching rate of logic.
