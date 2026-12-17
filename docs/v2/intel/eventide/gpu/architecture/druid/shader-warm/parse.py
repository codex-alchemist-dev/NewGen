"""Parse AccelWattch reports for the cold-vs-warm launch test (runA: L1 flushed between launches, L2 kept; runB: nothing flushed).
Usage: python3 parse.py <dir containing runA/ runB/>"""
import re, sys
base = sys.argv[1] if len(sys.argv) > 1 else "."
CLK = 1132e6  # QV100 core clock in the tested config
for m in "AB":
    t = open(f"{base}/run{m}/accelwattch_power_report.log").read()
    cyc = [int(x) for x in re.findall(r"gpu_sim_cycle = (\d+)", open(f"{base}/run{m}/sim.log").read())]
    for i, k in enumerate(t.split("kernel_name =")[1:]):
        g = lambda n: float(re.search(rf"gpu_avg_{n},? = ([\d.e+-]+)", k).group(1))
        tot = lambda n: float(re.search(rf"gpu_tot_{n}, = ([\d.e+-]+)", k).group(1))
        T = cyc[i] / CLK
        e = (g("DCP") + g("L2CP") + g("NOCP")) * T
        print(f"run{m} launch {i+1}: {cyc[i]} cycles, L1D read misses {tot('DC_RM'):.0f}, L2 read hits {tot('L2_RH'):.0f}, "
              f"L2 read misses {tot('L2_RM'):.0f}, L1D+L2+NoC energy {e*1e6:.2f} uJ")
