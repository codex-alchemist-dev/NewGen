"""HNPU V2 (per-tile) figure model. Every output is an estimate for PROPOSED items.
Run: python3 hnpu_v2_model.py   (prints all figures used in the V2 docs and deck)"""
import json

# ---- V1 tile facts (HNPU page) ----
TOPS = {"INT2": 256, "INT4": 180, "INT8": 120, "FP8": 96, "BF16": 48, "FP16": 48, "FP32": 12}
CORES, SRAM_MB = 32, 32
UTIL = 0.70                      # sustained MAC utilisation assumed for GEMM-heavy work
# ---- carried from the earlier NPU work (re-checked here) ----
W8B_GB = 4.04                    # Llama 3.1 8B W4A8 weights incl. scales
GOP_TOK_8B = 16.0                # 2 x 8.0 B MACs per token
PORT_TBS = 1.0                   # ZAM Direct port
PASS_OVH_MS = 0.35               # sync + sampling + tree bookkeeping per pass (earlier model)

def spec_toks(tau, tree, port=PORT_TBS, w=W8B_GB, ovh=PASS_OVH_MS, tops=TOPS["INT4"]):
    read = w / port               # ms (GB / TB/s)
    comp = tree * GOP_TOK_8B / (tops * UTIL) # ms (GOP / TOPS)
    return tau / ((max(read, comp) + ovh) / 1e3)

out = {}
# 1. LLM, single user, published tau (EAGLE-3 Llama 3.1 8B, BF16 target, tree 60)
out["8B_tree60_T0_bf16"] = spec_toks(6.23, 60)
out["8B_tree60_T0_w4a8"] = [spec_toks(6.23 * f, 60) for f in (0.85, 0.95)]
out["8B_tree30_T0_w4a8_fit"] = [spec_toks(6.23 * 0.852 * f, 30) for f in (0.85, 0.95)]
out["8B_tree30_T1_w4a8_fit"] = [spec_toks(4.92 * 0.852 * f, 30) for f in (0.85, 0.95)]
out["8B_no_spec"] = spec_toks(1.0, 1)

# 2. Agent batching: B streams share one weight read; KV (FP4, 4k ctx) read per stream
KV_GB_4K = 32 * 2 * 8 * 128 * 0.5 * 4096 / 1e9 * 1.0625   # layers*KV*heads*dim*FP4 bytes*ctx, +scales
def batch_toks(B, ctx_scale=1.0):
    read = (W8B_GB + B * KV_GB_4K * ctx_scale) / PORT_TBS
    comp = B * GOP_TOK_8B / (TOPS["INT4"] * UTIL)
    return B / ((max(read, comp) + PASS_OVH_MS) / 1e3)
out["kv_gb_per_stream_4k"] = KV_GB_4K
out["agents"] = {B: round(batch_toks(B)) for B in (1, 4, 8, 16, 32)}

# 3. MoE: gpt-oss-20b, MXFP4, ~3.6 B active params/token
ACT_GB = 3.6e9 * 4.25 / 8 / 1e9
out["gptoss20b_active_gb"] = ACT_GB
out["gptoss20b_no_spec"] = 1e3 / (ACT_GB / PORT_TBS + PASS_OVH_MS)

# 4. Moonshot: Model Stack (3D DRAM hybrid-bonded on the HNPU)
STACK_TBS, STACK_PJ = 16.0, 0.10      # assumed
def stack_case(tree, tau, ovh=0.05):
    read = W8B_GB / STACK_TBS
    comp = tree * GOP_TOK_8B / (TOPS["INT4"] * UTIL)
    t = max(read, comp) + ovh
    passes = 1e3 / t
    p_read = passes * W8B_GB * 8e9 * STACK_PJ * 1e-12   # W
    p_comp = 7.0 * min(1.0, comp / t) + 0.5           # W: 7 W at full MAC duty + idle
    return dict(tree=tree, tau=tau, tok_s=round(passes * tau), W=round(p_read + p_comp, 1),
                mJ_tok=round((p_read + p_comp) / (passes * tau) * 1e3, 2))
out["model_stack"] = [stack_case(1, 1.0), stack_case(4, 2.8), stack_case(8, 3.6)]
ZAM_PJ = 0.57
p_zam = (1e3 / (W8B_GB / PORT_TBS)) * W8B_GB * 8e9 * ZAM_PJ * 1e-12
out["headline_W"] = 7.0 + p_zam
out["headline_mJ_tok"] = out["headline_W"] / 1000 * 1e3   # W / (1,000 tok/s) -> mJ per token

# 5. Gaming: XeSS 5.0 upscale and XeLL Pro+ edge regen (op counts ASSUMED: 4 kMAC per input pixel)
KMAC_PX = 4000
def xess_ms(in_px, tops=TOPS["INT8"], cores=CORES):
    return in_px * KMAC_PX * 2 / (tops * cores / CORES * UTIL * 1e12) * 1e3
out["xess_1080to4k_ms_full"] = xess_ms(1920 * 1080)
out["xess_1440to4k_ms_full"] = xess_ms(2560 * 1440)
out["xess_1080to4k_ms_16cores"] = xess_ms(1920 * 1080, cores=16)
out["band_latency_ms_1080to4k_16bands"] = xess_ms(1920 * 1080) / 16
strip_px = 3840 * 2160 * 0.05 / 4      # 5% border strip, regenerated at input resolution
out["edge_regen_ms_4cores"] = xess_ms(strip_px, cores=4)
out["frame_io_MB_1080to4k"] = (1920 * 1080 * 16 + 3840 * 2160 * 8) / 1e6

# 6. Transcription: Whisper large-v3-turbo (809 M; encoder ~635 M, 1,500 frames per 30 s)
enc_top = 2 * 635e6 * 1500 / 1e12
dec_top_per_chunk = 2 * 172e6 * 100 / 1e12         # ~100 text tokens per 30 s chunk
chunk_ms = (enc_top + dec_top_per_chunk) / (TOPS["INT8"] * UTIL) * 1e3
out["whisper_chunk_ms_int8"] = chunk_ms
out["whisper_hour_s"] = chunk_ms * 120 / 1e3
out["whisper_x_realtime"] = 30e3 / chunk_ms

# 7. Image generation (TFLOP per image ASSUMED from public UNet/VAE counts)
def img_s(tflop, mode="FP8"): return tflop / (TOPS[mode] * 0.5)
out["sdxl_turbo_512_1step_s"] = img_s(1.7 + 1.25)
out["sdxl_1024_4step_s"] = img_s(4 * 6.7 + 5.0)

# 8. Efficiency rungs (carried) and ternary
out["ternary_w_gb_8b"] = 8.0e9 * 1.58 / 8 / 1e9 * 1.05
out["ternary_no_spec"] = 1e3 / (out["ternary_w_gb_8b"] / PORT_TBS + PASS_OVH_MS)
# ternary weights run on the INT2 (W2A8) path at 256 TOPS; pick the best tree (tau scaled from the tree-30 fit)
TAU = {8: 3.6, 16: 4.2, 30: 6.23 * 0.852 * 0.85}
out["ternary_spec_best"] = max((round(spec_toks(t, n, w=out["ternary_w_gb_8b"], tops=TOPS["INT2"])), n) for n, t in TAU.items())

# self-checks
assert 700 < out["8B_tree60_T0_bf16"] < 820          # matches the published-tau 779 figure
assert out["8B_tree30_T0_w4a8_fit"][1] > 1000
assert out["agents"][16] > out["agents"][1]
assert out["xess_1080to4k_ms_full"] < 1.2            # inside V1's 0.5-1.2 ms window
assert out["model_stack"][1]["W"] < 14.0             # inside V1 turbo

# 9. Core 500 "low-power configuration" HNPU sizing (V1 SKU pages: 16-36 TOPS INT2)
#    4 matrix cores (same 04A core as the full tile), clock set from the Vmin ladder.
C500_CORES = 4
RUNGS = {"0.25V": (110 / 256, 0.93 / 110), "0.45V": (1.0, 7.0 / 256), "0.50V": (282 / 256, 9.5 / 282)}  # (clock vs nominal, W per TOPS)
c500 = {}
for sku_tops in (16, 24, 32, 36):
    nominal = C500_CORES * 8
    rung = "0.25V" if sku_tops <= nominal * RUNGS["0.25V"][0] + 2 else ("0.45V" if sku_tops <= nominal else "0.50V")
    W = sku_tops * RUNGS[rung][1] if rung != "0.25V" else sku_tops * RUNGS["0.25V"][1]
    w4 = sku_tops * 180 / 256
    best = max((round(spec_toks(t, n, port=p, tops=w4)), n, p) for n, t in {1: 1.0, 4: 2.8, 8: 3.6}.items() for p in (0.5, 1.0))
    c500[sku_tops] = dict(rung=rung, W=round(W, 2), w4a8_tops=round(w4), best_8B=best)
# area: 7.1 mm2 tile = ~4.0 mm2 SRAM (32 MB) + ~3.1 mm2 cores/fabric -> per core ~0.097 mm2
c500["area_mm2"] = round(C500_CORES * 3.1 / 32 + 8 * 4.0 / 32 + 0.3, 2)   # 4 cores + 8 MB + fixed
c500["copilot_plus_with_lpnpu"] = 16 + 88 >= 40
out["core500"] = c500
assert c500["area_mm2"] < 2.5 and c500[36]["W"] < 1.5
print(json.dumps(out, indent=1, default=lambda x: round(x, 3)))
