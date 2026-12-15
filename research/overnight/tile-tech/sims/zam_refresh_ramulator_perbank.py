import sys,runpy
sys.argv=["x"]
src=open("/mnt/project-files/research-overnight/tile-tech/sims/zam_refresh_ramulator.py").read()
src=src.split("base,lat0=run(1")[0]
exec(src)
import ramulator
cls=[getattr(ramulator.refresh_manager,n) for n in dir(ramulator.refresh_manager) if "PerBank" in n and "HBM34" in n.upper().replace("_","")] or [getattr(ramulator.refresh_manager,n) for n in dir(ramulator.refresh_manager) if "PerBank" in n]
print([c.__name__ for c in cls])
PB=cls[0]
def runpb(div):
    HBM3._resolve_nREFI=staticmethod(lambda t: orig(t)//div)
    HBM3._resolve_nREFIpb=staticmethod(lambda t,b,g,s: origpb(t,b,g,s)//div)
    fe=ramulator.frontend.LoadStoreTrace(clock_ratio=1, path=tr)
    d=HBM3(org_preset="HBM3_16Gb_8hi", timing_preset="HBM3_6400Mbps")
    c=ramulator.controller.HBM34(dram=d, scheduler=ramulator.scheduler.FRFCFS(), refresh_manager=PB(),
        row_policy=ramulator.row_policy.Open(), addr_mapper=ramulator.addr_mapper.RoBaRaCoCh())
    m=ramulator.memory_system.GenericDRAM(clock_ratio=1, controllers=[c], channel_mapper=ramulator.channel_mapper.CacheLineInterleave())
    s=ramulator.Simulation(fe,m); s.run(); cs=s.stats["memory_system"]["controller"]; return cs["cycles"],cs["avg_read_latency"]
base=1350535
for div in (1,2,4,8):
    cyc,lat=runpb(div); print(f"REFpb x{div}: loss {100*(1-base/cyc):.1f}%, read lat {lat:.1f}",flush=True)
