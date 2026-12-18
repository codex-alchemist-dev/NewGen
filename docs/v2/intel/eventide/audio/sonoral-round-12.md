# Sonoral™ V2, round 12: Horizon Tail, the Sonoral side

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed.** Francis decides. This round adds to AcoustX X28 ([round-9.md](round-9.md)). Figures come from [`sort/tools/pipeline_model.py`](sort/tools/pipeline_model.py) section R12 and are estimates. The asks to SoRT and Klangkerne are listed at the end. This round does not duplicate their hardware. SoRT owns traversal and Klangkerne owns the late-tail rendering (V1: the FDN is on Klangkerne).

## 1. What a ray sees through a portal

Sonoral traces from the listener outward (V1 listener-out). When a ray leaves the resident geometry through a portal, what it would see beyond is the **diffuse field of the zone behind the portal**. Classic coupled-room acoustics describes that field with two numbers per band: the zone's decay (RT60) and its energy density. The energy density is set by the sources in that zone and the zone's absorption area A = 0.161 V / T (Sabine).

The trace therefore needs only two quantities, for each zone behind a portal:
- **View gain G_b per band:** the sum of the throughputs of the rays that crossed the portal, normalised by the rays cast. It is how much of the listener's "sky" that zone fills, after the walls and air the rays crossed on the way.
- **Onset delay t₀:** the energy-weighted mean path length to the portal, divided by c.

Klangkerne already renders a zone tail from RT60 and level per band (S7 / X25, 32 B per zone, see Klangkerne open-questions S7). A Horizon Tail is the remote zone's tail, fed by that zone's sources, delayed by t₀ and scaled by G_b. No geometry beyond the portal is needed, and the IR stays complete.

Second-order coupling: sources in the listener's zone also feed the remote zone through the portal and hear it return. The fraction that returns is S / (S + A_z):

| Portal | Remote zone | A_z | Return fraction |
|---|---|---|---|
| 2 m² door | 100 m³, T60 1.0 s | 16 m² | 0.110 |
| 2 m² door | 2,000 m³ hall, T60 2.5 s | 129 m² | 0.015 |
| 10 m² arch | 500 m³, T60 1.5 s | 54 m² | 0.157 |

This is the familiar double-slope decay of coupled rooms, so a small reverberant room behind a door is clearly heard. Precedent: Cremer and Müller, and Kuttruff's *Room Acoustics* (coupled spaces); Summers, JASA 2004 (statistical energy models of coupled rooms); Wwise Rooms and Portals in games.

## 1b. How much energy goes through the horizon (SoRT round 5, measured)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/horizon-and-bake.md](sort/horizon-and-bake.md#1b-how-much-energy-goes-through-the-horizon-sort-round-5-measured-from-audiosonoral-round-12md). Sonoral cites it; it does not model hardware.

## 2. Hardware path on SoRT (proposed; SoRT owns it)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/horizon-and-bake.md](sort/horizon-and-bake.md#2-hardware-path-on-sort-proposed-sort-owns-it-from-audiosonoral-round-12md). Sonoral cites it; it does not model hardware.

## 3. V1 checks

- "SoRT never arbitrates": unchanged. Termination happens inside the trace, and the handoff is the existing per-block one.
- V1's late tail belongs to Klangkerne's FDN. Horizon Tail adds inputs to that tail and builds no second reverb.
- "Feature-uniform · quantity-scaled": every tier does it. Only the resident set size differs (15 rooms or 3.8 rooms).

## 4. Asks (sent directly to the threads)

- **SoRT:** Does a portal proxy plus far-zone termination fit TE as described? Does T7 handle the extra leaf? Also the round-9 leak measurement (N = 4 / 15), which turns section 2's 1–25% column into one number.
- **Klangkerne:** Can the zone-tail renderer take a per-zone pre-delay t₀ (up to ~300 ms) and an output gain G_b per band? How many concurrent zone tails does it run, and at what cost per tail? Is a 40 B record (32 B S7 + 8 B header) acceptable?
