# Sonoral™ and AcoustX™ V2: software

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `../sort/round-10-lut.md`). V1 audit: `../software/V1-AUDIT.md`.


**Status: everything here is Proposed. Francis decides.** Started Dec 18 2026, replacing the rejected pitch in `../REPORT.md` (PR 702).

## Scope (Francis, Dec 18 2026)

- **Roles of Sonoral and AcoustX are Francis's open call** (open-items Q1). V1 says AcoustX is the open specification and Sonoral is Intel's implementation (silicon, firmware and driver). Francis's Dec 18 note gives the reverse. Both are quoted in [v1-framing.md](v1-framing.md); these docs make no recommendation.
- **SoRT** is the **hardware**, and it has its own thread and its own docs in `../sort/`. Every die figure, mW figure, ray-path count, store size, memory path and per-tier quantity belongs to SoRT. These docs cite SoRT and never derive a hardware number.
- **Klangkerne** owns the base die, Sonica, the mix, Tiefton, Hallraum and every latency figure measured at the ear.

| Layer | Owner | What it is |
|---|---|---|
| Title | game / app | calls AcoustX |
| **AcoustX** | Intel (source published) | API, driver, loader, validation, capture, CTS |
| **Sonoral** | open source | model: resolver maths, IR assembly, Horizon Tail, bake, `.ablx`, `acx-ref` |
| SoRT | hardware thread | runs the Sonoral model at the 2.67 ms deadline |
| Klangkerne / Sonica | tile thread | mix, late tail, output |

## Lineage (V1)

Klangkerne, the tile Sonoral and AcoustX run on, is **Intel × Bang & Olufsen**, co-engineered with B&O's acoustic engineers in Copenhagen (Beosonic, the Intel × B&O Sound API, Sonica on Alloy OS, the Ford × B&O × Intel triangle). First-party signed transducer profiles come from Sony, B&O, OPPO and Asus. See [v1-framing.md](v1-framing.md#lineage-v1).

## Files

| File | Contents |
|---|---|
| [V1-AUDIT.md](V1-AUDIT.md) | **Full V1 audit (Dec 18): every V1 fact verbatim, V2 misses and contradictions, V1 technology inventory** |
| [v1-framing.md](v1-framing.md) | V1 words, verbatim, and the V1 lines that disagree about what Sonoral is |
| [sonoral-model.md](sonoral-model.md) | Sonoral V2: the model, items M1–M16 |
| [acoustx-driver.md](acoustx-driver.md) | AcoustX V2: driver architecture and API items X1–X38 |
| [heights.md](heights.md) | The big-idea round: H1–H10 |
| [research.md](research.md) | Real precedent and sources |
| [open-items.md](open-items.md) | Defaults taken, questions for Francis, and what moved to SoRT |
| [round-2.md](round-2.md) | Round 2: HRTF accuracy + Turn-to-Look, fit accuracy, Fair Hearing proof, Sound Sight latency, capture size + privacy, CTS bake coverage |
| [`../acoustx-v13/acx_v13.h`](../acoustx-v13/acx_v13.h) | Draft header (now free of hardware values) |

## What changed from the rejected pitch

- All hardware content (paths per die, mW, nJ per path, node stores, ZAM, Kache, locality, T7/T8 tree gains, per-tier power) is out. SoRT is moving it into `../sort/`.
- **Atom / Atom Ultra have no ZAM and no Kache Kore** (LPDDR6X, per the V1 Atom 500 and Atom Ultra 500 family pages). Nothing in the software depends on either. Wherever the old docs said "refill from ZAM", the model now says "refill from system memory", and SoRT supplies the timing.
- The software content is kept and improved: the model, API X1–X31, the bake, CTS, Horizon Tail as an algorithm, Acoustic Timewarp, Race, and Tier-Invariant. It adds a full big-idea round (H1–H10 → X32–X38).
