# AFFINITY V2: V1 framing, claims ledger, surpass list, open questions

Status: DRAFT for coordinator review. Internal doc. G/S/TRL labels live here only.
Coordinator kept (do not re-ask): Unleashed is 2,000 W docked. The dock is a pumpless vapor-chamber-fin radiator with a flat wick loop and a thermal-gate contact pad, and holds B4 at 95 °C at 2 kW. Laptop Performance mode is 176 W. Coordinator asked for 5 power modes; V1 names more (see section 4).

## 1. V1 framing (quoted verbatim)

Source: `Intel/Eventide/Technology/ThreadDirector/index.html` (AFFINITY sections) and the hub (`Intel/Eventide/index.html`, "The AFFINITY™ System" and the tier cards).

Section title: "System AFFINITY™ · Hardware-Enforced Power Identity". Head: "One Chip. Every Identity." Lead: "AFFINITY™ is the contract between the OS, the Thread Director, and every tile on the package: what kind of machine are we right now? ... The AI proposes, observes, and adapts; the human overrides, pins, and tailors. Both hands on the wheel."

Hub lead: "Eventide's AFFINITY™ System is dynamic and user-choosable at the same time — the AI and the human share the wheel." and "Enforcement happens in silicon — sub-millisecond transitions, wake vetoes, envelope caps."

Hub context line: "AFFINITY is also context-aware: the machine carries a completely different profile set depending on whether it runs on battery, on a power adapter, or docked. And it is not a TDP throttle — profiles optimize for smoothness first."

Hub closer: "AFFINITY down to 0.5–5W — then wake up in its dock as a 2,000W machine." (the sentence is cut; "Even the monstrous Core™ Xeon® 9 can" precedes it, so it reads as a broken sentence on the hub. Flag in section 2.)

Three power contexts (TD page):
- "Context 01 · Untethered / ON BATTERY / 0.5W – 45W envelope": SUPERSAVER 0.5–5W, CASUAL 1–12W, BALANCED (capped) 15–45W. "LP Island first. Compute tile dark, E1080 tiles dark, 2D Kanvas owns the display path. Every SKU — including the biggest Xeon 9 — can live here."
- "Context 02 · Tethered / ON ADAPTER / 15W – 175W envelope": BALANCED 15–45W, PERFORMANCE 55–175W. "Efficiency set Still available."
- "Context 03 · Docked / IN THE DOCK / Up to 2,000W envelope": PERFORMANCE+ 175–300W, UNLEASHED up to 2,000W, V8 HyperBOOST Enabled. "A specialized cooling + power-delivery dock feeds the package directly — up to 2,000W on the top Core™ Xeon® 9."

Hub tier cards: "🔋 On Battery — 0.5W – 45W envelope", "🔌 On Adapter — 15W – 175W envelope", "🧊 Docked — Up to 2,000W envelope".

Tile-cut lines: "True Tile Power-Cut: FOveros 2.0 doesn't clock-gate idle tiles — it cuts their power entirely. And because the interconnects are fiber-optic, a dark link leaks nothing. No standby current, no residual burn. Off means off."

Display and OS lines: "Refresh On Demand: The display pipeline drops below the industry's 1Hz floor — to zero. The panel simply does not refresh until content changes." and "The OS Stops Ticking: On NewGen's custom OS, the kernel itself goes fully tickless."

Philosophy: "Not A Throttle. A Philosophy." — "At 0.5W the cursor still glides, scrolling still lands every event, audio never crackles."

Day-in-the-life card: "Battery · Supersaver 0.8W Reading on the train", "Battery · Casual 6W", "Adapter · Performance 120W", "Dock · Unleashed 1,850W Overnight path-traced render".

Envelope chart: "4,000× Dynamic Range", "ONE PHYSICAL CHIP · EVERY PROFILE · NO SKU SWAP".

## 2. V1 claims ledger

| # | Claim (V1 words) | Mechanism given | Precedent | Gap / status |
|---|---|---|---|---|
| A1 | "0.5W – 45W envelope" on battery | Profile set | Power modes in OS and OEM tools (Windows power modes, Apple Low Power Mode) | Grounded idea. Numbers need a SKU table. |
| A2 | "4,000× Dynamic Range" (0.5 W → 2,000 W) | Envelope | — | Arithmetic is fine (2000/0.5 = 4,000). The span is claimed for one chip. Check: at 0.5 W the LPE tier alone must run, and the hub line "Every SKU — including the biggest Xeon 9" needs the LP island to be present on every SKU. |
| A3 | "Off means off" / "a dark link leaks nothing" | Power cut | Tile power gating (Meteor Lake) | Overclaim for photonics (see Thread Director S6). Ring heater and laser power are not zero. Use "the link draws no power when its tile is off" (S). |
| A4 | "Refresh On Demand ... below the industry's 1Hz floor — to zero" | Panel does not refresh | LTPO panels go to 1 Hz (ProMotion); PSR (self-refresh) holds static frames | Real precedent to 1 Hz. 0 Hz is the speculative part. Label S. |
| A5 | "The OS Stops Ticking ... fully tickless" | Kernel | Linux NO_HZ / tickless kernels exist | Grounded (tickless is shipped). "Stops completely between events" is S. |
| A6 | "Sub-millisecond transitions" | Silicon enforcement | Per-core DVFS and clock switching are µs to ms | Plausible for clocks, not for voltage (VR slew). Same split as Thread Director T2. |
| A7 | "0.8W reading on the train" / "1,850W overnight render" | Day-in-the-life | — | Scenario numbers with no model. Mark as Targeted scenarios with an assumed workload. |
| A8 | "Efficiency set Still available" (adapter) | Profile set | — | Not a named mode. Feeds the 5-mode question. |
| A9 | "Performance 55–175W" (adapter) vs "PERFORMANCE+ 175–300W" (dock) | Envelope | — | Coordinator's kept figure is 176 W for laptop Performance. Align the page to 176 W, or keep 175 W and note rounding. |
| A10 | "Dock · Unleashed ... up to 2,000W" | Dock with liquid assist | Dock/cold-plate designs exist (datacentre liquid cooling, some gaming docks) | Kept by coordinator: pumpless radiator holds B4 at 95 °C at 2 kW. Grounded as a design; the 2 kW hold is a model result (floorplan HotSpot). |
| A11 | "Even the monstrous Core™ Xeon® 9 can / AFFINITY down to 0.5–5W" | Hub text | — | **Broken sentence on the hub**: the first clause is cut off. Fix on the page. |
| A12 | Profiles "generated in real-time by the Hardware Thread Director ... together with the system AI (LPNPU co-pilot model)" | Learned profiles | Learned power policies exist (Intel Dynamic Tuning, Windows adaptive modes) | Plausible S. Needs a learning-loop description. |
| A13 | "Sub-millisecond" enforcement and "wake vetoes" | HW veto | Power-budget enforcement is real | Grounded idea. |

## 3. Surpass list

**S1. Five AFFINITY modes as the public set.** (Coordinator asked for five.)
- Proposal: Supersaver (0.5–5 W), Casual (1–12 W), Balanced (15–45 W), Performance (55–176 W), Unleashed (up to 2,000 W, docked). Performance+ and V8 HyperBOOST become options inside Unleashed, not modes. The "Efficiency set" becomes a per-profile toggle, not a mode.
- Grounding: G for named OS power modes. S for the 2,000 W dock mode.

**S2. Context-locked profile sets.** Battery, adapter and dock each carry their own set (kept in V1, kept here). The differentiator is that the envelope changes with the power source, not just the clocks.
- Grounding: G for source-aware power policies. S for the 2 kW set.

**S3. Learned profiles with a pinned override.** The LPNPU proposes the profile, the user pins it, the HW-TD enforces the pin in silicon.
- Grounding: G for learned power policy and user overrides. S for silicon enforcement of a learned profile.
- Number it buys: a switch time and a misprediction rate, both to be measured.

**S4. Smoothness budget as a hard constraint.** Input-latency budget is a fixed line in the arbiter, so a profile can cut watts but never input latency.
- Grounding: S. Needs a latency target per profile (e.g., input-to-photon under a stated ms).

**S5. Panel and kernel hold-off as one event.** Display at 0 Hz and tickless kernel both release on the same wake event.
- Grounding: G for PSR and tickless parts. S for the 0 Hz refresh and the joint wake.

## 4. Open questions for the coordinator

1. **Five modes (A8, S1).** V1 names six profile names (Supersaver, Casual, Balanced, Performance, Performance+, Unleashed) plus an Efficiency set. My pick for the five: Supersaver, Casual, Balanced, Performance, Unleashed. Performance+ and HyperBOOST move inside Unleashed.
2. **176 vs 175 W (A9).** Use 176 W on the Performance tier and the adapter ceiling, to match the kept figure?
3. **Dark-link wording (A3).** Approve "the link draws no power when its tile is off" in place of "leaks nothing", across AFFINITY and Thread Director.
4. **Refresh claim (A4).** Keep "to zero" as a targeted figure, or step down to "to 1 Hz (LTPO floor) and holds when the content is static"?
5. **Scenario numbers (A7).** Keep the four day-in-the-life wattages with a stated workload each, or cut them?
6. **Broken hub sentence (A11).** I will rewrite the closing sentence on the page. Confirm the text: "Even the Core™ Xeon® 9 runs AFFINITY from 0.5 W to 2,000 W in one chip." (Approval needed because it is new copy.)

## 5. Back-up

Branch `claude/project-thread-7ij8m4`, PR into `v2-docs` (draft). No merge until the coordinator approves.

## 6. Coordinator rulings (Dec 15) — these supersede the sections above

1. Five modes are accepted: Supersaver, Casual, Balanced, Performance, Unleashed. Performance+ and V8 HyperBOOST sit inside Unleashed. The Efficiency set is a per-profile toggle.
2. Performance tier uses 176 W (the X9 SKU page figure), not 175 W.
3. The replacement closing sentence for the broken hub line is approved: "Even the Core™ Xeon® 9 runs AFFINITY from 0.5 W to 2,000 W in one chip."
4. "Dark link" wording: "the link draws no power when its tile is off" (accepted).
5. "Measured" is dropped on the page. Figures carry a method note in the docs, as in the Thread Director doc.
6. Latency wording follows the Thread Director record: HWTD decision <100 ns (V1); OS scheduler tick about 1 ms. The 10–50 µs HWTD figure is a coordinator proposal awaiting Francis, not confirmed.
