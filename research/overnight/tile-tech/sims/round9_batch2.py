# Round 9 batch 2: analytic checks (+ one trace sim for K3). A = assumption.
import random, math, collections, heapq
print("== K3 Belady-trained replacement: trace sim, 3 mixes, cache 4096 lines ==")
def trace(n,kind,seed=1):
    r=random.Random(seed); out=[]
    if kind=="zipf":
        N=40000; w=[1/(i+1)**0.9 for i in range(N)]; cw=[];s=0
        for x in w: s+=x; cw.append(s)
        import bisect
        for _ in range(n): out.append(bisect.bisect(cw,r.random()*s))
    elif kind=="scan+hot":
        i=0
        for _ in range(n):
            if r.random()<0.5: out.append(r.randrange(2000))
            else: out.append(100000+i%12000); i+=1
    else: # loop larger than cache
        for k in range(n): out.append(k%5000)
    return out
def lru(t,C):
    d=collections.OrderedDict(); h=0
    for a in t:
        if a in d: h+=1; d.move_to_end(a)
        else:
            d[a]=1
            if len(d)>C: d.popitem(last=False)
    return h/len(t)
def opt(t,C):
    nxt=[0]*len(t); last={}
    for i in range(len(t)-1,-1,-1): nxt[i]=last.get(t[i],1<<60); last[t[i]]=i
    cache={}; heap=[]; h=0
    for i,a in enumerate(t):
        if a in cache: h+=1
        elif len(cache)>=C:
            while True:
                nn,b=heapq.heappop(heap); nn=-nn
                if b in cache and cache[b]==nn: del cache[b]; break
        cache[a]=nxt[i]; heapq.heappush(heap,(-nxt[i],a))
    return h/len(t)
for k in ("zipf","scan+hot","loop"):
    t=trace(200000,k); print(f"  {k:9s}: LRU {lru(t,4096)*100:5.1f}%  Belady(OPT) {opt(t,4096)*100:5.1f}%")
print("  (published Hawkeye/Mockingjay learned policies recover ~30-60% of the LRU->OPT gap)")

print("== A2 Hot-State Handoff (Solar Eclipse) ==")
for kb,bw in ((64,256),(512,256)):
    print(f"  move {kb} KB warm state at {bw} B/clk over shared L2/Kache: {kb*1024/bw:.0f} clk = {kb*1024/bw/6e9*1e9:.0f} ns at 6 GHz (slot ~1 ms A)")
print("== B3 Continual Flow ROB ==")
print("  CFP precedent (Srinivasan ASPLOS'04): 128-entry ROB + slice buffer ~ behaves like 1-2k window on misses; big-core ROB 512->effective ~2k without 4x CAM area")
print("== C2 Loop Lock (Venusmont) ==")
for fe in (0.2,0.3):
    print(f"  front end {fe*100:.0f}% of core energy, gated during locked loops (A 60% residency): -{fe*0.6*100:.0f}% core energy on loop code")
print("== D1 ISA-uniform UHE (AVX-512 on 256-bit datapath) ==")
print("  double-pumped 512-bit = half peak FLOP/clk of native but same ISA; precedent Zen 4. Area +~5-8% for 512-bit regs/masks (A)")
print("== T1 Two-Speed Foresight ==")
print(f"  LPNPU predictor 50k MAC per decision x 1k decisions/s = {50e3*1e3/1e9*1e3:.0f} MMAC/s -> ~{50e3*1e3*0.5e-12*1e6:.0f} uW at 0.5 pJ/MAC; director applies table in <10 ns")
print("== T3 Context Vault ==")
for kb in (4,16):
    print(f"  {kb} KB per thread context x 10k switches/s = {kb*1e4/1e3:.0f} MB/s per core (trivial); vault 372 cores x 4 ctx x {kb} KB = {372*4*kb/1024:.1f} MB")
print("== L1/L2 Island retention SRAM + mailbox ==")
print("  256 KB retention at ~0.5 mW/MB (A, low-V retention) = 0.13 mW; fits Supersaver floor")
print("== K2 Kache Lanes ==")
print("  4 GB / 64 B = 67M lines; way-partition 16-32 ways -> 3-6% quota steps; set-sampling monitors <0.1% area (precedent Intel CAT/MBA)")
print("== Z1 IGZO Cool Stack vs decided 06E-M ==")
print("  alternative only; decided 06E-M kept (C29 shows 10x retention removes refresh cliff); IGZO DRAM density ~3-4x below DRAM today (A) -> 2 TB not reachable; keep as note")
print("== Z3-Z7 + R3-3 ZAM base-die logic ==")
for mm2 in (2,5):
    print(f"  stack cores {mm2} mm2 per base die x 8 = {8*mm2} mm2 of 06E base area; base die 13.84x12 = 166 mm2 -> {mm2/166*100:.1f}% each")
print("  bulk zero at 5.3 TB/s/stack internal: 2 GB zeroed in ~0.4 ms/stack without crossing the fabric")
print("  inline compression 1.46-2.84x (C15) multiplies effective capacity/BW; QoS classes = arbitration table only")
print("== E2 Gaze-Stage Render Map ==")
# CRT-VR stages: fovea ~5% area full res, mid 25% at 1/4, edge 70% at 1/16 (A)
s=0.05+0.25/4+0.70/16; print(f"  shading cost {s*100:.0f}% of full-res -> {1/s:.1f}x fewer shaded px")
print("== E3 frame-deadline DVFS ==")
for slack in (0.2,0.4):
    v=(1-slack)**0.5 if False else None
    f=1-slack; e=f**2  # A: V ~ f near nominal -> E ~ V^2
    print(f"  {slack*100:.0f}% frame slack -> run at {f*100:.0f}% f, dynamic energy ~{e*100:.0f}% (−{(1-e)*100:.0f}%)")
print("== N4 MX / ternary on HNPU ==")
for name,b in (("MXFP4",4.25),("MXFP6",6.25),("ternary 1.58",1.6)):
    print(f"  {name}: 70B weights {70e9*b/8/1e9:.0f} GB")
print("== N5 Loihi Lane ==  spiking always-on keyword/gesture ~0.1-1 mW (precedent Loihi 2, Akida); fits Supersaver")
print("== N6 802.11bf sensing ==  CSI at 100 Hz on an associated link: radio already on; added DSP ~1-5 mW (A)")
print("== N7/N8 GNA analog front-end ==  analog MFCC/filterbank ~10-50 uW (precedent: analog FE KWS chips) vs ~0.5-1 mW digital")
print("== I1 IPU PCIe tether ==")
for mp,fps,bits in ((50,120,12),(200,30,14)):
    print(f"  {mp} MP @{fps} {bits}-bit RAW: {mp*1e6*fps*bits/1e9:.0f} Gbps")
print("== I2 event lane ==  1 Gev/s x 32 bit = 32 Gbps peak, typical 10-100 Mev/s")
print("== B1' JPEG AI ==  decoder ~200-300 kMAC/px (A, JPEG AI CfP class) -> 4K = ~2.5 TMAC per image; HNPU/XMX-class needed, not a fixed codec")
print("== B3' genlock ==  shared trigger <1 us skew vs frame 8 ms: trivial")
print("== DS1 Puretone mapper ==  4K@240 x 6 primaries x ~20 ops = {:.0f} Gop/s per pipe".format(3840*2160*240*6*20/1e9))
print("== DS2 foveated transport ==  stages above -> link payload {:.0f}% of full".format(s*100))
print("== S2 Live Proxy ==  re-decimate destroyed geometry: 576k voxels/30 m (dossier) updated at 60 Hz = 35M voxel/s: trivial")
print("== S3 Motion Cue ==  dITD/dθ gain per source x 64 sources x 48k = 3 MMAC/s: trivial")
print("== S4 Room Fit ==  sweep + 4 mics, 1-2 s measurement, fit 8-band absorption: offline")
print("== F2/F4/R3-5 ==  spare colours: 1 spare per 16 lanes = 6% ring area; topology profiles = routing table swap <1 us")
print("== F5 comb standby seed ==  keep a seed laser at 1-5 mW (A) vs full comb ~1-2 W: fits 0.5 W floor only at ≤5 mW")
