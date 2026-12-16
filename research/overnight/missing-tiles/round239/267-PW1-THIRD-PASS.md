# Round 239: PW1 third pass (dual-EPR input aggregation)

Item: PW1, rank 38, value 1.00, conf 0.8. Second pass: round187/196.

## Movable assumption
r187: no shipping laptop combines two power inputs at once, so PW1 is best framed as dock-side dual-port aggregation. A 2026 product that already bonds two inputs, or a dock that already budgets power per port, would move the framing.

## Fresh sources (G)
- Engadget, "The upside of a laptop having two charging ports" (31 Aug 2026): dual ports are about side choice and peripherals. It names MacBook, XPS, ThinkPad X1, Zenbook, Zephyrus G14/G16. **No aggregation is mentioned.**
- Notebookcheck, ASUS ROG Flux dock (announced 24 Aug 2026): "up to 260 W of continuous total power", "Priority Mode can deliver up to 140 W to the main device", "Dual Laptop Mode can charge two laptops at up to 100 W each". The dock runs a **shared power budget allocated per port**. It does not bond two ports into one laptop.

## What it changes
- Still no shipping two-input aggregation (late 2026). r187 stands.
- ROG Flux is ASUS/ROG lineage (a NewGen member) for the dock half: a dock with one power budget and per-port priority modes. PW1 extends that: the Eventide dock's Priority Mode routes two EPR feeds into one laptop. Product line: "based on ROG Flux power allocation".
- Reliability rule check (Francis, 16 Dec): the two sink paths are a capacity feature, not a redundancy twin, and cost only an ideal-diode OR stage in the PMIC (no compute area, no runtime cost). Compliant. A.
- No re-rank. Conf stays 0.8.
