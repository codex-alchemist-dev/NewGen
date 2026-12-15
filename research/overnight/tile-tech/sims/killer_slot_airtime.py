# Killer S1 W4 check: airtime and jitter for a 1 kHz competitive-game uplink on Wi-Fi 7/8.
pre=44e-6   # HE/EHT PPDU preamble+training ~40-50 us (A, typical)
sifs=16e-6; ack=44e-6; payload=120*8; rate=574e6  # 2x2 MCS11 80 MHz approx (A)
pkt=pre+payload/rate+sifs+ack
print(f"per-packet airtime {pkt*1e6:.0f} us; 1 kHz -> {pkt*1e3*100:.1f}% airtime")
# contention: EDCA AC_VO backoff 0..3 slots x 9 us, plus waiting behind one max-length neighbour TXOP (up to ~2.5-5 ms) (A)
for txop in (0.0,2.5e-3,5e-3):
    print(f"worst wait behind a {txop*1e3:.1f} ms neighbour TXOP: {(txop+3*9e-6+pkt)*1e3:.2f} ms")
print("with rTWT / 802.11bn coordinated service period: wait bounded by SP spacing, e.g. 1 ms grid -> <=1 ms jitter, no neighbour TXOP overlap inside the SP")
