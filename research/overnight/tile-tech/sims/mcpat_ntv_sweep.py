#!/usr/bin/env python3
"""Whisper NTV (E1) check with McPAT 1.3: ARM A9 (small in-order-ish core, closest stock config to an always-on core) at 22 nm LOP devices.
Sweeps (Vdd, f). McPAT scales dynamic energy with Vdd^2 and leakage with Vdd; frequency is our input (it does not model NTV delay),
so f(V) uses an alpha-power law fit (alpha 1.5, Vth 0.32 V), normalised to 2 GHz at 0.8 V (22 nm LOP nominal). McPAT refuses Vdd < 0.75x nominal ("User defined Vdd is too low"), so true NTV (~0.35-0.45 V) is outside the tool. Output: energy per cycle (dynamic+leak)."""
import re, subprocess, os
src=open("/opt/arch/mcpat/ProcessorDescriptionFiles/ARM_A9_2GHz.xml").read()
def fV(V,Vth=0.32,a=1.5): return 2000*((V-Vth)**a/V)/((0.8-Vth)**a/0.8)
print(f"{'Vdd':>5} {'f MHz':>7} {'dyn W':>7} {'leak W':>7} {'pJ/cycle':>9} {'rel E':>6}")
base=None
for V in (0.8,0.75,0.7,0.65,0.6):
    f=fV(V)
    x=src.replace('<param name="core_tech_node" value="40"/>','<param name="core_tech_node" value="22"/>\n\t\t<param name="vdd" value="%.3f"/>'%V)
    x=re.sub(r'(name="target_core_clockrate" value=")\d+',r'\g<1>%d'%f,x)
    x=re.sub(r'(name="clock_rate" value=")\d+',r'\g<1>%d'%f,x)
    x=re.sub(r'(<component id="system.core0" name="core0">)',r'\1\n\t\t\t<param name="vdd" value="%.3f"/>'%V,x)
    open("/tmp/mp/a9.xml","w").write(x)
    out=subprocess.run(["/opt/arch/mcpat/mcpat","-infile","/tmp/mp/a9.xml","-print_level","1","-opt_for_clk","0"],capture_output=True,text=True).stdout
    m=re.search(r"Total Cores.*?Subthreshold Leakage = ([\d.]+) W.*?Gate Leakage = ([\d.]+) W.*?Runtime Dynamic = ([\d.]+) W",out,re.S)
    if not m: print(V,"parse fail"); continue
    leak=float(m[1])+float(m[2]); dyn=float(m[3]); e=(dyn+leak)/(f*1e6)*1e12
    base=base or e
    print(f"{V:5.2f} {f:7.0f} {dyn:7.3f} {leak:7.3f} {e:9.1f} {e/base:6.2f}",flush=True)
