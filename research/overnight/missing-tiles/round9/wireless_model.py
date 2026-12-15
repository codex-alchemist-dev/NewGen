"""Round 9 wireless estimates. A = my assumption, G = public/V1 figure. Proposed only."""
import math
c=3e8
print("== NTN (LEO direct-to-device) ==")
v=7.56e3   # LEO orbital speed at ~600 km (G, physics)
for f in (2.0e9,1.6e9):
    print(f"f={f/1e9:.1f} GHz: max Doppler ~ +/-{v/c*f/1e3:.0f} kHz -> needs own-position + ephemeris pre-compensation (GNSS)")
for d in (600e3,1500e3):
    fspl=20*math.log10(4*math.pi*d*2e9/c)
    print(f"FSPL @2 GHz, {d/1e3:.0f} km: {fspl:.0f} dB  (vs ~120-130 dB terrestrial cell edge, A)")
print("UE PA: power class 3 = 23 dBm (G, 3GPP NTN reuses PC3) -> data rates ~kbps-low Mbps; messaging/voice-lite")
print()
print("== GNSS ==")
p_track=15e-3; p_batched=1.5e-3  # A: dual-freq L1/L5 continuous vs 10% duty batched
wh=18.5
for n,p in (("continuous",p_track),("batched 10%",p_batched)):
    print(f"GNSS {n}: {p*1e3:.1f} mW -> {p/10e-3*100:.0f}% of the PH1 ~10 mW standby budget")
print()
print("== UWB (802.15.4ab) ==")
e_range=25e-3*20e-3  # A: 25 mW for 20 ms per MMS ranging exchange (16 x 1 ms frags + overhead)
for hz in (1,10):
    print(f"ranging {hz} Hz: {e_range*hz*1e3:.2f} mW avg")
print("4ab link budget +18 dB (single MMS) to +30 dB vs 4z (G, ST/ABI white paper) -> range x8 to x30 in free space")
print(f"  free-space range factor: +18 dB -> x{10**(18/20):.1f}, +30 dB -> x{10**(30/20):.1f}")
print("Area: UWB transceiver ~1.5 mm2 on 14A-E incl. 2-3 Rx chains for AoA (A)")
print()
print("== Thread (802.15.4, 2.4 GHz) ==")
p_rx=5e-3*1.8  # A: 5 mA Rx at 1.8 V
print(f"Border-router always-listening: {p_rx*1e3:.0f} mW -> only on charger/laptop; sleepy-end-device on phone ~uW")
print("Area: 15.4 PHY/MAC shares the S1 2.4 GHz front-end, ~0.2 mm2 (A)")
print()
print("== Wi-Fi 8 (802.11bn UHR) ==")
print("Same peak PHY as Wi-Fi 7 (G: TechSpot). Gains are reliability/latency: Co-BF, Co-SR, dRU, UEQM, SMD roaming.")
print("V1 S1 = 5.8 Gbps/chip, 320 MHz, 4K-QAM, MLO; UHR is mostly MAC + a few PHY modes -> firmware+baseband rev, no new RF (A).")
