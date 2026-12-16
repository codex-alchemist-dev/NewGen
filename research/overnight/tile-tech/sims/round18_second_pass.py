# Round 18: second-pass loops on tiles that had only round 1 (GNA, Kache, Druid, LP Island). A = assumption.
print("== R18-1 GNA: VAD-gated mic array ==")
mic_lp=0.25e-3; mic_hp=0.6e-3; n=4   # A: digital MEMS mic low-power mode ~0.2-0.3 mW, high-perf ~0.6 mW (datasheet class)
print(f"  4 mics always-on high-perf: {n*mic_hp*1e3:.1f} mW; 1 mic low-power + analog VAD (~10 uW, precedent zero-power/analog VAD): {(mic_lp+10e-6)*1e3:.2f} mW")
print(f"  wake: VAD -> 3 more mics up in ~1-5 ms (A mic power-up), GNA keeps a 200 ms pre-roll ring from mic 1 so the wake word's start is not lost")
print(f"  vs V1 GNA idle <1 mW: array saving ~{(n*mic_hp-mic_lp-10e-6)*1e3:.1f} mW, bigger than the GNA's own idle")
print("== R18-2 Kache Schedule-Ahead Warmup (HWTD knows the next thread) ==")
for ws_mb in (1,4):
    lines=ws_mb*2**20/64
    cold=lines*100e-9/32   # A: ZAM ~100 ns, MLP 32
    warm=ws_mb*2**20/1e12  # from Kache/ZAM at ~1 TB/s streamed ahead
    print(f"  working set {ws_mb} MB: cold-start stall ~{cold*1e6:.0f} us; streamed ahead of the switch in {warm*1e6:.1f} us (HWTD decides <100 ns, slice ~1 ms)")
print("  benefit only on migrations / long-sleeping threads; precedent: Intel Thread Director hints + L2 prefetch; here the director issues the prefetch")
print("== R18-3 Druid Snapshot Resume (power-cut with fast wake) ==")
for st in (64,256):
    print(f"  Druid context {st} MB -> Kache IGZO tier at ~1 TB/s: save/restore {st*2**20/1e12*1e3:.2f} ms; IGZO hold ~uW")
print("  Druid hub '3W floor' -> power-cut + snapshot: resume < 1 frame at 120 Hz; makes TD page 'power-cut' compatible with hub 'always-on' feel")
print("== L1 cross-check: LP Island retention ==")
print("  Francis decided 06E gets ferroelectric NV flops (#6). L1 retention SRAM (0.13 mW, C57) can hold state in those NV flops instead: 0 W retention, restore ~ns-us. Pairs with missing-tiles C7 (MRAM/HZO flop retention on 04A/14A-E): one NV-flop story on all three nodes.")
