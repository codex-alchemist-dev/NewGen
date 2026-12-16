# Round 76: Start-here set on Core Xeon 500 (X9-597HX/598HK/599HKX, V1: 376 physical cores, 400 threads,
# UPI 24 GT/s x 4 links, TDX, SGX, TME-MK; FCLGA-Eventide-X socket; 1S-8S per V1 tech notes).
# ECC budget from round 40: 25 % redundancy = 128 spare bits per 64 B line = 112 chipkill check + 16 tags (exact fit).
# TDX (enclaive TDX docs): Cryptographic Integrity = 28-bit MAC per 64 B line + 1 TD-owner bit; Logical Integrity = TD-owner bit only.
spare=128; ck=112; tag=16; mac=28; own=1
print(f"chipkill {ck} + tags {tag} = {ck+tag} of {spare}: fits exactly; + TDX LI owner bit = {ck+tag+own} (1 over); + TDX CI MAC = {ck+tag+mac+own} (29 over)")
for extra in (0,1,29):
    red=(512+ck+tag+extra)/512-1
    print(f"  redundancy to fit +{extra:2d} bits: {red*100:.1f} % -> usable falls {(1-1.125/(1+red))*100:.1f} % vs SEC-DED 12.5 % baseline (2 TB -> {2048*1.125/(1+red):.0f} GB)")
lines_per_mac_line=512//(mac+own)
print(f"MAC table route: one 64 B MAC line covers {lines_per_mac_line} data lines; streaming hit {1-1/lines_per_mac_line:.1%}; no-cache extra traffic {(mac+own)/512*100:.1f} % of data")
for s in (1,2,4,8):
    cores=376*s; cs=74*cores/372
    print(f"MF1 {s}S: {cores} cores, {cs:.0f} core-s/day, {cs/0.2:.0f} scans/day")
upi=24e9*2   # (A) ~48 GB/s per link per direction
print(f"DBG1 8 GB/s over one UPI link (A ~{upi/1e9:.0f} GB/s) = {8e9/upi*100:.0f} % -> never stream trace over UPI; spill per socket, merge by timestamp")
print("note: V1 X9 = 376 physical cores; rounds 13-61 used 372 (MF1 numbers +1.1 %, no verdict changes)")
