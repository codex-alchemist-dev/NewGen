"""SoRT V2 energy-per-step model (round 2). All inputs are estimates, listed here.
Run: python3 energy_model.py"""
BLOCK_S = 128/48000          # 2.67 ms
STEPS_PER_PATH = 42          # V1: 96M steps/s * 2.67 ms / 6,144 paths
V1_PATHS = 6144              # per cluster per block
TE_BUDGET_W = 0.210          # V1 TE peak per cluster

# pJ per bit by where a node lives (estimate ranges -> mid used)
PJ_BIT = {"L0": 0.02, "S5": 0.05, "bLLC": 0.5, "DRAM": 4.0}
NODE_BITS = {"uncompressed": 256*8, "compressed": 80*8}  # BVH8: ~256 B raw; Ylitie et al. HPG 2017 compressed 8-wide node = 80 B
LOGIC_PJ = {"fp32_boxes": 20.0, "quant_boxes": 6.0}      # 8 box tests + stack/control + amortized leaf tests

def step_pj(node, logic, mix):
    fetch = sum(frac*NODE_BITS[node]*PJ_BIT[lvl] for lvl, frac in mix.items())
    return fetch + LOGIC_PJ[logic], fetch

cases = [
 ("A  V1 memory model (every node from bLLC), raw nodes, FP32", "uncompressed","fp32_boxes", {"bLLC":1.0}),
 ("B  no S5: bLLC every step, compressed nodes, quantized boxes", "compressed","quant_boxes", {"bLLC":1.0}),
 ("C  S5 + per-core L0, raw nodes, unsorted (L0 50/S5 45/bLLC 5)", "uncompressed","fp32_boxes", {"L0":.5,"S5":.45,"bLLC":.05}),
 ("D  S5 + L0 + coherence sorting, raw nodes (70/28/2)", "uncompressed","quant_boxes", {"L0":.7,"S5":.28,"bLLC":.02}),
 ("E  S5 + L0 + sorting + compressed nodes (80/19/1)", "compressed","quant_boxes", {"L0":.8,"S5":.19,"bLLC":.01}),
 ("A' Atom without S5 (nodes from DRAM), compressed", "compressed","quant_boxes", {"DRAM":1.0}),
]
print(f"{'case':66s} {'pJ/step':>8s} {'fetch':>7s} {'Gsteps/s':>9s} {'paths/blk':>10s} {'x V1':>6s}")
for name,node,logic,mix in cases:
    e,f = step_pj(node,logic,mix)
    sps = TE_BUDGET_W/(e*1e-12)
    paths = sps*BLOCK_S/STEPS_PER_PATH
    print(f"{name:66s} {e:8.0f} {f:7.0f} {sps/1e9:9.2f} {paths:10,.0f} {paths/V1_PATHS:6.1f}")
print("\nV1 denominators: 210 mW / 96e6 = %.0f pJ/step ; 210 mW / 2.44e9 = %.0f pJ/step" % (0.210/96e6*1e12, 0.210/2.44e9*1e12))

print("\nSensitivity to bLLC energy (0.1 / 0.5 / 1.0 pJ/bit):")
for b in (0.1,0.5,1.0):
    PJ_BIT["bLLC"]=b
    row=[]
    for name,node,logic,mix in cases[:5]:
        e,_=step_pj(node,logic,mix); row.append(f"{name[:2].strip()}={TE_BUDGET_W/(e*1e-12)*BLOCK_S/STEPS_PER_PATH/V1_PATHS:5.1f}x")
    print(f"  {b} pJ/bit: "+"  ".join(row))
