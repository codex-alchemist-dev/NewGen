# Round 35: Killer S1 power vs physical limits (proposed, research only)
# V1: "~800-1200 mW (full 8x8 MIMO, dual chip)", "~120 mW (low-latency mode)", idle <50 mW, 11.5 Gbps combined.
import math
chains=8
def ledger(tx_dbm_chain, pa_eff, tx_duty, rx_chain_mW, adc_mW):
    p_rf=chains*1e-3*10**(tx_dbm_chain/10)
    tx=p_rf/pa_eff*tx_duty
    rx=chains*(rx_chain_mW+adc_mW)*1e-3*(1-tx_duty)
    return p_rf,tx,rx
# ADC per chain: 320 MHz -> 2x oversampled I/Q, 11 ENOB for 4K-QAM, Walden FoM 10 fJ/step (state of art, assumption)
fs=640e6; adc=2*10e-15*2**11*fs*1e3
print(f"ADC per chain (I+Q, 11 ENOB, 640 MS/s, 10 fJ/step): {adc:.0f} mW")
cases=[("RX-heavy download (TX duty 10%), 17 dBm/chain, PA 8%",17,0.08,0.10),
       ("upload 5 Gbps (TX duty 60%), 17 dBm/chain, PA 8%",17,0.08,0.60),
       ("upload + uplink beamforming: -9 dB/chain (8-chain array gain), PA 8%",8,0.08,0.60),
       ("upload + beamforming + backoff-efficient PA (Doherty+DPD 25%)",8,0.25,0.60)]
for n,dbm,eff,duty in cases:
    prf,tx,rx=ledger(dbm,eff,duty,60,adc)
    tot=tx+rx+0.15   # +0.15 W baseband/MAC/Killer engine for 11.5 Gbps (assumption ~13 pJ/bit)
    print(f"{n:72s} RF {prf*1e3:5.0f} mW  TX {tx:5.2f} W  RX {rx:5.2f} W  total {tot:5.2f} W  {'within' if tot<=1.2 else 'over'} V1 0.8-1.2 W")
print(f"\nEnergy/bit at 1.2 W / 11.5 Gbps = {1.2/11.5e9*1e12:.0f} pJ/bit")
