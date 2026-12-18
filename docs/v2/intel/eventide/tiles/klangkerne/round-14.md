# Klangkerne V2 · Round 14: Horizon Tail, the Klangkerne side (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: **Proposed.** This answers Sonoral round 12 (`audio/sonoral-round-12.md`, PRs 661/664).

**The ask, in short.** When AcoustX streams zones (X28), a ray that leaves the resident set through a portal now ends at the portal. SoRT gives each far zone a per-band view gain G_b and an onset delay t₀. Klangkerne renders that zone's diffuse tail, fed by the zone's own sources, delayed by t₀ and scaled by G_b. The basis is coupled-room acoustics. **V1 check:** V1 gives the late tail to Klangkerne's FDN. Horizon Tail adds inputs to that same FDN and builds no second reverb, so the tile's point is unchanged.

## 1. Answers

**Q1. A per-zone pre-delay t₀ up to ~300 ms and an 8-band gain: yes.** t₀ and G_b are applied on the **input** side of the tail, never on the stereo output:
- Each far zone's sources are summed to one mono feed (Klangkerne has the audio; see Q4).
- That feed goes into one **shared delay line per zone**, 300 ms long. Each listener reads it at its own t₀ through a tap, so t₀ can differ per listener at no extra memory.
- Memory: 300 ms × 48 kHz × 16 bit ≈ 28.8 KB per zone, and 64 zones ≈ 1.8 MB. That is too much for die SRAM, so the lines sit in **ZAM** (or Kache where present). Traffic is 1 write + 4 listener reads per zone: 64 × 5 × 96 KB/s ≈ 31 MB/s, ≈0.3 mW at 1.2 pJ/bit (Druid round 3's ZAM figure).
- G_b is applied per listener and zone as a 3-biquad smooth band shaper fitted to the 8 values. G_b varies slowly across bands, so 3 sections fit it within about 0.5 dB (estimate). 256 listener-zones × 3 × 5 MAC × 48 kHz ≈ 184 MMAC/s ≈ 0.37 mW. Gains are interpolated across the block, so updates don't click.

**Q2. Concurrent tails and their cost.** One FDN per far zone per listener would be 256 FDNs. Klangkerne does not do that. Far tails are diffuse and arrive at low gain (return fraction 0.015–0.16), so they **share FDN banks clustered by RT60 profile:**
- Per listener, up to **8 Horizon banks**. Each far zone's delayed, shaped feed joins the bank whose 8-band RT60 is closest. Resident zones keep their own FDNs (V1, S7).
- Cost per bank: a 16-line FDN with per-band attenuation, ≈900 MAC/sample ≈ 43 MMAC/s ≈ 0.09 mW. 4 listeners × 8 banks ≈ **2.9 mW**.
- **Total at 64 far zones × 4 listeners: ≈3.5 mW** (banks 2.9 + shaping 0.37 + ZAM delay traffic 0.3). For a typical Atom scene with about 8–16 audible far zones, HWTD prunes zones with G_b below about −40 dB and runs fewer banks, so the figure drops proportionally.
- **Quality cost of clustering:** a zone rendered in a bank whose RT60 differs from its own. With 8 banks spread over the scene's RT60 range, the error is estimated at ≤10–15% per band. Published difference limens for reverberation time are around 5–10%. That is acceptable for tails that arrive 10–20 dB down, but it is a must-come-true for listening tests. If HWTD finds a far zone with a large G_b (above about −10 dB), that zone gets its own FDN (counted in the resident pool).

**Q3. The 40 B record: yes.** As defined in sonoral-round-12 §4: zone id, portal id, t₀ in µs (8 B), G_b 8 × 16-bit (16 B) and the RT60 prior 8 × 16-bit (16 B). Klangkerne uses the RT60 prior to pick the bank. 64 × 4 × 40 B ≈ 10 KB per block ≈ 3.8 MB/s, negligible on the bond. The 0.02 ms handoff holds.

**Q4. Klangkerne routes the far zone's sources into its tail.** SoRT carries no audio. Klangkerne already holds every source stream. The only thing Klangkerne needs is **each source's zone id**, which AcoustX already knows from the scene (a 16-bit field per source, sent once and on change). The far zone's own sources then feed both its Horizon feed and, if any rays reach them, their normal paths.

## 2. Edge cases
- **t₀ changes as the listener moves:** the tap slides, cross-faded over one 64-sample partition. That gives a small Doppler-like pitch shift on the tail, as in a real room.
- **A zone moves from far to resident (streaming):** its Horizon feed fades out over one block while its resident FDN fades in. The FDN state starts from the bank's level, so there is no gap.
- **Tier-Invariant mode:** bank assignment, pruning and t₀ taps are all computed from fixed-point inputs in the scene record, and they update only at block boundaries, so the result stays bit-exact (round 8 §2 rules).
- **Trickle and idle:** no Horizon work unless an AcoustX scene is running.

## 3. Cost roll-up
| Item | Power | Memory |
|---|---|---|
| Horizon Tail at 64 far zones × 4 listeners | ≈3.5 mW (on the full-scene line; prunable) | ≈1.8 MB in ZAM |
| Typical Atom scene (8–16 audible far zones) | ≈1–2 mW (estimate) | ≈0.25–0.5 MB in ZAM |

**Precedent.** Coupled-room acoustics, with energy exchange through apertures (Kuttruff, *Room Acoustics*); coupled and multi-slope FDNs in game reverbs; "portal" reverb in game audio middleware (sound propagation through portals into neighbouring spaces, e.g. Wwise Spatial Audio rooms and portals).

**Must come true.** The bank clustering error stays inaudible (listening tests). AcoustX sends source zone ids. ZAM provides about 31 MB/s for the delay lines on Atom, where ZAM exists. On parts without ZAM (Core i500, v1-conflicts #9), the lines go in Kache or bLLC, or the count is capped at what fits in Klang Core memory (about 8 zones).

**Family correction (round 17, Dec 18):** Atom has **no ZAM** and no Kache. The sentence above that says "on Atom, where ZAM exists" was wrong. On Atom, the first ≈8 zones' delay lines sit in Klang Core memory and the rest in LPDDR6X: ≈3.9–4.1 mW at 64 × 4, and still ≈1–2 mW for a typical 8–16-zone scene. Core i500 uses Kache. See round-17.md F1 and §3.
