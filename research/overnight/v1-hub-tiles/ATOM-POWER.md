# Atom and Atom Ultra: V1 tile power vs V1's own Atom TDPs and real phones (reference only)

This is overnight research, not V2. It sets the power figures V1 gives on the tile pages, which are written for the whole Eventide line, against the TDPs V1 gives Atom SKUs and against real phone power. Nothing here is a decision.

## V1 Atom envelopes
Source: the sibling `sku-matrix.csv`, which is byte-identical to the SKU pages.

| Family | Efficiency | Balanced | Performance |
|---|---|---|---|
| Atom 500 (24 SKUs) | 0.3 W | 1–2 W | **2–3 W** |
| Atom Ultra 500 (25 SKUs) | 0.3 W | 3–7 W | **5–12 W** (12 W on the P9 DX parts) |

## Real phones (web-checked where linked)
- **Peak with a fan:** Snapdragon 8 Elite Gen 5 in a REDMAGIC 11 Pro peaked at **24.1 W** (corrected from a doubled 48.3 W readout; [Wccftech](https://wccftech.com/snapdragon-8-elite-gen-5-aaa-pc-games-emulation-at-massive-power-draw/amp/)).
- **Sustained without extreme cooling:** a realme GT8 Pro throttled to **<30% of peak** to hold a 44.1 °C surface ([AndroidHeadlines, citing Android Authority](https://www.androidheadlines.com/2025/11/qualcomm-snapdragon-8-elite-gen-5-thermal-throttling-heat-hot-tests.html)). No watt figure is given there. The usual few-watt sustained envelope for a fanless flagship phone is engineering practice, *not sourced tonight*.

So V1's Atom 2–3 W and Atom Ultra 5–12 W sit inside real phone envelopes. **The envelopes are fine. The question is whether V1's per-tile figures fit inside them.**

## V1 tile figures vs Atom envelopes

| V1 tile figure (page) | W | vs Atom eff 0.3 W | vs Atom perf 2–3 W | vs Atom Ultra perf 5–12 W |
|---|---|---|---|---|
| Thread Director "~2–3 W typical" (TD page) | 2–3 | 7–10× | **= the whole envelope** | 17–60% |
| Druid floor "3W" (hub; "no shutdown") | 3 | 10× | **≥ the whole envelope** | 25–60% |
| Druid D310 TDP "1W – 8W" | 1–8 | 3–27× | up to 2.7–4× | up to 67–160% |
| IPU active "8.5 W" | 8.5 | 28× | **2.8–4.3×** | 71–170% |
| LPNPU peak "<1.4 W" | 1.4 | 4.7× | 47–70% | 12–28% |
| LPNPU idle "<0.3W" | 0.3 | **= the whole envelope** | 10–15% | 3–6% |
| IPU standby "0.3 W" | 0.3 | **= the whole envelope** | 10–15% | 3–6% |
| Always-on floor without TD/Druid (POWER-BUDGET) | ≈0.84 | 2.8× | 28–42% | 7–17% |

## Findings (reference only)
1. **On Atom, V1's Thread Director alone (2–3 W typical) equals the whole 2–3 W Performance envelope.** Druid's 3 W floor exceeds it, and the IPU's 8.5 W active is 3–4× it. The tile pages are written at laptop scale, and the Atom SKU pages never re-state them at phone scale.
2. **Atom's 0.3 W Efficiency profile is used up by LPNPU idle or IPU standby alone.** It falls 0.54 W short (0.84 vs 0.3) of V1's own always-on floor. This is the same tension as the 0.8 W Supersaver finding in [POWER-BUDGET](POWER-BUDGET.md), but tighter.
3. **Atom Ultra's 5–12 W leaves room** for TD + Druid floor (5–6 W) only at its upper end. On the 5 W parts, TD + Druid floor is the whole budget.
4. **Taken with [PACKAGE-BY-FAMILY](PACKAGE-BY-FAMILY.md)** (Atom silicon 3–5× a phone SoC), this points to one gap: V1 says Atom carries the same blocks "rescaled for a phone chassis", but gives no rescaled numbers, either areas or watts. The conditions under which V1's Atom figures close are listed below. No decisions.

## What would have to be true (conditions, not proposals)
- The HWTD on Atom runs as a single director core in the mW class. Francis's director-core model, where Atom = 1 core, already points this way.
- Druid is power-cut in Efficiency on Atom, as the TD page wording says, rather than held at the hub's 3 W floor.
- The IPU on Atom has a phone-class active figure, roughly 1–2 W like a real phone ISP. That figure is not sourced tonight.
- LPNPU and IPU standby on Atom are in the tens of mW.
