"""Druid V2 round 5: page figures (proposed; model estimates, not measurements). Run: python3 round5.py > results.txt
Inputs tagged [S] sourced, [A] assumed, [C] computed."""
# ---- PPW multipliers vs B390 (~39 W GPU) ----
B390_W = 39.0
BANDS = {"worst": 3.40, "median": 4.03, "best": 4.03 * (1.15 / 1.03) * 1.05}
# worst = conservative line (round 2); median = lead (round 4, worst-title chain); best = typical-title D4 (x1.15 vs floor 1.03)
# plus the 06E clock-mesh reserve x1.05 (uncounted elsewhere)
CURVE = {8: 52.3 / 97.6, 15: 81.8 / 97.6, 22: 1.0}          # [C] round3/stack_hwtd.py power curve, relative to 22 W
QHD = (1 / 1.778) ** 0.8                                     # [A] GPU-bound fps scales ~ pixels^-0.8; 1440p has 1.778x pixels
# ---- B390 1080p native fps, GPU near 38-40 W, ZenBook Duo [S] ----
TITLES = [
 ("Cyberpunk 2077", "Ultra", 47.7, "Notebookcheck"), ("Cyberpunk 2077", "Medium", 64, "PC Gamer"),
 ("Baldur's Gate 3", "Ultra", 44.6, "Notebookcheck"), ("Final Fantasy XV", "High", 54.1, "Notebookcheck"),
 ("Strange Brigade", "Ultra", 99.4, "Notebookcheck"), ("F1 25", "Ultra", 30.0, "Notebookcheck"),
 ("F1 25", "High", 92.0, "Notebookcheck"), ("F1 24", "Medium", 113, "PC Gamer"),
 ("Black Myth: Wukong", "Medium", 39, "PC Gamer"), ("Horizon Zero Dawn", "Original", 82, "PC Gamer"),
 ("Metro Exodus EE", "High", 49, "PC Gamer"),
]
CPU_BOUND = [("GTA V", "Highest", 45.1), ("Dota 2 Reborn", "Ultra", 111.8), ("X-Plane 11.11", "High", 41.2)]
def fps(b, band, W, qhd=False):
    return b * BANDS[band] * 22 / B390_W * CURVE[W] * (QHD if qhd else 1)
print("A. GAME FIGURE SHEET, D390 V2 (fps). worst / median / best")
print(f"   bands vs B390 PPW: " + ", ".join(f"{k} {v:.2f}x" for k, v in BANDS.items()) + f"; 1440p factor {QHD:.3f}")
rows = []
for t, p, b, src in TITLES:
    line = f"  {t} {p}"
    for qhd in (False, True):
        for W in (8, 15, 22):
            w, m, h = (fps(b, k, W, qhd) for k in ("worst", "median", "best"))
            rows.append((t, p, qhd, W, w, m, h))
    print(line, "| ".join(f"{'1440p' if q else '1080p'} {W}W {w:.0f}/{m:.0f}/{h:.0f}" for (_, _, q, W, w, m, h) in rows[-6:]))
import statistics as st
print("\n  Across the 11 GPU-bound runs, median band (fps):")
for qhd in (False, True):
    for W in (8, 15, 22):
        v = sorted(r[5] for r in rows if r[2] == qhd and r[3] == W)
        print(f"   {'1440p' if qhd else '1080p'} {W:>2} W: lowest {v[0]:.0f}, median {st.median(v):.0f}, highest {v[-1]:.0f}")
print("  CPU-bound (no GPU estimate): " + ", ".join(f"{t} ({b} fps on B390)" for t, _, b in CPU_BOUND))

# ---- B. XeSS 5.0 on Druid ----
print("\nB. XeSS SUPER RESOLUTION ON DRUID (XMX4E)")
A770_MS = 0.84          # [S] hwbusters: XeSS SR on Arc A770, 1080p Quality, 0.84 ms
A770_TOPS8 = 262.0      # [A] Arc A770 peak INT8 TOPS (512 XMX at 2.1 GHz class)
D_TOPS8 = 553 / 2       # [A] XMX4E INT8 = half the V1 INT4 figure
cost1080 = A770_MS * A770_TOPS8 / D_TOPS8
print(f"  XeSS SR cost at 1080p output: ~{cost1080:.2f} ms; 1440p ~{cost1080*1.778:.2f} ms; 4K ~{cost1080*4:.2f} ms (scales with output pixels) [C]")
# calibrate render-time scaling from B390: Cyberpunk Medium native 64 -> Quality 92 (PC Gamer), XeSS on B390 cost estimated
cb = A770_MS * A770_TOPS8 / 120.0     # [A] B390 GPU 120 TOPS taken as INT8
tn, tq = 1000 / 64, 1000 / 92
k_q = (tq - cb) / tn
print(f"  Calibration (B390 Cyberpunk Medium 64 -> 92 fps, XeSS cost ~{cb:.2f} ms): render time at Quality = {k_q:.3f} x native")
modes = {"Quality (1.5x)": k_q, "Balanced (1.7x)": k_q * ((1/1.7**2) / (1/1.5**2)) ** 0.69,
         "Performance (2.0x)": k_q * ((1/4) / (1/1.5**2)) ** 0.69}
print("  Cyberpunk 2077 Ultra 1080p, D390 V2 median band:")
for W in (8, 15, 22):
    n = fps(47.7, "median", W); t = 1000 / n
    s = ", ".join(f"{m} {1000/(t*k + cost1080):.0f} fps (+{(t/(t*k+cost1080)-1)*100:.0f}%)" for m, k in modes.items())
    print(f"   {W:>2} W: native {n:.0f} fps -> {s}")

# ---- C. Frame generation pacing ----
print("\nC. FRAME GENERATION (Xe-MFG 2.0, V1) PACED BY THE DISPLAY TILE (Xe-sync XS6)")
nat, x2, x3, x4 = 47.7, 83.5, 111.3, 121.5    # [S] Notebookcheck B390 Cyberpunk Ultra 1080p, XeSS 3 MFG
g_b = [(1000/(x/N) - 1000/nat) / (N - 1) for x, N in ((x2, 2), (x3, 3))]
print(f"  B390 measured cost per generated frame: {g_b[0]:.2f} / {g_b[1]:.2f} ms (x2 / x3); x4 at {x4} fps looks capped")
gen = sum(g_b) / 2 * 120.0 / D_TOPS8    # [A] scales with matrix throughput (B390 120 TOPS taken as INT8)
print(f"  Druid V2 cost per generated frame: ~{gen:.2f} ms")
base_n = fps(47.7, "median", 22); base_t = 1000 / base_n * k_q + cost1080
for N in (2, 3, 4):
    out = N * 1000 / (base_t + (N - 1) * gen)
    print(f"   22 W, XeSS Quality base {1000/base_t:.0f} fps, x{N}: {out:.0f} fps out, slot every {1000/out:.2f} ms")
LINE = 86.8e-9   # [S] Display D10 line period at 1200 Hz
print(f"  Slot error with hardware flip metering: <= one scan line, {LINE*1e9:.1f} ns (XS6). Software pacing today: ~0.5-2 ms jitter [A].")
print(f"  On a 240 Hz panel: x2 is the fit (paced to 4.167 ms slots); on 480 Hz: x4.")

# ---- D. Input-to-photon ----
print("\nD. INPUT-TO-PHOTON, Cyberpunk 2077 Ultra 1080p, D390 V2 at 22 W, median band")
HID, DIP = 0.0625, 0.035          # [S] 8 kHz poll; direct input path (2D Kanvas round 12)
CPU = 4.0                         # [A] game simulation + submit on Eventide CPU
QS_MID, PANEL = 0.833 / 2, 0.1    # [S] Quick Scan 0.833 ms full frame -> mid screen; [A] XCD-LED/OLED response
def ip(gpu_ms, extra=0.0): return HID + DIP + CPU + gpu_ms + extra + QS_MID + PANEL
n_ms = 1000 / fps(47.7, "median", 22)
cases = [("Native, XeLL (no queue), Quick Scan", ip(n_ms)),
         ("XeSS Quality, XeLL, Quick Scan", ip(base_t)),
         ("XeSS Q + MFG x2 interpolation (holds one base frame)", ip(base_t, base_t + gen)),
         ("XeSS Q + MFG x2 extrapolation (no held frame)", ip(base_t, gen)),
         ("Camera turn via late-warp engine (display tile, KEPT)", HID + DIP + 0.1 + QS_MID + PANEL)]
for n, v in cases: print(f"  {n}: {v:.1f} ms")
b_ms = 1000 / 47.7
classic = HID + 1.0 + CPU + b_ms + b_ms + 1000/60/2 + 5.0   # [A] B390 laptop today: 1 queued frame, 60 Hz scan to mid screen, 5 ms LCD
print(f"  Reference, B390 laptop today (native 47.7 fps, one queued frame, 60 Hz LCD): ~{classic:.0f} ms")
