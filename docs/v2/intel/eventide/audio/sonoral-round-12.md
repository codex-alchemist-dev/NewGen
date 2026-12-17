# Sonoral™ V2, round 12: Horizon Tail, the Sonoral side

**Status: Proposed.** Francis decides. This round adds to AcoustX X28 ([round-9.md](round-9.md)). Figures come from [`tools/sonoral_model.py`](tools/sonoral_model.py) section R12 and are estimates. The asks to SoRT and Klangkerne are listed at the end. This round does not duplicate their hardware. SoRT owns traversal and Klangkerne owns the late-tail rendering (V1: the FDN is on Klangkerne).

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

SoRT measured listener-out paths across five scenes (rooms, museum, urban, office, forest). Path energy is not weighted by source or by 1/r, so these are upper bounds.

| Resident set | 3 bounces | 16 bounces |
|---|---|---|
| N = 15 zones (S5 tiers) | 0.04–6.9% of path energy | 2.1–9.0% |
| N = 4 zones (Atom) | 10.5–18% | 21–57% |

On the S5 tiers, Horizon Tail is a minor term for early paths and a single-digit share for deep late paths. On Atom it carries real IR energy, so there the accuracy of the zone RT60 (the X25 traced value blended with the prior) is what counts. CTS family 9 ([acoustx-round-11.md](acoustx-round-11.md)) is therefore mainly a test of the Atom tier. 13–24% of steps fall outside N = 4, so in section 2 read the 10–25% rows for Atom and the 1% row for S5 tiers.

## 2. Hardware path on SoRT (proposed; SoRT owns it)

1. **Portal proxies.** The bake writes each portal from the .ablx zones and portals section as one flagged quad in the resident BLAS. That adds one primitive per portal. T7's SAH build handles it like any leaf.
2. **Termination.** When a ray hits a portal proxy whose far zone is not resident, the TE ends the path there. When the far zone is resident, the proxy is transparent and the path continues as today.
3. **Accumulation.** For each portal, 8 band sums plus one energy-weighted length sum: 36 B. It uses integer (fixed-point) adds, so the order of addition doesn't matter. That keeps Tier-Invariant mode bit-exact (X19).
4. **Handoff.** At block end, each far zone gets one Horizon record of 40 B: zone id, portal id, t₀ (µs), G_b (8 × 16-bit) and the zone's RT60 prior (8 × 16-bit, from X25). With 64 zones × 4 listeners that is 10 KB per block (3.8 MB/s). This is the same order as the S7 stream Klangkerne already sized (8 KB per block).

| Cost (estimate) | Value |
|---|---|
| Energy per portal hit | ~17 pJ |
| 1% / 10% / 25% of 768k paths leaving the set (round-9 basis; ~3% lower at 743k) | 0.05 / 0.50 / 1.24 mW |
| Traversal those paths no longer spend (budget freed for more paths) | ~1 / 11 / 27 mW |
| Accumulator SRAM, 64 / 256 portals | 2.2 / 9.0 KB |
| Silicon | one flag bit per primitive, one accumulator bank |

Net: Horizon Tail frees more traversal energy than it costs at every leak rate. In practice HWTD reinvests the freed budget in more paths inside the resident set, where they add detail.

## 3. V1 checks

- "SoRT never arbitrates": unchanged. Termination happens inside the trace, and the handoff is the existing per-block one.
- V1's late tail belongs to Klangkerne's FDN. Horizon Tail adds inputs to that tail and builds no second reverb.
- "Feature-uniform · quantity-scaled": every tier does it. Only the resident set size differs (15 rooms or 3.8 rooms).

## 4. Asks (sent directly to the threads)

- **SoRT:** Does a portal proxy plus far-zone termination fit TE as described? Does T7 handle the extra leaf? Also the round-9 leak measurement (N = 4 / 15), which turns section 2's 1–25% column into one number.
- **Klangkerne:** Can the zone-tail renderer take a per-zone pre-delay t₀ (up to ~300 ms) and an output gain G_b per band? How many concurrent zone tails does it run, and at what cost per tail? Is a 40 B record (32 B S7 + 8 B header) acceptable?
