REJECTED (Francis, Dec 18): every V2 proposal here is rejected, and V1 stands on every point. See `v2/V1-AUDIT.md`.

# LPNPU round 8: the always-on assistant, in milliwatts

Status: PROPOSED, docs only. Requested by the coordinator in round 8. Nothing here is decided.

**Superseded figures (round 11).** The LPNPU Kache port is now proposed at 0.5 TB/s. Here it was assumed at 0.1 TB/s. Burst speeds in §5 rise about 5× (1B about 685 tok/s without speculation). Energy per token and mW figures do not change, because they are set by bits read, not by the rate.

**V1 flag (for Francis).** V1 gives the LPNPU three roles: "Always-On Inference" (keyword, SONAR), "Hardware Thread Director Co-Pilot" and "System Intelligence Layer". A conversational assistant is not one of them. This would be a **fifth proposed role**. The fourth is the LPNPU draft model in `../hnpu/ROUND3-REVIEW.md` §5. V1's identity line is kept: "Eventide's intelligence layer that never sleeps."

## 1. What it is

A small language model that lives on the LPNPU and answers by voice or text while the CPU, GPU and HNPU stay asleep. The Sentinel wakes it. HWTD hands longer or harder requests to the HNPU.

Escalation ladder (extends GNA round 2's Level 0):

| Level | Engine | Job | Power while working |
|---|---|---|---|
| 0 | GNA 5.0 (14A-E) | Mic ADCs, voice-activity event, noise suppression | inside GNA's <1 mW idle (V1) |
| 0.5 | LPNPU Sentinel | Wake word or event, decides whether to wake the assistant | ~22 µW typical (`SENTINEL.md`) |
| 1 | **LPNPU assistant** | Speech-to-text, 1B-class answer, text-to-speech, device actions | **~3 mW while talking (1B)** |
| 2 | HNPU (04A) | 8B or 70B answers, long context, fast text | watts, for seconds |

## 2. Basis and assumptions

- Models are real open models, used here only to size the engine:
  - Qwen3 0.6B: 28 layers, 8 KV heads × 128.
  - Llama 3.2 1B: 1.24B parameters, 16 layers, 8 KV heads × 64.
  - Llama 3.2 3B: 3.21B parameters, 28 layers, 8 KV heads × 128.
- Weights are W4A8 at 0.5625 bytes per parameter with scales: Qwen3 0.6B 0.34 GB, Llama 3.2 1B 0.70 GB, Llama 3.2 3B 1.81 GB. The W4A8 reading follows `../hnpu/ROUND7-70B-TTFT.md` §0.
- KV cache is FP8 at a 2k context: 34 MB (1B) or 117 MB (0.6B and 3B).
- **Weights do not fit in tile SRAM.** The 8 MB holds activations, the draft tree and hot KV. Weights stream from an HWTD-pinned Kache Kore slice, with ZAM as the fallback.
- Memory energy per bit:
  - Kache: 0.4 pJ/bit (coordinator's planning figure, `caches/kache-kore/ACTIVE.md`). The Kache thread's IGZO-tier figure is 0.13–0.36 pJ/bit (round 4, PR 615, not merged).
  - ZAM: 0.57 pJ/bit rated, 1.2 pJ/bit decided.
- Compute is at the 06E 0.25 V point: 47 TOPS at 204 TOPS/W (`../hnpu/ROUND3-REVIEW.md` §4). The precision of V1's 88 TOPS is not stated; INT8 is assumed.
- Self-speculation:
  - EAGLE-style head at about 8% of target bytes per draft token, 3 draft steps, 8-token verify tree.
  - τ = 3.5 is **assumed**. That is below the 8B figure (τ 6.23, EAGLE-3 paper), because small targets accept less. It needs measuring.
- "Talking pace" is 3.3 tokens/s, about 150 words a minute of speech.
- The script was run inline; the figures follow.

## 3. Energy per token and power while talking

mJ per output token; mW at 3.3 tok/s.

| Model | Weights home | No speculation | τ 3.5 |
|---|---|---|---|
| Qwen3 0.6B | Kache 0.4 pJ/bit | 1.46 mJ, 4.8 mW | **0.53 mJ, 1.7 mW** |
| Qwen3 0.6B | ZAM rated 0.57 | 2.08 mJ, 6.9 mW | 0.75 mJ, 2.5 mW |
| Qwen3 0.6B | ZAM decided 1.2 | 4.37 mJ, 14.4 mW | 1.56 mJ, 5.2 mW |
| **Llama 3.2 1B** | **Kache 0.4** | 2.35 mJ, 7.8 mW | **0.86 mJ, 2.8 mW** |
| Llama 3.2 1B | ZAM rated 0.57 | 3.35 mJ, 11.0 mW | 1.21 mJ, 4.0 mW |
| Llama 3.2 1B | ZAM decided 1.2 | 7.03 mJ, 23.2 mW | 2.51 mJ, 8.3 mW |
| Llama 3.2 3B | Kache 0.4 | 6.19 mJ, 20.4 mW | **2.25 mJ, 7.4 mW** |
| Llama 3.2 3B | ZAM rated 0.57 | 8.80 mJ, 29.0 mW | 3.18 mJ, 10.5 mW |
| Llama 3.2 3B | ZAM decided 1.2 | 18.5 mJ, 61.0 mW | 6.61 mJ, 21.8 mW |

Read:
- Memory is 90% or more of every figure. Compute is about 0.1 mJ per verify step for 1B. The lever is where the weights live, not the MACs.
- **The 3B row reuses the HNPU's pinned 3B slice** (`ROUND3-REVIEW.md` §1: a 1.6 GB Kache slice, by default). It takes no extra Kache capacity. The LPNPU answers at about 7 mW. HWTD moves the same model to the HNPU when the user wants text fast.
- Recommended default: **Llama 3.2 1B-class in Kache, τ 3.5: about 0.9 mJ per token, about 3 mW while talking.**

## 4. A busy hour, averaged

Scenario: 20 voice exchanges an hour. Each has about 5 s of speech in, a 300-token prompt with the system prompt cached in KV, and an 80-token spoken answer (about 24 s of audio).

| Item | 1B, Kache, τ 3.5 | 3B, Kache, τ 3.5 |
|---|---|---|
| Speech-to-text: Moonshine Tiny class, 27M params, ~2 GOP per s of audio (assumed) | ~0.15 mJ | ~0.15 mJ |
| Prefill, 300 tokens (one weight pass plus compute) | ~6 mJ | ~15 mJ |
| Decode, 80 tokens | ~69 mJ | ~180 mJ |
| Text-to-speech: Kokoro-82M class, ~13 GOP per s of audio (assumed), weights read once per sentence | ~2.5 mJ | ~2.5 mJ |
| **Per exchange** | **~78 mJ** | **~200 mJ** |
| **Hour average (20 exchanges)** | **~0.43 mW** | **~1.1 mW** |
| Always-on floor (Sentinel; GNA listening already in its V1 idle) | ~0.02 mW | ~0.02 mW |
| **Total, busy hour** | **~0.45 mW** | **~1.1 mW** |

Against the HWTD laptop curve, which is heavily biased to 0.5 W (`hwtd-gating-rule`): a voice assistant that is always on and used every three minutes costs **about 0.1% of the 0.5 W floor**. Pitch line, proposed: "An assistant that never sleeps, for under a milliwatt."

## 5. Speed and latency

- LPNPU memory port: 0.1 TB/s is **assumed**, the same figure as the Sentinel reload in `SENTINEL.md` §3.
- 1B burst decode:
  - Without speculation: 0.73 GB per pass, about 7.3 ms, so **about 135 tok/s**.
  - With τ 3.5: **about 480 tok/s**.
  - The engine races, then power-gates between tokens, and ungates in under 1 ns (V1 LPE figure, 06E).
- 3B burst decode: 1.93 GB, about 19 ms per verify step. That gives **about 180 tok/s** with τ 3.5, which is still far above talking pace.
- Time to first spoken word, measured after the end of speech:
  - Sentinel to main cores: under 100 µs (`SENTINEL.md`).
  - Speech-to-text finish: about 50 ms, assumed.
  - 300-token prefill: about 20 ms for 1B (compute 16 ms at 47 TOPS, memory 7 ms, overlapped); about 60 ms for 3B.
  - First TTS chunk: about 20 ms, assumed.
  - **Total: under 100 ms (1B), about 130 ms (3B).**
  - ZAM self-refresh exit time is not stated in the ZAM docs. It adds to these figures only when weights come from ZAM.
- Device actions (timers, messages, settings) wake one LPE core. Its ungate is under 1 ns. The P-cores, GPU and HNPU stay off.

## 6. Families

- **Core Ultra and Xeon:** as above. Kache has room for the 1B slice next to the HNPU's 3B pin. Total pinned: 0.7 + 1.6 GB of "over 4,000 MB".
- **Core 500:** Kache is 0.5–3 GB (V1 SKU pages).
  - 0.5 GB parts: use Qwen3 0.6B (0.34 GB), or run 1B from ZAM at about 4 mW while talking (rated).
  - 1 GB and up: 1B in Kache.
- **Core i500:** no assistant on the LPNPU. V1 disables HNPU and LPNPU on i500.
- **Atom / Atom Ultra:** not computed. There is no Kache or ZAM, and LPDDR6X energy per bit is not in the V2 docs.

## 7. Questions for the coordinator

1. Is a conversational assistant an acceptable fifth LPNPU role, or does it belong to a different owner (for Francis)?
2. Should the default model be 1B in its own Kache slice, or 3B sharing the HNPU pin (about 3 mW vs about 7 mW while talking)?
3. The LPNPU memory port is 0.1 TB/s (assumed). Should it be sized with the Kache and ZAM threads?
4. τ 3.5 on 1B is assumed. Should acceptance on small targets be measured before any figure goes on a page?
