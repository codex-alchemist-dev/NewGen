# Round 8: which top-10 items matter off the dock (176 W adapter / battery)?
print("R4-5 IVR at 175 W:")
for eff in (0.88,0.97): print(f"  loss at {eff}: {175/eff-175:.1f} W")
I=175/0.75; print(f"  board VR path: {I:.0f} A, {I*I*50e-6:.1f} W loss over 50 uOhm  -> board VRs are fine undocked; IVR value off-dock = fast per-tile DVFS only")
print("F1 rings when parked for fast wake (rings must stay on resonance to wake in us):")
rings=31250
for name,mw in [("classic heaters 3.4 mW",3.4),("undercut 0.5 mW",0.5),("athermal + NV trim, bank servo only",62/rings)]:
    print(f"  {name:38s}: {rings*mw/1000:8.2f} W to keep all rings parked  (battery fabric budget ~1 W, Supersaver floor 0.5 W)")
print("N2 Draft&Verify energy per token, 8B INT4 assistant (4 GB) from Kache (~0.15 pJ/bit, A) / ZAM (1.2 pJ/bit, DEC):")
for src,pj in [("Kache",0.15),("ZAM",1.2)]:
    e=4e9*8*pj*1e-12*1e3
    print(f"  {src}: plain {e:.1f} mJ/token, tree verify (5.5 tok/pass, 1.16x) {e*1.16/5.5:.1f} mJ/token")
print("R2-IPU-1 1.25 GB as SRAM vs IGZO, idle leakage (A: modern HD SRAM 1-10 mW/MB retention leakage):")
for mwmb in (1,10): print(f"  SRAM at {mwmb} mW/MB: {1280*mwmb/1000:.1f} W idle  vs IGZO 2T0C ~uW (refresh 1x/s)")
