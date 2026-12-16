# Round 21: R15-1 on Atom/phone Connected Standby (missing-tiles PH1 ~10 mW total, no HWTD line). A = assumption.
root_x9=(31,50)   # mW, R15-1 event-driven root on X9 light load (C73)
print(f"R15-1 root as sized for X9 light load: {root_x9[0]}-{root_x9[1]} mW = {root_x9[0]/10:.0f}-{root_x9[1]/10:.0f}x the whole PH1 10 mW standby")
# Atom: 1 director core (decided). Connected Standby: nothing to schedule between wakes.
dir_active=10e-3   # W, A: Atom-size director clocked
wake_ctrl=30e-6    # W, A: always-on wake controller in PSM/LP Island (RTC + IRQ aggregator), uW-class
retention=0.0      # 06E FE NV flops (Francis kept) -> 0 W hold
for name,rate,busy in (("modem DRX 1.28 s",1/1.28,100e-6),("A2 batches (r43) ~4/s",4,50e-6),("push notifications 12/h",12/3600,2e-3)):
    print(f"  wake source {name}: {rate*busy*dir_active*1e6:.2f} uW")
avg=wake_ctrl+retention+ (1/1.28*100e-6 + 4*50e-6 + 12/3600*2e-3)*dir_active
print(f"R21-1 director deep sleep avg: {avg*1e6:.0f} uW = {avg/10e-3*100:.1f}% of PH1")
print("Wake from NV-flop retention: power-up + restore ~1-10 us (A). <100 ns decisions apply once awake; in standby nothing is latency-critical (A2/GNA buffer events).")
print(f"X9 lid-closed Supersaver (nothing running): R15-1 31-50 mW -> R21-1 ~{avg*1e3:.2f} mW for the root")
