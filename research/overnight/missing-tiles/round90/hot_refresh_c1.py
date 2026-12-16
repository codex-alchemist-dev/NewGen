# Round 90: hot-Kache IGZO refresh + scrub vs C1's Kache KV bandwidth (A: Kache 10 TB/s, C1 deep dive)
bits=12*2**30*8*576/512          # 12 GB incl. check bits
KBW=10e12                         # B/s Kache (floorplan budget used by C1)
cases=[("85 C bin",0.035,0.76),("95 C bin",0.020,0.46),("weak cell 95 C (r88 100 s/0.55)",0.00182,0.0457),("weak cell worst (100 s/0.7, 95 C)",0.000575,0.0132)]
print("case | busy % of subarrays (min-max over row 10-30 ns, 512-1024 b/row, 256 KB-1 MB subarrays) | scrub GB/s, % of 10 TB/s | C1 2.05x becomes")
for name,tr,S in cases:
    busy=[]
    for t_row in (10e-9,30e-9):
        for bpr in (1024,512):
            for sub in (256*1024*8,1024*1024*8):
                nsub=bits/sub; rows_s=bits/bpr/tr
                busy.append(rows_s*t_row/nsub)
    lo,hi=min(busy),max(busy)
    scrub=bits/8/S; sp=scrub/KBW
    loss_hi=hi+sp                 # unhidden: every refresh/scrub slot blocks a KV read
    print(f"{name:36s} | {100*lo:6.3f}-{100*hi:6.2f} % | {scrub/1e9:7.1f} GB/s, {100*sp:5.2f} % | {2.05*(1-loss_hi):.2f}x unhidden worst")
