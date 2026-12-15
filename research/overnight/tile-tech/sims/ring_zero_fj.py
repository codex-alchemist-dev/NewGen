# Round 6 F1-bold: can per-ring active tuning be dropped entirely? In-bank thermal gradient from HotSpot B6c 2 kW base map (heat_c21_base.npy):
# median 1.10 K/mm die-wide, top-edge band median 1.43, p95 3.75 K/mm.
lam=1310e-9; Q=10000; lw_pm=lam/Q*1e12   # resonance linewidth ~131 pm
bank_mm=0.5
for name,gr in [("median edge",1.43),("p95",3.75),("max",9.06)]:
    dT=gr*bank_mm
    for clad,dr in [("plain Si",52),("athermal TiO2-clad residual (A)",5)]:
        d=dT*dr; print(f"{name:12s} dT_bank {dT:4.2f} K  {clad:32s}: differential drift {d:5.1f} pm vs linewidth {lw_pm:.0f} pm -> {'no per-ring tuning needed' if d<0.25*lw_pm else 'needs per-ring trim'}")
banks=1e15/64e9*2/500; servo_mW=1.0
print(f"~1 Pbps @64G: {banks:.0f} banks x {servo_mW} mW comb-follow servo = {banks*servo_mW:.0f} mW = {banks*servo_mW*1e-3/1e15*1e15:.2f} fJ/bit")
