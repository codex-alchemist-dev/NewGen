"""Round 9 (Dec 17 2026): budget for a hardwired island reflex (sensor -> freeze
-> cut) with the director confirming afterwards. Arithmetic on stated inputs;
every input is an assumption or a cited V2 sheet figure, not a measurement."""

# inputs
R_HEADER = 0.12e-3      # ohm, 04A thread estimate (1% drop at 30 A, 0.35 V)
I_PEAK = 60.0           # A, operating peak per core (04A/06E current ladder)
I_TRIP = 90.0           # A, trip threshold = 1.5x operating peak (assumption)
I_FAULT = 220.0         # A, fault survival rating (ladder)
C_DECAP = 2e-6          # F per core, 04A burst decap (ELECTRICAL.md)
L_LOOP = (0.03e-12, 0.4e-12)   # H, 04A domain loop (PR 586)
NEIGH_BUDGET = 0.020    # V, neighbour transient absorbed by its own clock stretch (04A 15-20 mV)

stages_freeze = {       # ns, (low, high)
    "comparator on header drop (continuous-time)": (0.3, 1.0),
    "persistence filter (2 samples at 1 GHz)": (1.0, 2.0),
    "local wire to clock gate and switch drivers": (0.05, 0.1),
    "island clock gate (1 cycle at 5 to 1 GHz)": (0.2, 1.0),
}
fr = [sum(v[i] for v in stages_freeze.values()) for i in (0, 1)]
print("Header drop at trip: %.1f mV (peak %.1f mV)" % (I_TRIP * R_HEADER * 1e3, I_PEAK * R_HEADER * 1e3))
for k, v in stages_freeze.items():
    print(f"  {k}: {v[0]}-{v[1]} ns")
print("Freeze (clock stopped, state kept): %.1f-%.1f ns" % tuple(fr))

check = 2.0             # ns: current still above trip after freeze -> not workload current
sw_open = (0.1, 0.3)    # ns, 04A thread estimate
for I in (I_TRIP, I_FAULT):
    ramps = [L * I / NEIGH_BUDGET * 1e9 for L in L_LOOP]
    lo = fr[0] + check + sw_open[0] + ramps[0]
    hi = fr[1] + check + sw_open[1] + ramps[1]
    print("Hard cut at %3.0f A: ramp %.2f-%.2f ns (<=20 mV on neighbours), total %.1f-%.1f ns"
          % (I, ramps[0], ramps[1], lo, hi))

# droop on the island before action, excess current above what the regulator holds
for name, t in [("reflex freeze, worst", fr[1] * 1e-9), ("director path 0.12 us", 0.12e-6),
                ("director path 0.31 us", 0.31e-6)]:
    dv = (I_TRIP - I_PEAK) * t / C_DECAP
    print(f"Island droop from a 30 A excess before {name}: {dv*1e3:.0f} mV")

confirm = 10 + 100      # ns: fabric hop + director decision
print(f"Director confirms (resume or hold cut) about {confirm} ns after the trip latch")
print("False-trip cost if resumed: about %.2f us stall, no state lost" % ((fr[1] + confirm) / 1000))
