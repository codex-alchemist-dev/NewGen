"""Value per mm2: impact (from the rev-2 rank) x family reach (file 09 matrix, ● = 1, ◐ = 0.5) / area (candidates_sized.json)."""
import json, re, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
order = "A4 B1 C1 C2 A2 A1 A3 C3 A7 C5 C6 B3 C7 B4 C8 C9 C10 A8 A5 C4 A9 B5 B6 B9 C11 C13".split()
cz = json.load(open(f"{H}/fit/candidates_sized.json"))
reach = {}
for line in open(f"{H}/09-PER-FAMILY-FIT.md"):
    m = re.match(r"\| (A\d+|B\d+|C\d+) \|", line)
    if m:
        cells = line.split("|")[3:9]
        reach[m.group(1)] = sum(1 if "●" in c else 0.5 if "◐" in c else 0 for c in cells)
rows = []
for i, k in enumerate(order):
    impact = 5 * (len(order) - i) / len(order)
    a = cz[k]["mm2"]
    if a <= 0: continue                  # A4, C5, B9, C11, C13: no tile area (A4 = whole layer; others wiring/models)
    rows.append((impact * reach.get(k, 0) / a, k, cz[k]["name"], round(impact, 2), reach.get(k, 0), a))
rows.sort(reverse=True)
out = ["| Rank | Cand. | Name | Impact (0-5) | Family reach (of 6) | mm² | Value per mm² |", "|---|---|---|---|---|---|---|"]
for j, (v, k, n, imp, r, a) in enumerate(rows, 1):
    out.append(f"| {j} | {k} | {n} | {imp} | {r} | {a} | {v:.1f} |")
s = "\n".join(out); print(s); open(f"{H}/round3/value_per_mm2.out", "w").write(s + "\n")
