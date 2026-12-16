# Droop from on-package regulator to island (regulator under each island).
# Uniform current density J drawn over island span L, sheet R of rail rho_s.
# Worst-case drop at far corner of a uniformly loaded square grid fed at one edge: dV ~ J*rho_s*L^2/12 (approx).
RHO = 40e-8            # ohm.m (40 uohm.cm, assumed)
J = 10.0 * 1e6         # A/m^2 = 10 A/mm^2 (C2VR regulator capability, cited, not read here)
VDD = 0.25
for label, t in (("thin rail 150 nm", 150e-9), ("thick rail 300 nm", 300e-9)):
    rs = RHO/t
    for L_um in (50, 100):
        L = L_um*1e-6
        dv = J*rs*L*L/12
        print(f"{label}: rho_s {rs:.2f} ohm/sq, island {L_um} um: drop {dv*1e3:.1f} mV = {100*dv/VDD:.1f}% of {VDD} V")
