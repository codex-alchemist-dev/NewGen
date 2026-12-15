"""Loop 3 on push 2: does a 128k INT4 context fit each family's Kache (SRAM hot tier + IGZO tiers at ~3x, 2 bits/cell)?"""
models = {"8B (Llama-3-8B class, 32 L, 8 KV heads)": 2*32*8*128, "70B (80 L, 8 KV heads)": 2*80*8*128}   # elements per token (K+V)
kache = {"Core 500 low": 0.5, "Core 500 top": 3, "Core i500": 4, "Core Ultra": 4, "Xeon X9": 4}            # GB SRAM (V1 SKU pages)
igzo_x, mlc = 3, 2                    # A: IGZO tiers ~3x SRAM capacity (Francis card: 3-4x), 2 bits per cell
lines = ["| Family (Kache GB) | IGZO KV room (GB, INT4 MLC) | " + " | ".join(f"{m} max ctx" for m in models) + " |", "|---|---|---|---|"]
for fam, g in kache.items():
    room = g * igzo_x * mlc / 1.0     # GB of INT4 payload when cells hold 2 bits instead of 1
    cells = []
    for m, el in models.items():
        b = el * 0.5                  # INT4 bytes per token
        cells.append(f"{room*1e9/b/1024:.0f}k tokens")
    lines.append(f"| {fam} ({g}) | {room:.0f} | " + " | ".join(cells) + " |")
s = "\n".join(lines); print(s); open("loop3_kv_family.out", "w").write(s + "\n")
