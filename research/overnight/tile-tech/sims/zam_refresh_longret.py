#!/usr/bin/env python3
"""Round 6: ZAM refresh loss if 06E-M cells hold 10x JEDEC retention (C18 requirement): tREFI x10 then derated by temperature band."""
import sys
src=open("/mnt/project-files/research-overnight/tile-tech/sims/zam_refresh_ramulator.py").read().split("base,lat0=run(1")[0]
exec(src)
def runm(mult, div):
    HBM3._resolve_nREFI=staticmethod(lambda t: orig(t)*mult//div)
    HBM3._resolve_nREFIpb=staticmethod(lambda t,b,g,s: origpb(t,b,g,s)*mult//div)
    fe=ramulator.frontend.LoadStoreTrace(clock_ratio=1, path=tr)
    d=HBM3(org_preset="HBM3_16Gb_8hi", timing_preset="HBM3_6400Mbps")
    c=ramulator.controller.HBM34(dram=d, scheduler=ramulator.scheduler.FRFCFS(), refresh_manager=ramulator.refresh_manager.AllBank(),
        row_policy=ramulator.row_policy.Open(), addr_mapper=ramulator.addr_mapper.RoBaRaCoCh())
    m=ramulator.memory_system.GenericDRAM(clock_ratio=1, controllers=[c], channel_mapper=ramulator.channel_mapper.CacheLineInterleave())
    s=ramulator.Simulation(fe,m); s.run(); cs=s.stats["memory_system"]["controller"]; return cs["cycles"]
base=1350535
for div,label in [(1,"<=85C"),(2,"85-95C"),(4,"95-105C"),(8,"105-115C")]:
    cyc=runm(10,div); print(f"06E-M 10x retention, {label}: loss {100*(1-base/cyc):.1f}%",flush=True)
