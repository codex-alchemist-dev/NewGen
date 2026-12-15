# LPNPU: V1 fact sheet

Overnight research (not V2). This sheet holds the V1 specs exactly as V1 states them, with the source of each. It is a reference only: nothing here is chosen, and where pages disagree it points to the matching [NUMBERS-TABLE](../NUMBERS-TABLE.md) row.

**Sources:** `Intel/Eventide/Tile/LPNPU/`, hub `Intel/Eventide/index.html`. Dossier: [02-LPNPU](../dossiers/02-LPNPU.md).

## Specs on `Tile/LPNPU` (verbatim)

**Eyebrow / headline** (Tile/LPNPU): "Always-On Intelligence · LPNPU · Intel 06E" — "88 TOPS. Under One and a Half Watts."

| Field | V1 value (verbatim) |
|---|---|
| TOPS Peak | 88 |
| Peak Power | <1.4W |
| TOPS Combined | 344 |
| Idle | <0.3W |
| Always-On Inference | 01 |
| Hardware Thread Director Co-Pilot | 02 |
| System Intelligence Layer | 03 |
| Detection Range | ~3 meters |
| Wake Latency | <100ms |
| Frequency Band | WiFi 6 / 6E |
| Detection Method | Doppler Analysis |
| Power Draw | Negligible |
| Privacy Impact | Zero imaging |
| LPNPU | <1.4W |

| Inference Platform | Compute Location | Typical Power Draw | Advantage |
|---|---|---|---|
| LPNPU | Dedicated NPU (LP Island) | <1.4W | Baseline |
| LPE Cores | Low-Power Execution (Darkmont) | ~8W | 5.7× more power |
| DP Cores | Data Path (UHP Solar Eclipse) | ~22W | 15.7× more power |

## Specs on the hub (verbatim)

| Hub card | Field | V1 value |
|---|---|---|
| ALWAYS-ON | AI Throughput | 88 TOPS |
| ALWAYS-ON | Peak Power Draw | < 1.4W at full TOPS |
| ALWAYS-ON | Precision Modes | INT4, INT8, FP8, BF16 |
| ALWAYS-ON | Key Roles | Wake-on-Voice · SONAR · TD Co-Pilot |
| ALWAYS-ON | Process | Intel 06E |

## Where V1 pages tell it differently

- NUMBERS-TABLE row **"LPNPU"**.
- NUMBERS-TABLE row **"NPU combined"**.
- NUMBERS-TABLE row **"Wi-Fi"**.
- The LPNPU has no tile-catalog.js entry and no tile-sizes.js box (IMPLIED-BLOCKS).
