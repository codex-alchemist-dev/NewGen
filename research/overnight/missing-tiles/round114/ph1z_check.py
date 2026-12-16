# PH1-Z consistency + decomposition
sr_stack=0.161; gb_stack=256
per_gb=sr_stack/gb_stack*1e3
print(f"r14 floorplan ZAM SR: {per_gb:.3f} mW/GB -> 512 GB {per_gb*512:.0f} mW, 2 TB {per_gb*2048/1e3:.2f} W  (r20: 322 mW / 1.29 W)")
night_h=15
for k,lab in ((1,'JEDEC 1x'),(4,'TCSR low-temp 4x (A: LPDDR MR4 class)'),(10,'PH1-Z target 10x')):
    p=per_gb*512/k; print(f"512 GB {lab:<38}: {p:6.1f} mW, {p*night_h/1e3:.2f} Wh per 15 h night")
print("10x = 4x (TCSR, spec mechanism) x 2.5x (cell/weak-row handling, S). RAIDR: 74.6 % fewer refreshes = 3.9x via weak-row binning (G).")
print("Combined spec TCSR 4x x RAIDR-class 3.9x = ~15.6x (A) -> 10x reachable without a new cell if both apply.")
