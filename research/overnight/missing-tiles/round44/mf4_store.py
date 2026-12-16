"""Round 44: C7 MRAM store in the PSM for MF4 (signed RMA black box).
G: TSMC 16 nm eMRAM 'one-million cycle endurance', '20-year data retention at 150 C' (NXP release);
   TSMC 22 nm eMRAM bitcell 0.0456 um2, '1M cycle endurance for 1Mb data', '10 years retention at 150 C' (ISSCC 2020, SemiWiki).
V1: Tj max 105 C. ML-DSA-87 signature = 4,627 B (FIPS 204). Record sizes and rates are (A)."""
END=1e6; YEARS=10; T=YEARS*365*86400
rec={"MCA record":128,"health-log delta":64,"TH2 path R":16,"brownout event":32}
L=["# Round 44: MF4 store sizing\n"]
rates={ # records per day (A)
 "normal":{"MCA record":5,"health-log delta":24,"TH2 path R":10,"brownout event":1},
 "heavy (aging part, error-prone ZAM)":{"MCA record":2000,"health-log delta":96,"TH2 path R":50,"brownout event":20},
}
SIG=4627; BATCH_PER_DAY=24  # sign hourly batches, not each record (A)
for name,r in rates.items():
    bpd=sum(rec[k]*n for k,n in r.items())+SIG*BATCH_PER_DAY
    for S in (64*1024,256*1024):
        writes_per_cell=bpd*365*YEARS/S
        L.append(f"{name}: {bpd/1024:.1f} KB/day -> {S//1024} KB ring wears each cell {writes_per_cell:,.0f}x in {YEARS} y ({writes_per_cell/END*100:.2f} % of 1M); ring holds {S/bpd:.1f} days")
# storm: 1,000 MCA/s unthrottled
storm=1000*128
S=256*1024
L.append(f"\nError storm, 1,000 MCA/s unthrottled: {storm/1024:.0f} KB/s -> 256 KB ring wrapped every {S/storm:.1f} s and worn out in {END*S/storm/86400:.0f} days")
L.append("Fix (A): a storm keeps the first and last 16 records + per-source counters held in PSM SRAM, flushed to MRAM every 60 s into 16 rotating slots")
flush_writes_10y=365*YEARS*1440/16
L.append(f"With the fix, a storm adds 32 records once, and each counter slot sees {flush_writes_10y:,.0f} writes even if the storm ran for all {YEARS} years ({flush_writes_10y/END*100:.0f} % of 1M)")
# option B: no per-batch signatures in MRAM; the PSM signs at export over CSME (store is inside the PSM trust boundary)
for name,r in rates.items():
    bpd=sum(rec[k]*n for k,n in r.items())
    S=256*1024
    L.append(f"Sign-at-export, {name}: {bpd/1024:.2f} KB/day -> 256 KB ring holds {S/bpd:.0f} days, wear {bpd*365*YEARS/S:,.0f}x in {YEARS} y")
# area
cell=0.0456e-12; eff=0.5
for kb in (64,256,1024):
    a=kb*1024*8*cell/eff*1e6
    L.append(f"Area {kb} KB at 0.0456 um2/bit, 50 % array efficiency (A): {a:.3f} mm2")
L.append("Retention: rated 10-20 y at 150 C (G) vs V1 Tj max 105 C -> margin; the PSM tile is 14A-E, so it needs an MRAM BEOL module there (Intel showed STT-MRAM in 22FFL, IEDM 2018).")
out="\n".join(L); open('round44/mf4_store.out','w').write(out+"\n"); print(out)
