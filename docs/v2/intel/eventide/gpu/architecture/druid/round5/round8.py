"""Druid V2 round 8: band-raced rendering (D19) latency. Model estimates. Run: python3 round5/round8.py"""
HID, DIP, PANEL = 0.0625, 0.035, 0.1   # ms [S] 8 kHz poll, direct input path (2D Kanvas r12), [A] panel
BAND = 0.0065                           # ms [S] Display D15: block arrival to photon 5.6-6.5 us
QS_MID = 0.833 / 2                      # ms [S] Quick Scan full frame 0.833 ms, to mid-screen
def mid(t, b): return t * (1 - b / 2)   # band-local share b races; the rest must finish first [A]
print("Cyberpunk 2077 Ultra 1080p, 22 W, XeSS Quality, Xe-MFG x4 extrapolation")
CPU, base, gen, b = 4.0, 6.13, 1.30, 0.6   # [A] CPU; [C] round 7 base render and per-generated-frame cost; [A] band-local share
for label, g in (("generation time counted before the real frame (round 7 basis)", 3 * gen),
                 ("XeLL just-in-time start: generation finishes before the input is sampled", 0.0)):
    old = HID + DIP + CPU + base + g + QS_MID + PANEL
    new = HID + DIP + CPU + mid(base, b) + g + BAND + PANEL
    print(f"  {label}: {old:.1f} ms -> {new:.1f} ms with band racing")
print("\nEsports (Valorant / CS2 class), 1080p, latency-optimal mode, 22 W")
CPU_E = 2.0                             # [A] game simulation + submit, CPU-bound titles
for gpu in (1.0, 1.75, 2.5):            # [A] Druid render time per frame
    b_e = 0.9                           # [A] light post chain: nearly all band-local
    old = HID + DIP + CPU_E + gpu + QS_MID + PANEL
    new = HID + DIP + CPU_E + mid(gpu, b_e) + BAND + PANEL
    print(f"  GPU {gpu:.2f} ms: {old:.2f} ms (Quick Scan, whole-frame present) -> {new:.2f} ms band-raced; fps ceiling {1000/max(CPU_E, gpu):.0f}")
