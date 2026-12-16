# Round 258: kept-decision reconciliation, ranks 6-10

Research only. Not V2. Proposed; Francis decides. Read-only grep of origin/v2-docs.

| Rank | Item | Kept decision it touches | Covered by kept (strip) | Remains new | Score |
|---|---|---|---|---|---|
| 6 | ST4+ST5(+B3) inline storage crypto + crypto-erase | V1 Key Locker (EVENTIDE-INVENTORY); kept "security additions, zero-cost only; area awaits Francis" (Dec 16 20:07 PH) | Key handles (V1 Key Locker) | The inline AES-XTS engine in the I/O-tile NVMe path and one-command crypto-erase. It costs area, so under the kept security rule it is a **Francis question**, not a zero-cost add. | unchanged |
| 7 | DBG1 cross-tile trace hub, global timestamp | Elementalist api-feature-audit (approved with Elementalist, Dec 16 02:31 PH): "hardware stamps input, submit, each GPU stage, handoff and scan-out" | GPU-side latency stamps | The **chip-wide** time base on the FOveros 2.0 fabric (locked; DBG1 adds no fabric change, it only distributes a counter) so CPU, NPU, Klangkerne, display and GPU stamps share one epoch, plus the Jank Ledger trigger and selective capture | unchanged |
| 8 | XB6 Killer S1 <-> Klangkerne direct audio + head pose | Kept floorplan: 2 Killer S1 + Klangkerne on 14A-E (floorplan-x9.md) | Placement only | The direct S1->Klangkerne path itself | unchanged |
| 9 | A3+MF1 lifecycle agents + in-field scan/KAT | Kept "ageing monitors feeding HWTD, idle self-healing, fencing only on real failure, no runtime cost" (Dec 16 19:46 PH, 30-year rule) | The ageing **monitors** and the idle self-healing | The agent policy layer (who reads the monitors, when to fence, error-filter management, r213) and in-field scan / NPU known-answer tests **scheduled in idle** (the kept no-runtime-cost rule requires idle-only). | unchanged; text re-worded as "policy and test layer on the kept monitors" |
| 10 | PW5+PH5 impedance fuel gauge + brownout current limit | Kept per-island regulators + N+1 phases (Dec 16 19:33 / 19:46 PH) | None directly | Fuel gauge and brownout policy. New link: the kept per-island regulators are the natural **fast current-limit actuator** for brownout (µs-scale), so PH5 needs no new power stage. | unchanged |

## Result
No re-scores. Two items gain a cleaner story by riding kept blocks (A3 on the kept ageing monitors; PW5 brownout on the kept regulators). ST4+ST5 moves into the "costs area -> Francis" bucket under the kept security rule. DBG1 extends the kept GPU latency stamps chip-wide. Top 10 unchanged.
