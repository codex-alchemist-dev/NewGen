#!/usr/bin/env python3
"""Sweep CACTI 7 over SRAM sizes. Usage: cacti_sweep.py [tech_um] [sizes_MB...]
Writes one cfg per size from cacti's cache.cfg template and prints area / access time / energy / leakage.
CACTI 7's smallest built-in node is 22 nm (0.022); anything smaller is an extrapolation you do yourself."""
import re, subprocess, sys, os, tempfile
CACTI = os.environ.get("CACTI_DIR", "/opt/arch/cacti")
tech = float(sys.argv[1]) if len(sys.argv) > 1 else 0.022
sizes = [float(s) for s in sys.argv[2:]] or [0.125, 1, 4, 16, 64]
tpl = open(f"{CACTI}/cache.cfg").read()
def setp(t, key, val):
    return re.sub(rf"^-{re.escape(key)}.*$", f"-{key} {val}", t, count=1, flags=re.M)
print(f"{'MB':>7} {'area mm2':>9} {'access ns':>9} {'cycle ns':>9} {'rd nJ':>8} {'leak mW':>9}")
def area(out):
    m = re.search(r"height x width \(mm\):\s*([\d.]+) x ([\d.]+)", out)
    return f"{float(m[1])*float(m[2]):.3f}" if m else "nan"
for mb in sizes:
    t = tpl
    t = setp(t, "size (bytes)", int(mb * 1024 * 1024))
    t = setp(t, "technology (u)", tech)
    t = setp(t, "associativity", 16)
    t = setp(t, "UCA bank count", 8 if mb >= 4 else 1)
    t = re.sub(r'^-cache type.*$', '-cache type "ram"', t, flags=re.M)  # plain SRAM scratch, no tags
    t = re.sub(r'^-Print level.*$', '-Print level (DETAILED, CONCISE) - "CONCISE"', t, flags=re.M)
    f = tempfile.NamedTemporaryFile("w", suffix=".cfg", delete=False); f.write(t); f.close()
    out = subprocess.run(["./cacti", "-infile", f.name], cwd=CACTI, capture_output=True, text=True).stdout
    g = lambda pat: (re.search(pat, out) or [None, "nan"])[1]
    print(f"{mb:7.3f} {area(out):>9} "
          f"{g(r'Access time \(ns\):\s*([\d.]+)'):>9} {g(r'Cycle time \(ns\):\s*([\d.]+)'):>9} "
          f"{g(r'Total dynamic read energy per access \(nJ\):\s*([\d.]+)'):>8} {g(r'Total leakage power of a bank \(mW\):\s*([\d.]+)'):>9}")
