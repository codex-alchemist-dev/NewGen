"""Round 18 numbers for the 10 lowest-confidence 'new' items. A = my assumption, G = sourced, V1 = V1 page."""
o=[]
p=lambda s:o.append(s)
# XB7 ruby thermometer vs thermistor behind the shell
q=500.0     # W/m2: ~5 W through ~100 cm2 of back shell (A)
t=1.0e-3; k=35.0   # 1 mm sapphire (A), k~35 W/mK (G, sapphire ~30-40)
p(f"XB7: gradient across 1 mm sapphire shell at {q:.0f} W/m2 = {q*t/k*1000:.1f} mK; ruby decay-time resolution at 300 K = +/-2.5 K (G, PMC7570664). Thermistor behind shell already reads skin to <0.02 K -> ruby adds nothing.")
# H2 Atom LPDDR6X decode, PIM
bw=10400e6*64/8   # V1 LPDDR6X-10400; 64-bit-class bus (A)
for name,gb in (("3B INT4",1.5),("8B INT4",4.0)):
    base=bw/(gb*1e9)
    for x in (2,4): p(f"H2 Atom {name}: LPDDR6X {bw/1e9:.0f} GB/s -> {base:.0f} tok/s; PIM {x}x internal -> {base*x:.0f} tok/s")
p("H2 energy: Samsung PIM claim ~70% energy saving (G, vendor); external LPDDR read ~4-5 pJ/bit (A) is the term removed.")
# C10 event sensor
ph1=10e-3
for lab,pw in (("GenX320 ULP",36e-6),("GenX320 active",3e-3)):
    p(f"C10 {lab}: {pw*1e3:.3f} mW = {pw/ph1*100:.2f}% of PH1 10 mW standby budget")
ev=1e6*4   # 1 Mev/s x 4 B (A)
p(f"C10 event stream at 1 Mev/s x 4 B = {ev/1e6:.0f} MB/s: a binner in front of the LPNPU, not a 2-4 mm2 neuromorphic core.")
# C5 power-matched ZAM PIM on X9
ext_bw=42e12; e_ext=1.2e-12+0.08e-12
P_ext=ext_bw*8*e_ext
for e_int in (0.3e-12,0.4e-12,0.6e-12):
    int_bw=P_ext/(8*e_int)
    p(f"C5 X9: external 42 TB/s costs {P_ext:.0f} W; power-matched internal read at {e_int*1e12:.1f} pJ/bit = {int_bw/1e12:.0f} TB/s ({int_bw/ext_bw:.1f}x); 70B INT4 decode {ext_bw/35e9:.0f} -> {int_bw/35e9:.0f} tok/s")
# C3 photonic I/O vs UPI
upi=24e9*20/8*4   # 24 GT/s x20 lanes x 4 links, one direction (V1 speed/links; x20 lanes = Intel UPI width, G)
for lab,tb in (("L200",32e12),("L200X",64e12)):
    p(f"C3 {lab}: {tb/8/2/1e12:.1f} TB/s per direction vs V1 UPI 4 links {upi/1e12:.2f} TB/s -> {tb/8/2/upi:.0f}x")
# ST3 hibernate time for big-memory SKUs
for lab,mem,ssd,pw in (("X9 full 2 TB ZAM",2000e9,24e9,40),("X9 64 GB in use",64e9,24e9,40),("Atom 48 GB",48e9,7e9,4)):
    s=mem/ssd; p(f"ST3 {lab}: hibernate {s:.1f} s at {ssd/1e9:.0f} GB/s; energy {s*pw/3600:.3f} Wh at {pw} W (A)")
sr=8*0.161
p(f"ST3 alternative: hold 8 ZAM stacks in self-refresh {sr:.2f} W (floorplan round 14) -> 1 Wh lasts {60/sr:.0f} min")
print("\n".join(o)); open("loop2_model.out","w").write("\n".join(o)+"\n")
