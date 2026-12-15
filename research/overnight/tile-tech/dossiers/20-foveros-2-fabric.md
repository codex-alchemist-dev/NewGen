# 20 · FOveros 2.0 (FiberOptic-VEROS) photonic fabric

## V1 baseline (HUB page, verbatim)
- "World-first photonic tile interconnect in a consumer package." Co-developed with Lightmatter USA.
- **Medium:** silicon photonic waveguides on an on-package optical mesh. "Every tile-to-tile data path inside Eventide runs on silicon photonic waveguides, not copper."
- **Headline numbers:**
  - 448 Tbps aggregate.
  - 0.08 pJ/bit, against ~2.5 pJ/bit electrical (×31).
  - ~70% lower tile-to-tile latency than Foveros 1.0 copper.
- **Links:** PAM-8 ring modulators at 1310 nm. Copper is kept for low-latency control paths.
- **Unification:** the fabric lets 4× E1080 present as one render device (unified queues and framebuffer).
- **AFFINITY:** "FOveros 2.0 cuts power to entire tiles (dark fiber-optic interconnects leak nothing)."
- **Already decided for V2 (not re-proposed here):** ~1 Pbps, the attojoule stack (comb laser, EO rings, receiverless, wide-slow, ~10 fJ/bit), DVFS ladder, LP-only dark mode with copper wake, in-fabric multicast/reduce, L3 replication, and circuit (0 ns) or packet (0.5 ns) routers.

## Research scan
- **Lightmatter Passage M1000** (Hot Chips 2025) is a reconfigurable photonic interposer at 114 Tbps. Lightmatter L200 is co-packaged optics. Both are real lineage for the Intel × Lightmatter co-development.
  - https://www.hc2025.hotchips.org/assets/program/conference/day2/57-lightmatter_hotchips_2025_final.pdf
  - https://www.servethehome.com/lightmatter-passage-m1000-at-hot-chips-2025/
  - https://www.theregister.com/2025/04/01/lightmatter_photonics_passage/
- **Celestial AI Photonic Fabric** (optical memory fabric) was acquired by Marvell in Dec 2025 for $3.25B. This is real precedent for photonic memory attach, the role the MC↔ZAM path plays here.
  - https://www.techpowerup.com/343597/marvell-to-acquire-celestial-ai-for-usd-3-25-billion
  - https://www.marvell.com/ai/photonic-fabric-technology.html
- **Google Apollo** is a MEMS optical circuit switch that reconfigures TPU v4 topology. It is precedent for switching the topology per workload.
- **Ring heater cost** from the earlier HWTD dossier: 3.4–6.9 mW per ring. Literature for undercut heaters gives ~0.5 mW. Athermal rings use negative-thermo-optic cladding (TiO2 or polymer). Non-volatile ring trim is shown with BTO/ferroelectric and phase-change (GST/Sb2Se3) trimmers.

## Speculation loops

### F1 · Thermal tuning is the hidden fJ/bit (sim: sims/foveros_ring_thermal.py)
- **Drift:** Si rings at 1310 nm drift ~52 pm/K. A package swing from 40 to 105 °C moves a ring 3.4 nm, about 3 DWDM channels at 200 GHz. Every ring must therefore be held on its wavelength.
- **Tuning power alone** (rings = 2 × lanes, for modulator and drop filter):

  | Tuning method | 448 Tbps, 64 G lanes | ~1 Pbps, 64 G lanes |
  |---|---|---|
  | Classic heater, 3.4 mW per ring | 48 W = 106 fJ/bit | 106 W |
  | Undercut heater, 0.5 mW | 7 W = 16 fJ/bit | 16 W |
  | **Bank-locked comb + 0.05 mW trim** | 0.7 W = 1.6 fJ/bit | 1.6 W |
  | **Athermal clad + non-volatile trim** | 0.1 W = 0.2 fJ/bit | 0.2 W |

- **Reading:** the decided ~10 fJ/bit all-in figure only holds if tuning is solved by design. Heaters alone would spend 1.5–10× the whole budget.

#### Invention: Wavelength Follow + Still Rings
1. **Wavelength Follow.** Each tile's ring bank shares one thermal environment. The comb's line spacing and offset are servo-locked to that bank's average resonance (one control loop per bank, not per ring). The comb follows the rings, instead of every ring chasing the laser.
2. **Still Rings.**
   - TiO2 negative-thermo-optic cladding cuts the residual drift by about 10×.
   - The leftover process offset is trimmed once at test, then re-trimmed occasionally, with a non-volatile ferroelectric (BTO) or phase-change trim that holds at zero static power.
3. **Result:** ~0.2–1.6 fJ/bit of tuning, which leaves the 10 fJ/bit budget for the modulator and receive path. Rings stay on-resonance while dark, so wake from the LP-only dark mode needs no re-lock search.

- **Verdict: PROPOSED (strong, enabler).** Grounded: athermal claddings, BTO trimmers and comb locking are all demonstrated. Integrating all three is the speculative part. This adds to the decided budget and makes it hold.

### F2 · Topology Profiles: optical circuit reconfiguration per AFFINITY profile
- **Idea:** the fabric's circuit-mode switches (V2 router "0 ns circuit") get preset wavelength and route maps per AFFINITY profile:
  - **Game:** E1080↔Kache and E1080↔E1080 bisection fat.
  - **AI:** E1080↔MC/ZAM fat, multicast trees on.
  - **Battery:** LP Island↔Kache only, everything else dark.
- **Mechanism:** HWTD switches profile maps in about 1 µs (thermo-optic switch); MEMS would be ms, which is too slow.
- **Based on:** Google Apollo OCS and the Lightmatter Passage reconfigurable interposer.
- **Verdict: PROPOSED (medium).** It reuses AFFINITY and HWTD. No new tile.

### F3 · Comb Clock: the comb laser as the package time base
- **Idea:** the comb's repetition rate is an ultra-low-jitter reference. Distribute it as the forwarded clock on every link, so receivers need no clock-data recovery (CDR) and no lock time.
- **Side benefits:** one global timestamp domain for the kept end-to-end latency timestamps, and the V8 firing windows can align across tiles.
- **Based on:** optical clock distribution research and forwarded-clock links (UCIe also forwards its clock).
- **Verdict: PROPOSED (medium).** It complements the decided "receiverless" path.

### F4 · Spare Colours: wavelength sparing for yield and aging
- **Idea:** each bank carries 1–2 spare comb lines and spare rings. A lane with a failing ring or modulator is remapped to a spare colour at boot or at runtime, by HWTD.
- **Cost:** about 3–6% extra rings.
- **Benefit:** fabric yield no longer hinges on 30k+ rings all passing.
- **Verdict: PROPOSED.** Standard redundancy practice, applied per wavelength.

### F5 · Comb standby
- **Problem:** a Kerr soliton comb takes ms to s to re-form. A fully off comb would break the <1 µs wake the V1 AFFINITY story implies.
- **Proposal:** keep one low-power comb seed on in Modern Standby (about tens of mW, assumption) while modulators and receivers stay dark. A full cold start happens only from S4/S5.
- **Verdict: CHECK with Francis.** It touches the 0.5 W battery floor. The number needs a vendor-grade figure.

### Rejected in loop
- **All-optical switching of every packet:** packet routing is decided at 0.5 ns, and an optical buffer doesn't exist.
- **Changing wavelength band** (1310 is V1 canon): no gain worth contradicting V1.
