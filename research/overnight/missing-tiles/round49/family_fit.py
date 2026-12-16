"""Round 49: per-family fit for the live items (rank_all.out after r41), refreshing round 1's 09-PER-FAMILY-FIT.
Families from V1 SKU pages (09-PER-FAMILY-FIT header table): Atom (A), Atom Ultra (P): no ZAM, no Kache, no compute tiles, LPNPU+GNA, phone.
Core 500 (C): 0 compute tiles, ZAM, Kache 0.5-3 GB, HNPU+LPNPU. Core i500 (I): 1 compute tile, DDR6/LPDDR6X, Kache 1-4 GB,
NO HNPU/LPNPU (GNA only), Druid only, V8 HB. Core Ultra (U): ZAM, Kache, HNPU+LPNPU, 0-1 E1080. Xeon X7/X9: ZAM+DDR6, QAT/DSA/IAA/DLB/UPI, 2 kW dock.
Symbols: F fit, P partial, - no. Order: Atom, Atom Ultra, Core 500, Core i500, Core Ultra, Xeon."""
R={ # id: (fits, reason)
"TH2":("FFFFFF","DTS + HWTD on every family; dock use on X9/HB SKUs"),
"B1":("FFFFFF","tags ride ECC on LPDDR6X/DDR6 too; chipkill trade (Q17) only where ZAM"),
"MF4":("FFFFFF","PSM on every family; needs Q22 NVM"),
"AUD1":("FFFFFF","Klangkerne + GNA on every family"),
"ST4+ST5(+B3)":("FFFFFF","PSM keys + I/O storage path everywhere (UFS on Atom)"),
"XB6":("FFFFFF","Killer S1 + Klangkerne everywhere"),
"A3+MF1":("FFPFFF","Core i500 has no HNPU/LPNPU, so NPU known-answer tests drop to GNA only"),
"PW5+PH5":("FFFFFP","batteries everywhere; Xeon brownout matters only undocked"),
"G1":("FFPPPP","phones first; laptops optional (V1 Killer S1 has no GNSS)"),
"DBG1":("FFFFFF","FOveros 2.0 timestamp on every package"),
"A2":("FFFFFF","LP Island on every SKU (V1)"),
"A9":("FFFFFF","IPU on every family"),
"TH4":("--PFFF","needs a fan: none in phones; Core 500 tablets mostly fanless"),
"P1":("--F-FF","integrity for ZAM; Atom/i500 use conventional DRAM with TME-MK (P1's MAC table still possible, lower value)"),
"AUD2(+XB5)":("FFFPPP","phones/tablets have the small speakers; laptops partial"),
"D1":("FFFFFF","2DKR + display engine everywhere"),
"CAM3-4":("FFFPFF","i500 is a value laptop (webcam-class); others carry the IPU creator path"),
"PH1-Z":("--FPFF","06E-M ZAM retention: ZAM families; i500 gets TCSR on DDR6 only"),
"PH2":("FFPPPP","UFS 5.0 inline hashing is Atom's storage; laptops use NVMe (same idea, less gain)"),
"P2":("FFF-FF","needs the LPNPU; Core i500 has it disabled"),
"ST3":("----PF","only TB-class memory SKUs (X9 2 TB); Core Ultra top ZAM SKUs partial"),
"R1":("FFFPPP","radio tail energy matters most on phones/tablets"),
"B5":("FFFPPP","iSIM where 5G is a selling point; V1 lists 5G on every family"),
"PH3+TH3":("FFFPPP","skin limits bind phones/tablets; laptops partial"),
"ST1b":("---F--","only the 97 Druid-only SKUs (i500 is Druid only)"),
"D4":("FFFFFP","NPU saliency: i500 has no NPU (GNA-only fallback, partial at best); Xeon partial (creator modes off)"),
"C1(+H4)":("--FFFF","needs Kache tiers; Atom/Atom Ultra have no Kache"),
"XB4":("----PF","Hexa RAW needs CAM1 or a TB6-class link; creator laptops"),
"PW3+PW4":("FFFPPP","charge-aware AFFINITY: phones first"),
"PW1":("---FFF","dual-EPR input for 100 W+ laptops"),
"B6=AUD3":("FFFPPP","haptics: phones/tablets"),
"P3":("FPF-FF","HNPU partitions: needs an HNPU (Atom: LPNPU only, partial; i500 none)"),
"H1":("--F-FF","ZAM row-grain: ZAM families only"),
"R1-R7":("PPPPPF","full bundle on Xeon; poison + scrub everywhere"),
"B4=U1+T1+F1":("FFFPPP","UWB/Thread/NFC: phones/tablets first"),
"PH1":("FF----","phone-tier standby budget: Atom/Atom Ultra"),
"R2":("FFFFFF","Killer S1 Full MLO on every family"),
"DSP3":("FFFFFF","display engine everywhere"),
"CAM1":("FFFPPP","in-chassis camera ports: phones/tablets; laptops partial"),
"A5":("PPPPPF","DLB is Xeon on V1; other families via tile-tech C1 task rings (Q2)"),
"A7":("PPPPFF","XR pose: Core Ultra/Xeon drive headsets; phones partial (A2 IMU yes, full VIO no)"),
"CAM5":("FFFPFF","video denoise: i500 has no LPNPU and no HNPU, so IPU neural fabric only"),
"C7":("FFFFFF","flop retention on 04A/14A-E tiles everywhere; needs Q22 NVM"),
"XB2":("----PF","XCD-LED display-stream encode: creator/workstation"),
"H2":("FF-F--","LPDDR6-PIM: only families without ZAM (Atom, Atom Ultra, i500)"),
"A4+PW2":("---PPF","48 V into the package: 2 kW dock SKUs; HB laptops partial"),
"ST2":("----PF","near-storage filter: workstation first"),
"DSP1":("FF----","one-lane iDP Lite: phone panels"),
"P4":("----PF","UCIe partner port: Xeon first (Q4)"),
"D2":("FFFFFF","2DKR layers everywhere"),
"A1":("-----F","Xeon accelerators home tile (Q3)"),
"C3":("-----F","photonic external I/O: Xeon only (Q3)"),
"A8":("-----F","100-400 GbE RDMA: Xeon; others keep V1 2.5GbE"),
}
merged={"TH1=tile-tech T4":"T4","C10=tile-tech I2":"I2","C9=W1 (=tile-tech W1)":"W1","XB1=tile-tech DS1+DS2":"DS1/DS2","C5=tile-tech Z3":"Z3","C4=tile-tech IO3":"IO3"}
sym={"F":"●","P":"◐","-":"–"}
L=["| ID | Atom | Atom Ultra | Core 500 | Core i500 | Core Ultra | Xeon | Why |","|---|---|---|---|---|---|---|---|"]
cnt=[0]*6
for k,(f,why) in R.items():
    L.append(f"| {k} | "+" | ".join(sym[c] for c in f)+f" | {why} |")
    for i,c in enumerate(f):
        if c=="F": cnt[i]+=1
L.append("\nFull-fit counts (of %d live items): "%len(R)+", ".join(f"{n} {c}" for n,c in zip(["Atom","Atom Ultra","Core 500","Core i500","Core Ultra","Xeon"],cnt)))
L.append("Merged (see tile-tech): "+", ".join(f"{k.split('=')[0]} -> {v}" for k,v in merged.items()))
out="\n".join(L); open('round49/family_fit.out','w').write(out+"\n"); print(out[-600:])
