# Replaceable regulator edge tiles (14A-E)

**Status:** post-lock change, approved by Francis on a card (Dec 16, 19:46 PH), relayed by the coordinator. Logged in `docs/v2/intel/eventide/FRANCIS-DECISIONS.md`. No change to the locked B6c floorplan.

## 1. What it is

- The on-package regulators on the package edge are service-replaceable tiles. Each one sits on a demountable power interface, so it can be swapped without replacing the compute tiles.
- Compute tiles stay permanently bonded.
- Every per-island regulator has N+1 phases, so one failed phase is covered by its spares.
- A twin reference-clock PLL sits beside the primary, so a single clock failure does not stop the tile.

## 2. Power interface (demountable)

The regulator input runs at up to 2.4 V. Current at that voltage is low, so the limit is the contact count, not the current per contact.

**Working for one edge tile serving an 8 W ancillary domain (NewGen estimate):**

| Quantity | Value | Working |
|---|---|---|
| Load power | 8 W | Ancillary tile, 0.70 V |
| Regulator efficiency | 90% | Lower bound of the C2VR body text ("more than 90%") |
| Input power | 8.9 W | 8 ÷ 0.90 |
| Input current at 2.4 V | 3.7 A | 8.9 ÷ 2.4 |
| Contact drop, 0.14 mΩ average | 0.5 mV | 3.7 A × 0.14 mΩ; negligible |

**Precedent for a demountable high-current contact:** Samtec ET60 right-angle power socket (report 227578, Rev 2). Ratings are at 30 °C temperature rise with 20% derating:

- One energised contact: 70.0 A. Six power contacts: 45.0 A each.
- Contact resistance stays at 0.14 mΩ average across 500 cycles at 125% of rated current (53.8 A). Initial 0.16 mΩ, after cycling 0.14 mΩ.

The ET60 is a 2.5 mm-class power connector, not a fine-pitch socket. It shows that demountable contacts can carry these currents with stable resistance over repeated mating.

**Precedent for a socketed processor:** the LGA4677 socket has 0.94 mm pitch (TE product page). Socketed processors are demountable at very high pin counts. The TE page gives no current rating, contact resistance or cycle count for LGA, so the fine-pitch per-pin current is not sized here.

**Sizing rule (NewGen working):** each edge tile's power pin count is set so that its input current divides across the pins at a per-pin current well inside the fine-pitch rating, with spare power pins held in reserve. The exact per-pin rating is an open item (section 5).

## 3. Reliability budget

- Chip-wide target: ≤0.1% cumulative failure over 30 years, which is about 3.8 FIT chip-wide (Francis, Dec 16).
- 14A-E share: 0.8 FIT (coordinator split).
- The demountable interface adds contact wear, fretting and corrosion modes. Its share of the 0.8 FIT is not yet booked. It is covered by the swap-in-service path, so a failed interface is replaced rather than repaired.
- The regulator phases, PLL twin and interface are budgeted together inside the 0.8 FIT. Self-healing, ageing monitors feeding HWTD, and spare phases carry the rest, with no runtime cost to performance or efficiency.

## 4. Service path

1. An ageing monitor (Island Sense Mesh) flags a regulator phase or interface whose margin is falling.
2. HWTD routes its load to the spare phases.
3. The edge tile is replaced through the demountable interface. The compute tiles are not disturbed.

## 5. Open items

- Fine-pitch power-contact current rating: not published by the socket vendor in the pages read. Needs a datasheet.
- Contact fretting and corrosion over 30 years of mating cycles: no measured data read.
- Interface share of the 0.8 FIT budget: not yet quantified.
- Precedent for a field-replaceable chiplet regulator tile: a patent search turned up compression-mounted socket work (CMT) but no shipping product read. Not confirmed.
