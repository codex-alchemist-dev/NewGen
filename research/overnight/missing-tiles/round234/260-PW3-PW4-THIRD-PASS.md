# Round 234: PW3+PW4 third pass (charge-aware AFFINITY + bypass charging)

Item: PW3+PW4, rank 33, value 1.12, conf 0.9. Second pass: round182/189.

## Movable assumption
r182: "no shipping product does load-predicted bypass or shares a skin budget with the tiles". If a 2026 product does, PW3's novelty goes and its value drops.

## Fresh sources (G)
- Android Authority, 30 Jan 2026: OnePlus bypass charging "now works during any high-demand task", where before it "only worked in gaming mode". The phone "prefers direct juice from the wall" during demanding use. The article gives no activation rule, threshold or thermal budget.
- SamMobile, 29 Mar 2026 (optimized battery charging): ML learns the charging routine and pauses at ~80 % during long plug-ins, and thermal management "plays a role". That is a charge-timing predictor, not a load/bypass predictor.

## What it changes
- Shipping bypass has moved from app-triggered (r125) to user-toggled (r182) to **load-reactive** (OnePlus, Jan 2026). It switches on when a demanding task is running. That narrows PW3 again.
- Still not found: bypass chosen from a **load forecast**, or a skin budget split between charger heat and tiles. PW3's surviving novelty is the forecast plus the shared thermal budget (HWTD). A: absence in two articles is not proof.
- Samsung's ML charge timing shows the predictive model class ships for charge scheduling, which supports PW3's feasibility. G.
- No re-rank. Novelty narrower, feasibility firmer: conf stays 0.9.

## Rule (proposed, unchanged in substance)
PW4 = reactive bypass (OnePlus/ROG pattern) as the floor. PW3 = HWTD forecasts load ~seconds ahead and pre-switches to bypass before charger heat would push the sustained ceiling down.
