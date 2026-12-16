"""Round 43: A2 sensor front end sized for all four dependents at once (G1, A7 + tile-tech R5-3, PH3+TH3, TH4).
V1: 599HF Supersaver 0.05 W 'assured minimum running power'; Darkmont min 0.18 W per core; GNA '<1 mW (always-on standby)'.
PH1 phone Connected Standby budget ~10 mW (r7). G1 batched GNSS ~1.5 mW at 10 % duty (r9). All per-op energies are (A)."""
E_INGEST=2e-9   # J per 6-axis IMU sample over I3C incl. FIFO (A)
E_FUSE=10e-9    # J per sample of 6-axis fusion on a small 06E hub core (A: ~2k ops x 5 pJ)
E_WAKE=1e-6     # J per hub wake from FIFO watermark (A)
E_ADC=50e-9     # J per thermistor conversion (A)
P_LEAK=50e-6    # W hub retention leakage, 256 KB 06E SRAM (A)
P_PDM=50e-6     # W PDM mic decimation (A)
def imu(rate,fuse,wakes): return rate*E_INGEST+(rate*E_FUSE if fuse else 0)+wakes*E_WAKE
cases={
 "Phone standby (IMU 50 Hz batched, 8 skin sensors @1 Hz, GNSS off)":
   P_LEAK+imu(50,False,1)+8*1*E_ADC,
 "Navigation (G1 10 % duty + IMU 100 Hz dead reckoning fused)":
   P_LEAK+imu(100,True,10)+8*E_ADC+1.5e-3,
 "XR / head-tracked audio (IMU 2 kHz fused for A7 + tile-tech R5-3)":
   P_LEAK+imu(2000,True,2000/8)+8*E_ADC,
 "Laptop fan masking (TH4: PDM mic into V1 GNA acoustic context, + skin)":
   P_LEAK+P_PDM+8*E_ADC+1e-3,
}
L=["# Round 43: A2 load with all dependents\n"]
for k,w in cases.items():
    L.append(f"{k}: {w*1e3:.3f} mW = {w/10e-3*100:.1f} % of PH1 10 mW, {w/0.05*100:.2f} % of V1 Supersaver 0.05 W")
a2_only=cases["XR / head-tracked audio (IMU 2 kHz fused for A7 + tile-tech R5-3)"]
L.append(f"\nWithout A2, 2 kHz IMU on an LPE core: core can't sleep between 0.5 ms samples -> >=0.18 W (V1 Darkmont min) = {0.18/a2_only:.0f}x the A2 figure")
L.append("Standby without A2 (LPE wakes at 50-200 Hz, 0.5-1 ms bursts, deep/ATOM-PHONE-GAP): 9-18 mW")
L.append("Area: 0.75 mm2 06E (r1 card), unchanged; the dependents add firmware and a FIFO, not silicon (A).")
out="\n".join(L); open('round43/a2_load.out','w').write(out+"\n"); print(out)
