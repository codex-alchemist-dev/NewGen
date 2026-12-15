# Round 9 batch 1: analytic checks for proposals that had none. A = assumption.
import math
print("== K4 Still Kache: 4 GB Kache kept in Supersaver (V1 floor 0.5-5 W) ==")
for mwmb in (1,10):  # A: HD SRAM retention leakage mW/MB at low V
    print(f"  SRAM 4096 MB at {mwmb} mW/MB: {4096*mwmb/1e3:.1f} W  (whole floor is 0.5 W)")
# IGZO 2T0C: refresh once per ~1-10 s (A), 0.5 fJ/bit write (A)
bits=4096*8*2**20
for t in (1,10):
    print(f"  IGZO tiers refresh every {t} s: {bits*0.5e-15/t*1e3:.1f} mW")
print("  -> only the IGZO tiers can hold Kache warm on battery; SRAM hot tier must flush to IGZO on entry")

print("== E1 Live GPU handoff E1080 -> Druid at a frame boundary ==")
px=3840*2160
state=px*32 + px*8*3   # G-buffer ~32 B/px + 3 swap/history targets 8 B/px (A)
for bw in (1e12,10.5e12):
    print(f"  {state/1e6:.0f} MB over {bw/1e12:.1f} TB/s: {state/bw*1e3:.2f} ms (frame at 120 Hz = 8.33 ms)")
print("  resources in shared ZAM need no copy: only on-die caches/bin buffers flush (~tens of MB) -> <0.1 ms")

print("== D2 per-core LDO rails on LP Island ==")
for vin,vout in ((0.80,0.60),(0.80,0.70),(0.80,0.75)):
    print(f"  LDO {vin}->{vout} V: efficiency {vout/vin*100:.0f}%")
print("  -> LDO only wins when cores sit within ~50-100 mV of the shared rail; use as trim, not as DVFS")

print("== A3 Razor guardband reclaim (Solar Eclipse) ==")
# published Razor/Intel resilient: 10-20% V margin removed (precedent: Razor ISCA'03/'08, Intel resilient ckts)
for dv in (0.05,0.10):
    print(f"  remove {dv*100:.0f}% V guardband: dynamic energy -{(1-(1-dv)**2)*100:.0f}%, or ~+{dv*100*1.5:.0f}% f at same V (A: f~V^1.5 near nominal)")

print("== IO1 PCIe 7.0 x16 ==")
gts=128; print(f"  {gts} GT/s PAM4 x16: ~{gts*16/8*0.97:.0f} GB/s per direction (FLIT ~97%)")
print("== IO3 CXL dock memory latency ==")
for hop in (170,250):
    print(f"  CXL.mem load ~{hop} ns + cable/retimer ~20 ns vs ZAM ~100 ns (A): {hop+20} ns -> tier-2 capacity, not bandwidth")

print("== N3 prefill on HNPU, decode in ZAM ==")
# 8B model, 4k prompt: prefill FLOPs 2*8e9*4096
pf=2*8e9*4096
for tops in (100e12,500e12):
    print(f"  prefill 4k tokens 8B: {pf/1e12:.0f} TFLOP at {tops/1e12:.0f} TOPS eff -> {pf/tops*1e3:.0f} ms")
print("  decode 8B INT4 at 1 TB/s near-ZAM: ~250 tok/s (4 GB/token pass); compute-bound prefill vs BW-bound decode split is sound")

print("== S5 Sweet Spot Follow (crosstalk cancellation) ==")
taps=512; fs=48000
print(f"  2x2 CTC filters {taps} taps, update per head pose: {4*taps*fs/1e6:.0f} MMAC/s; head-tracked via camera at 60 Hz")

print("== A3' Ember Link (copper always-on path) ==")
for pj in (1,2):
    print(f"  1 Gbps control traffic at {pj} pJ/bit copper: {1e9*pj*1e-12*1e3:.0f} mW (vs photonic laser+ring floor if lit)")

print("== F3 Comb Clock ==")
print("  Kerr comb line spacing locked to a reference: fs-class jitter (precedent: comb clock distribution <10 fs);")
print("  at 5 GHz period 200 ps, 10 fs = 0.005% UI -> removes clock-tree jitter budget (~1-2 ps on electrical trees)")

print("== DS4 iDP-O optical display link ==")
for w,h,hz,b in ((7680,4320,240,30),(3840,2160,1000,30)):
    print(f"  {w}x{h}@{hz} {b} bpp raw: {w*h*hz*b/1e9:.0f} Gbps")
