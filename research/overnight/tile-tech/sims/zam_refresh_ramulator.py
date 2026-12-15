#!/usr/bin/env python3
"""ZAM refresh-vs-temperature check with Ramulator2 (HBM3 16Gb 8-hi as the closest JEDEC stand-in for an HB3DM/ZAM channel).
tREFI is divided by 1/2/4/8 to mimic temperature derating (<=85 C x1, 85-95 x2, 95-105 x4, 105-115 x8 per dossier 05).
Random 64 B accesses over 4 GB, 2:1 read:write, LoadStoreTrace saturating the controller. Metric: cycles to drain -> relative throughput."""
import sys, random, os
sys.path.insert(0,"/opt/arch/ramulator2/python")
import ramulator
from ramulator.dram.hbm3 import HBM3
N=int(os.environ.get("N","200000")); random.seed(1)
tr="/tmp/r2run/rand.trace"
if not os.path.exists(tr):
    with open(tr,"w") as f:
        for i in range(N):
            a=random.randrange(0,4<<30)//64*64
            f.write(("LD " if i%3 else "ST ")+hex(a)+"\n")
orig=HBM3._resolve_nREFI; origpb=HBM3._resolve_nREFIpb
def run(div, refresh):
    HBM3._resolve_nREFI=staticmethod(lambda t: orig(t)//div)
    HBM3._resolve_nREFIpb=staticmethod(lambda t,b,g,s: origpb(t,b,g,s)//div)
    fe=ramulator.frontend.LoadStoreTrace(clock_ratio=1, path=tr)
    d=HBM3(org_preset="HBM3_16Gb_8hi", timing_preset="HBM3_6400Mbps")
    rm={"none":ramulator.refresh_manager.NoRefresh,"allbank":ramulator.refresh_manager.AllBank}[refresh]()
    c=ramulator.controller.HBM34(dram=d, scheduler=ramulator.scheduler.FRFCFS(), refresh_manager=rm,
        row_policy=ramulator.row_policy.Open(), addr_mapper=ramulator.addr_mapper.RoBaRaCoCh())
    m=ramulator.memory_system.GenericDRAM(clock_ratio=1, controllers=[c], channel_mapper=ramulator.channel_mapper.CacheLineInterleave())
    s=ramulator.Simulation(fe,m); s.run()
    cs=s.stats["memory_system"]["controller"]
    return cs["cycles"], cs.get("avg_read_latency",float("nan"))
base,lat0=run(1,"none")
print(f"no refresh: {base} cycles, read lat {lat0:.1f}")
for div,label in [(1,"<=85C x1"),(2,"85-95C x2"),(4,"95-105C x4"),(8,"105-115C x8")]:
    cyc,lat=run(div,"allbank")
    print(f"REFab {label}: {cyc} cycles, throughput loss {100*(1-base/cyc):.1f}%, read lat {lat:.1f}", flush=True)
