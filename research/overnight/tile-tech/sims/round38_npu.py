# Round 38: HNPU / LPNPU / GNA vs physical limits (proposed, research only). Model shapes = public 13B-class (40 layers, d=5120), assumptions.
print("HNPU efficiency (V1 ladder at ~8 W sustained): INT2 %.0f, INT4 %.1f, INT8 %.1f TOPS/W" % (256/8,180/8,120/8))
L,d,heads=40,5120,40
for kvh,kvb,lab in ((40,2,"MHA FP16 KV"),(8,2,"GQA-8 FP16 KV"),(8,0.5,"GQA-8 INT4 KV")):
    per_tok=2*L*d*(kvh/heads)*kvb
    for ctx in (32768,131072):
        kv=per_tok*ctx
        w=13e9*0.5   # INT4 weights
        bytes_tok=kv+w
        print(f"13B {lab:14s} ctx {ctx//1024:4d}k: KV {kv/1e9:6.1f} GB; read/token {bytes_tok/1e9:6.1f} GB -> {bytes_tok*8*1.2e-12*1e3:6.0f} mJ/token from ZAM; at 1 TB/s {1e12/bytes_tok:5.1f} tok/s")
print("\nXeSS on HNPU: V1 model 32-48 MB INT2 'SRAM resident' vs 32 MB scratchpad -> up to 16 MB over")
for frac,lab in ((0,'fits'),(16e6,'48 MB model')):
    pass
print("  overflow 16 MB streamed per frame at 240 fps from ZAM: %.0f mW; from Kache SRAM: %.0f mW" % (16e6*8*240*1.2e-12*1e3, 16e6*8*240*0.1e-12*1e3))
print("LPNPU: 88 TOPS / 1.4 W = %.0f TOPS/W (digital SRAM CIM 36-89 TOPS/W INT8 published -> N1 route holds)" % (88/1.4))
