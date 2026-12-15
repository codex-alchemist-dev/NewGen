# C1 LLM Context Engine: decode bandwidth/energy model (order of magnitude).
# Inputs: V1 ZAM 6 TB/s effective; V2-kept ZAM 1.2 pJ/bit and FOveros 2.0 ~0.08 pJ/bit (V1 hub).
models={'8B GQA':(32,8,128,8e9),'70B GQA':(80,8,128,70e9)}
ZAM_BW=6e12; E_ZAM=1.2e-12; E_FAB=0.08e-12
def kv_bytes_per_tok(L,H,D,bits): return 2*L*H*D*bits/8
for name,(L,H,D,P) in models.items():
    w=P*0.5  # INT4 weights
    for ctx in (8_000,32_000,128_000):
        for kvbits,keep,label in ((16,1.0,'FP16 KV, no engine'),(4,1.0,'4-bit KV'),(4,0.2,'4-bit + keep 20% (evict)')):
            kv=kv_bytes_per_tok(L,H,D,kvbits)*ctx*keep
            per_tok=w+kv
            tps=ZAM_BW/per_tok
            mj=per_tok*8*(E_ZAM+E_FAB)*1e3
            print(f"{name:8s} ctx {ctx:>7,} {label:26s} KV {kv/1e9:6.2f} GB  read/token {per_tok/1e9:6.2f} GB  ~{tps:6.0f} tok/s  {mj:6.1f} mJ/token memory energy")
    print()
