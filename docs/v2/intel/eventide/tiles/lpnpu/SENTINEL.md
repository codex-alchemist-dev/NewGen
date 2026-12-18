REJECTED (Francis, Dec 18): every V2 proposal here is rejected, and V1 stands on every point. See `v2/V1-AUDIT.md`.

# LPNPU Sentinel: pushing the always-on floor from 5 mW toward 50 µW

Status: PROPOSED, docs only. Asked for by the coordinator from the hub idle ledger (`families/IDLE-LEDGER.md`, PR 561), where the Sentinel's <5 mW is one of the largest idle items left. V1's role is kept: the LPNPU is still "Eventide's intelligence layer that never sleeps". An always-on part of it is powered at every moment; only the work it does between events is duty-cycled.

## 1. What changes

1. **Event-driven wake.** The Sentinel stops polling for sound. GNA 5.0 (14A-E, which owns the microphone ADCs per the 14A-E roster) raises an event line on voice activity or a wake-word hit. SONAR and HWTD raise their own events. The Sentinel sleeps between events.
2. **Small always-on wake domain.** An event latch, a 32 kHz timer and the HWTD event inputs stay powered. Assumed about **20 µW** (not in the 06E docs; to be sized).
3. **Heartbeat at 10 Hz, 10 µs each.** The system-intelligence heartbeat runs 10 µs of work ten times a second on a roughly 1 TOPS Sentinel core at the 06E 0.2 V floor. At 318 TOPS/W (ROUND3-REVIEW §4) that core draws about 3 mW while active, so **about 0.3 µW average** at a 1-in-10,000 duty.
4. **Retain only the Sentinel's 0.5 MB.** The four main cores' 7.5 MB of SRAM is powered off when they are gated and reloaded on wake. Sentinel state that must survive a full power-down goes to the approved Vault Ferro non-volatile flops (06E TECH-PROPOSALS entry 1), written at sleep.
5. **All work at the 0.2 V floor**, using the 06E Ioff of 0.77 pA/µm at 25 °C (ELECTRICAL.md §3).

## 2. Budget

| Item | 25 °C | 85 °C | Basis |
|---|---|---|---|
| Always-on wake domain | 20 µW | 20 µW | assumed |
| 0.5 MB SRAM retention at 0.2 V | 0.2 µW | 19 µW | 06E Ioff; 0.3 µm leaking width per bit assumed (ROUND3 §1) |
| Heartbeat, 10 Hz × 10 µs | 0.3 µW | 0.3 µW | §1 item 3 |
| SONAR Doppler compute, 1 Hz scan | 0.3 µW | 0.3 µW | under 1 GOP/s for 100 ms per scan |
| Gated Sentinel and main-core logic | about 1 µW | about 20 µW | assumed, leakage through power switches |
| **Total** | **about 22 µW** | **about 60 µW** | |

- Proposed: **≤50 µW typical, ≤0.1 mW hot.** That is 100× below the ledger's 5 mW and 10× under the asked-for 1 mW.
- The wake domain dominates. Its 20 µW is the number to size next.
- If Francis keeps wake-on-voice on the LPNPU (open question), the Sentinel adds a 1M-parameter keyword model: about 0.6 µW of compute plus 1 MB more retention (0.4 µW at 25 °C, 38 µW hot). The total stays under 0.1 mW. GNA still supplies the audio and the voice-activity event.

## 3. Wake latency

| Path | Latency | Basis |
|---|---|---|
| GNA voice event, SONAR event or HWTD request to a running Sentinel | **under 1 µs** | event line under 1 µs; 06E power ungating under 1 ns (the V1 LPE figure on the same node); state is retained |
| Heartbeat timer to a running Sentinel | under 1 µs | same |
| Sentinel to all four main cores at 88 TOPS | **under 100 µs** | ungate in ns; reload 7.5 MB at an assumed 0.1 TB/s from ZAM is 75 µs. ZAM self-refresh exit time is not stated in the ZAM docs and adds to this |
| End of keyword to awake LPE cluster | about 20 ms | set by the keyword decision, unchanged (ROUND3 §2) |

V1's main-core wake figure in the ledger is under 100 ms, so the full LPNPU is ready about 1,000× inside it.

## 4. Flag for the ledger

The ledger books SONAR at "<10 mW LPNPU inference". The Doppler compute is about 0.3 µW at a 1 Hz scan (5 µW even at a continuous 1 GOP/s). The LPNPU share of SONAR can come down to the µW range; the S1 radio front end is the real SONAR cost.

## 5. Open
- Size of the always-on wake domain (20 µW assumed).
- ZAM self-refresh exit time, for the main-core reload.
- Retention above 85 °C needs the measurement the 06E docs already list as a gate.
