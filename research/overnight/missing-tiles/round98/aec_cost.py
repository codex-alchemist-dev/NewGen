# Round 98: consistent multichannel AEC cost per mic x speaker pair (16 kHz voice band, 256 ms tail = 4096 taps)
fs=16000; taps=4096; pj=2.0  # A: 2 pJ/MAC (round 57)
td=2*taps*fs/1e6                       # time-domain NLMS: filter + update, MMAC/s per pair
# partitioned-block FDAF: block 256, 16 partitions, 257 bins, filter+update ~2 complex MACs = 8 real MACs per bin-partition
fd=16*257*8/256*fs/1e6                 # MMAC/s per pair (FFTs shared per mic/ref, ~+20 %)
fd*=1.2
print(f"per pair: FDAF {fd:.1f} MMAC/s, time-domain NLMS {td:.0f} MMAC/s")
for name,m,s in (("phone",3,2),("594H",4,4),("X9",4,6)):
    p=m*s
    print(f"{name:6s} {m}x{s}={p:2d} pairs: {p*fd*pj*1e-3:.2f}-{p*td*pj*1e-3:.1f} mW")
