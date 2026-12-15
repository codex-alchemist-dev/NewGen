# R12-1 ZAM base-die domain idling inside a powered stack (never gated; refresh + contents intact). A = assumption.
base=0.25  # W/stack active idle base die (C66 split, A)
dom={"controller + refresh sequencer + PHY clock (always on)":0.06,"access datapath/buffers":0.09,"compute engines (stack cores, codec, decode)":0.10}
pd_now=base*0.20
ctrl=0.06*0.20; dp=0.09*0.03; ce=0.10*0.03
new=ctrl+dp+ce
print(f"base die in fast PD today (clock-gated 20%): {pd_now*1e3:.0f} mW/stack")
print(f"domain idling: controller clock-gated {ctrl*1e3:.0f} + datapath retention {dp*1e3:.1f} + engines retention {ce*1e3:.1f} = {new*1e3:.1f} mW/stack")
print(f"saving {(pd_now-new)*1e3:.0f} mW/stack, x8 = {8*(pd_now-new):.2f} W; datapath wake ~50 ns (A, fine-grain header switches) inside HWTD 100 ns; engines ~0.5 us, off the first-access path")
stack_pd=0.127-(pd_now-new)
eff=8*(0.8*0.1+stack_pd*0.9)
print(f"ZAM stack in PD: 127 -> {stack_pd*1e3:.0f} mW; Efficiency-mode ZAM 1.55 -> {eff:.2f} W")
print("\n== Efficiency mode (V1 X9 5.7 W) package ledger, light work (reading/web), A where marked ==")
led=[("ZAM, 8 stacks, R10-1 + R11-1 + R12-1",eff),("CPU: 2 LP-E / Darkmont cores light load (A)",0.9),("HWTD director cores (A, V1 2-3 W typical is active)",0.3),
("Kache IGZO tiers + hot tier small (A)",0.15),("Display engine + Event Overlay path (C25)",0.04),("Druid idle/2DKR compositing (A)",0.4),
("FOveros fabric ~0.1 Pbps battery rung at 10 fJ/bit (decided ladder)",1.0),("LP Island, LPNPU, GNA, sensing (C61, A)",0.1),("I/O + Killer keepalive (A)",0.25),("PMIC/VR quiescent (A)",0.15)]
t=0
for n,w in led: t+=w; print(f"  {w:5.2f} W  {n}")
print(f"  total {t:.2f} W vs V1 5.7 W -> margin {5.7-t:.2f} W")
print(f"  without ZAM proposals (active idle 6.4 W): {t-eff+6.4:.2f} W -> over by {t-eff+6.4-5.7:.2f} W")
