"""PSM round 4: cold-boot and resume timelines (all figures PROPOSED; CALC on EST steps).
Run: python3 round4_timeline.py  -> round4-cold-boot.png, round4-resume.png
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def gantt(rows, title, unit, fname, marks):
    fig, ax = plt.subplots(figsize=(11, 0.42 * len(rows) + 1.6))
    for i, (label, start, dur, color) in enumerate(rows):
        ax.barh(i, dur, left=start, color=color, edgecolor="none", height=0.6)
        ax.text(start + dur, i, f"  {label}", va="center", fontsize=8.5)
    for k, (x, text) in enumerate(marks):
        ax.axvline(x, color="#c0392b", lw=1.2, ls="--")
        ax.text(x, -0.8 - 0.75 * k, " " + text.replace("\n", " "), color="#c0392b", fontsize=8.5, ha="left", va="center")
    ax.set_ylim(len(rows) - 0.4, -1.0 - 0.75 * len(marks))
    ax.set_yticks([])
    ax.set_xlabel(unit); ax.set_title(title, fontsize=11, loc="left", pad=10)
    ax.set_xlim(0, max(s + d for _, s, d, _ in rows) * 1.45)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    fig.tight_layout(); fig.savefig(fname, dpi=150); plt.close(fig)

PSM, FW, HW, DSP, IN = "#34495e", "#2980b9", "#27ae60", "#8e44ad", "#d35400"
# Cold boot, milliseconds. Flash read and SHA3-384 hash stream together.
t = 0.0; rows = []
def step(label, dur, color, start=None):
    global t
    s = t if start is None else start
    rows.append((label, s, dur, color))
    if start is None: t = s + dur
    return s + dur
step("PSM always-on regulator soft-start (0.10)", 0.10, PSM)
step("Reset release, oscillator settle (0.02)", 0.02, PSM)
step("OTP / fuse sense (0.02)", 0.02, PSM)
step("Crypto self-tests (0.20)", 0.20, PSM)
step("Entropy start-up test, 1,024 samples (0.10)", 0.10, PSM)
step("Key vault unwrap (0.10)", 0.10, PSM)
fw0 = t
step("Firmware read, ~4 MB xSPI at 400 MB/s, hashed in stream (10.0)", 10.0, FW)
step("LMS verify, ~6 images (0.30)", 0.30, FW)
step("HWTD director cores powered (0.02)", 0.02, HW)
lp = step("LP Island powered; first instruction", 0.02, HW)
kb = step("IO tile powered + I3C keyboard address (0.12)", 0.12, IN, start=lp)
disp = step("Display tile powered + iDP link training (≤1.0)", 1.0, DSP, start=lp)
step("NewGen panel cold power-on, from T0 in parallel (≤5)", 5.0, DSP, start=0.0)
gantt(rows, "Cold boot, power applied to first instruction / first keypress / first pixel (EST, Fast-Fetch off)",
      "milliseconds from power applied", "round4-cold-boot.png",
      [(lp, f"LP Island\n{lp:.1f} ms"), (kb + 0.05, f"keypress\n{kb:.1f} ms"), (disp, f"first pixel\n{disp:.1f} ms")])

# Resume from standby, microseconds, measured from the wake event at the IO tile.
rows = []; t = 0.0
step("Wake detect in IO tile always-on input domain (1)", 1, IN)
step("HWTD wake decision (0.1)", 0.1, HW)
w = t
step("LP Island regulator up (20)", 20, HW)
step("Cached measurement HMAC check (5), in parallel", 5, PSM, start=w)
step("LPE core state restore (50)", 50, HW)
res = t
step("Key event to app handler, core awake (9)", 9, IN)
acc = t
step("Display wake from Deep, in parallel from the key (115)", 115, DSP, start=1)
gantt(rows, "Resume from standby: wake event to first instruction, first keypress accepted, first line on screen (EST)",
      "microseconds from the key reaching the IO tile", "round4-resume.png",
      [(res, f"resume\n{res:.0f} µs"), (acc, f"key accepted\n{acc:.0f} µs"), (116, "first line on screen 116 µs")])
print(f"cold: LP {lp:.2f} ms, keypress {kb:.2f} ms, first pixel {max(disp,5.0):.2f} ms; resume {res:.1f} us, key accepted {acc:.1f} us")
