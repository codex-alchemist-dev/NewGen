"""Round 17 numbers: OX4 QRNG seed supply vs demand, OX3 gas-sensing power vs standby budgets.
Sources: IDQ Quantis QRNG chip specs (Aug 2023): IDQ250C2/C3 250 kbps entropy, 15 mW, 100 uW power-down, 2.5x2.5/3x3 mm;
IDQ20MC1 19.64 Mbps entropy, 75.88 mW. Bosch BME688 datasheet: ULP 0.09 mA, LP 0.9 mA, standard scan 3.96 mA,
continuous 12 mA (heater 9-12 mA at 320 C), sleep 0.15 uA, 3x3x0.93 mm. Others are ASSUMPTIONS."""
print("== OX4: QRNG as certified seed source for the kept per-domain TRNG+DRBG split")
seed_bits=512   # ASSUMPTION: 256-bit full-entropy seed, 2x raw oversampling for conditioning
for name,domains,reseed_hz in (("X9 laptop/workstation",32,1000),("Core Ultra",12,1000),("Atom phone",4,100)):
    d=domains*reseed_hz*seed_bits
    print(f" {name}: {domains} security domains x {reseed_hz}/s reseeds x {seed_bits} b = {d/1e6:.2f} Mbps")
print(" supply: IDQ250C-class 0.25 Mbps @ 15 mW; IDQ20MC1-class 19.64 Mbps @ 75.9 mW (off-the-shelf discrete chips, 2023)")
print(f" -> X9 demand {32*1000*512/19.64e6*100:.0f}% of one 20 Mbps-class source; phone demand {4*100*512/0.25e6*100:.0f}% of a 250 kbps source")
pool=4*1024*8   # ASSUMPTION 4 KB entropy pool topped up on wake
t=pool/0.25e6
print(f" phone duty-cycle: fill a 4 KB pool in {t*1000:.0f} ms at 15 mW = {15e-3*t*1000:.1f} mJ per wake; 100 uW power-down")
print("== OX3: gas array power vs standby budgets (1.8 V)")
pack_wh=18.5    # V1 Atom phone pack (round 7)
for mode,mA in (("ULP (BME688)",0.09),("LP (BME688)",0.9),("standard scan",3.96),("continuous",12.0)):
    mw=mA*1.8; day=mw*24/1000
    print(f" {mode:14s} {mw:6.2f} mW = {mw/10*100:5.1f}% of a 10 mW phone standby budget (PH1) ; {day*1000:6.1f} mWh/day = {day/pack_wh*100:.2f}% of an 18.5 Wh pack")
print(" -> ULP fits always-on; LP for an alarm mode costs ~1.6 mW (~16 % of PH1 standby); standard/continuous only on demand or on charger.")
