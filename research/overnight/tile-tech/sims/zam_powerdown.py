# ZAM active power-down on battery (all stacks powered, never gated). Floorplan input: 0.80 W/stack active idle, 0.161 W/stack SR.
# A: split of the 0.80 W idle = DRAM core standby 0.40 + base die/ctrl 0.25 + PHY/link 0.15 (A)
core,base,phy=0.40,0.25,0.15
# precharge power-down: core ~15% of active standby (JEDEC-class IDD2P/IDD3N ratio ~0.1-0.2, A); base die clock-gated, retains state at ~20%; PHY keeps lock/bias at ~30% for fast exit
modes={"active idle (floorplan)":(1,1,1),"power-down, fast exit (DLL/PHY bias on)":(0.15,0.20,0.30),"power-down, slow exit (PHY bias off)":(0.12,0.15,0.08)}
exits={"active idle (floorplan)":0,"power-down, fast exit (DLL/PHY bias on)":7.5+10,"power-down, slow exit (PHY bias off)":7.5+500}
for m,(a,b,c) in modes.items():
    w=core*a+base*b+phy*c
    print(f"{m:42s}: {w:.3f} W/stack, x8 = {8*w:.2f} W; exit ~{exits[m]:.0f} ns (HWTD wake <100 ns)")
print("self-refresh (floorplan 0.161 W/stack): x8 = 1.29 W; exit ~tRFC+10 ns ~ 300-400 ns (A) -> Supersaver only; with 06E-M 10x retention 0.129 W total")
pd=core*0.15+base*0.2+phy*0.3
# Efficiency 5.7 W: light traffic. Option: battery interleave (2 hot stacks take traffic, 6 in power-down; all powered, address map changes, no data lost because capacity is untouched? -> data must be migrated or re-mapped; A: use stack-local page placement for new allocations)
for hot in (8,2,1):
    resid=0.9 if hot==8 else 0.99   # A: fraction of time a cold stack sits in PD between accesses
    w=hot*(0.8*0.3+pd*0.7) if hot<8 else 8*(0.8*(1-resid)+pd*resid)
    if hot<8: w+= (8-hot)*pd
    print(f"Efficiency mode, {hot} stack(s) taking light traffic: ZAM ~{w:.2f} W of the 5.7 W package")
