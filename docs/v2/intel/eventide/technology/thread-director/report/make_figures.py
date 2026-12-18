"""Figures for the Thread Director V2 report (Dec 18 2026). Values are copied
from v2-notes.md sections 3b-3h; nothing is recomputed here."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BG, INK, INK2, GRID = "#171C26", "#EFEFEF", "#9C9C9C", "#2A3140"
BLUE, ORANGE, AQUA = "#338CED", "#E76624", "#00A888"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "text.color": INK,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.edgecolor": GRID, "figure.facecolor": BG, "axes.facecolor": BG,
                     "savefig.facecolor": BG})


def clean(ax):
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)


# 1. Latency ladder (log scale), V2 items blue, V1/OS references grey
items = [("Island Reflex freeze (P11)", 4e-9, True), ("Island Reflex rail cut (P11)", 11e-9, True),
         ("HWTD decision (V1)", 100e-9, False), ("Sensor-to-cut, stretch (P9)", 0.16e-6, True),
         ("Sensor-to-cut, grounded (P9)", 0.31e-6, True), ("Tile power-cut (V1)", 1e-6, False),
         ("OS context switch", 50e-6, False), ("OS scheduler tick", 1e-3, False)]
fig, ax = plt.subplots(figsize=(13, 6.2), dpi=150)
y = np.arange(len(items))[::-1]
for yi, (n, v, v2) in zip(y, items):
    ax.barh(yi, v, color=BLUE if v2 else "#5B6475", height=0.55, left=1e-10)
    lab = f"{v*1e9:.0f} ns" if v < 1e-6 else (f"{v*1e6:.0f} µs" if v < 1e-5 else (f"{v*1e6:.0f} µs" if v < 1e-3 else "1 ms"))
    ax.text(v * 1.3, yi, lab, va="center", color=INK, fontsize=15)
ax.set_xscale("log"); ax.set_xlim(1e-9, 1e-2)
ax.set_yticks(y); ax.set_yticklabels([i[0] for i in items], fontsize=15, color=INK)
ax.set_xlabel("Time (log scale)")
ax.set_xticks([1e-9, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3])
ax.set_xticklabels(["1 ns", "10 ns", "100 ns", "1 µs", "10 µs", "100 µs", "1 ms"])
ax.grid(axis="x", color=GRID, lw=0.8); ax.set_axisbelow(True); clean(ax)
ax.tick_params(axis="y", length=0)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=BLUE, label="V2 (proposed)"), Patch(color="#5B6475", label="V1 / OS reference")],
          loc="upper right", frameon=False, labelcolor=INK)
fig.tight_layout(); fig.savefig("fig_latency.png"); plt.close(fig)

# 2. Gap to ideal on real code: HWTD vs OS tick
wl = ["Compile\n(3 × gcc cc1)", "Video encode 30 fps\n+ SQLite", "Lua script\n+ SQLite"]
hw, os_ = [0.01, 0.01, 0.02], [87.7, 11.1, 8.1]
fig, ax = plt.subplots(figsize=(13, 6.2), dpi=150)
x = np.arange(3); w = 0.36
ax.bar(x - w/2 - 0.01, hw, w, color=BLUE, label="HWTD V2")
ax.bar(x + w/2 + 0.01, os_, w, color=ORANGE, label="OS 1 ms tick")
for xi, a, b in zip(x, hw, os_):
    ax.text(xi - w/2, 2.0, f"{a:.2f}%", ha="center", color=INK, fontsize=15)
    ax.text(xi + w/2, b + 2.0, f"{b:.1f}%", ha="center", color=INK, fontsize=15)
ax.set_xticks(x); ax.set_xticklabels(wl, color=INK)
ax.set_ylabel("EDP gap to ideal (%)"); ax.set_ylim(0, 100)
ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True); clean(ax)
ax.legend(frameon=False, labelcolor=INK, loc="upper right")
fig.tight_layout(); fig.savefig("fig_gap_real.png"); plt.close(fig)

# 3. Forecast accuracy vs depth (hybrid predictor)
d = [1, 2, 5, 10, 20]
series = [("Video encode + SQLite (real)", [98.1, 96.7, 94.6, 92.9, 89.2], BLUE),
          ("Compile, 3 × gcc (real)", [87.9, 83.2, 79.2, 76.8, 75.1], ORANGE),
          ("Gaming, 60 fps (synthetic stress)", [81.9, 79.8, 76.0, 70.0, 59.5], AQUA)]
fig, ax = plt.subplots(figsize=(13, 6.2), dpi=150)
for n, v, c in series:
    ax.plot(d, v, color=c, lw=2.5, marker="o", ms=8)
    ax.text(20.6, v[-1], n, color=INK, va="center", fontsize=14)
ax.plot(d, [78.9, 76.1, 68.0, 54.2, 30.8], color="#5B6475", lw=2, ls="--", marker="o", ms=6)
ax.text(20.6, 30.8, "Gaming, persistence only", color=INK2, va="center", fontsize=14)
ax.set_xscale("log"); ax.set_xticks(d); ax.set_xticklabels(["0.1 ms", "0.2 ms", "0.5 ms", "1 ms", "2 ms"])
ax.set_xlim(0.9, 60); ax.set_ylim(20, 100); ax.set_ylabel("Forecast right (%)")
ax.set_xlabel("How far ahead")
ax.grid(color=GRID, lw=0.8); ax.set_axisbelow(True); clean(ax)
fig.tight_layout(); fig.savefig("fig_forecast.png"); plt.close(fig)

# 4. Metering error, 95th percentile
cases = ["Per rail,\nuntrimmed (round 4)", "Per rail,\ntrimmed (V2)", "SMT core per thread,\ntrimmed"]
vals = [3.27, 0.58, 3.85]
fig, ax = plt.subplots(figsize=(13, 6.2), dpi=150)
ax.bar(range(3), vals, 0.5, color=["#5B6475", BLUE, "#5B6475"])
for i, v in enumerate(vals):
    ax.text(i, v + 0.1, f"±{v:.2f}%", ha="center", color=INK, fontsize=16)
ax.axhline(1.0, color=ORANGE, lw=2, ls="--"); ax.text(2.45, 1.08, "±1% target", color=INK, ha="right")
ax.set_xticks(range(3)); ax.set_xticklabels(cases, color=INK); ax.set_ylim(0, 4.5)
ax.set_ylabel("Energy error, 95th percentile")
ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True); clean(ax)
fig.tight_layout(); fig.savefig("fig_metering.png"); plt.close(fig)
print("ok")


# 5. Round 11: OS-tick gap to ideal per family on real code (HWTD <=0.04% everywhere)
fams = ["Xeon / Ultra\n(all five classes)", "Core i500\n(UHP + DP)", "Atom, Atom Ultra,\nCore 500 (UHE + LPE)"]
wl = [("Compile", [87.7, 99.4, 0.1], BLUE), ("Video + SQLite", [11.1, 10.7, 0.0], AQUA),
      ("Lua + SQLite", [8.1, 6.4, 0.3], ORANGE)]
fig, ax = plt.subplots(figsize=(13, 6.2), dpi=150)
x = np.arange(len(fams)); w = 0.26
for j, (n, vals, c) in enumerate(wl):
    xs = x + (j - 1) * (w + 0.01)
    ax.bar(xs, vals, w, color=c, label=n)
    for xi, v in zip(xs, vals):
        ax.text(xi, v + 1.5, f"{v:.1f}%", ha="center", color=INK, fontsize=14)
ax.set_xticks(x); ax.set_xticklabels(fams, color=INK, fontsize=15)
ax.set_ylabel("OS 1 ms tick: EDP gap to ideal"); ax.set_ylim(0, 112)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True); clean(ax); ax.tick_params(axis="x", length=0)
ax.text(2, 40, "HWTD: 0.00–0.04%\non every family", ha="center", color=INK, fontsize=17, weight="bold")
ax.legend(frameon=False, loc="upper right", labelcolor=INK)
fig.tight_layout(); fig.savefig("fig_family.png"); plt.close(fig)


# 6. Round 12: Atom package-domain power per light workload (sim/gating_wake.py)
wls = ["Typing", "Video playback", "Scroll / browse", "Idle + notifications"]
pol = [("OS, deep states allowed", [4.98, 7.50, 5.42, 5.02], "#5B6475"),
       ("OS, held shallow during deadline work", [4.98, 39.19, 39.50, 5.02], ORANGE),
       ("HWTD + pre-wake", [4.98, 7.42, 5.42, 5.02], BLUE)]
fig, ax = plt.subplots(figsize=(13, 6.2), dpi=150)
x = np.arange(len(wls)); w = 0.26
for j, (n, vals, c) in enumerate(pol):
    xs = x + (j - 1) * (w + 0.01)
    ax.bar(xs, vals, w, color=c, label=n)
    for xi, v in zip(xs, vals):
        ax.text(xi, v + 0.8, f"{v:.1f}", ha="center", color=INK, fontsize=13)
ax.set_xticks(x); ax.set_xticklabels(wls, color=INK, fontsize=15)
ax.set_ylabel("Atom package power (mW)"); ax.set_ylim(0, 58)
ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True); clean(ax); ax.tick_params(axis="x", length=0)
ax.legend(frameon=False, loc="upper right", labelcolor=INK, fontsize=14)
fig.tight_layout(); fig.savefig("fig_wake.png"); plt.close(fig)
