# ST3 hibernate time/energy: SLC cache then post-cache NAND rate (Tom's 9100 Pro 2TB: 12.9 GB/s in cache, 226 GB cache, 1.9 GB/s after)
P=40.0  # W during hibernate (r18, A)
def t(GB, fast, cache, slow):
    if GB<=cache: return GB/fast
    return cache/fast + (GB-cache)/slow
cases=[("V1 24 GB/s throughout (r18)",24,1e9,24),("V1 24 GB/s in cache, 226 GB cache, 1.9 after",24,226,1.9),("9100 Pro-class 12.9 / 226 / 1.9",12.9,226,1.9),("2 SSDs striped, V1 rate in cache (452 GB), 3.8 after",48,452,3.8)]
for GB,lab in ((2048,"full 2 TB"),(819,"Windows full hiberfile 40 %"),(410,"reduced/compressed ~20 %"),(64,"64 GB working set")):
    print(f"-- {lab}: {GB} GB")
    for name,f,c,s in cases:
        tt=t(GB,f,c,s); print(f"   {name:<52} {tt:7.0f} s  {tt*P/3600:5.2f} Wh")
print("PH1-Z (r114) 2 TB self-refresh at 10x: 0.13 W -> 1 Wh lasts ~7.7 h (vs 47 min at 1x)")
