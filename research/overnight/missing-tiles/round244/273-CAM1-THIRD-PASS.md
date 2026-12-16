# Round 244: CAM1 third pass (in-chassis multi-sensor camera ports)

Item: CAM1, rank 43, value 0.79, conf 0.9. Second pass: round190/200.

## Movable assumption
r190's rule: 3 C-PHY trios at "v3.0 ... 24.9 Gbps each" (A, number not sourced). If v3.0 is slower, the ~55 Gbps four-stream worst case needs a fourth trio and more Atom package area.

## Fresh source (G)
MIPI Alliance press release, "C-PHY v3.0 Adds New Encoding Option to Support Next Generation of Image Sensor Applications" (7 May 2025), fetched:
- 18-Wirestate mode (32b9s encoding) raises "the maximum performance of a C-PHY lane by approximately 30 to 35 percent".
- "delivers up to 75 Gbps over a short channel".
- "maintains MIPI C-PHY's industry-leading low EMI and low power properties".

## What it changes
- The release gives no per-trio Gbps. 75 Gbps over a short channel matches 3 trios x ~25 Gbps, and +30-35 % on v2.1's ~18.5 Gbps per trio gives 24-25 Gbps. So 24.9 per trio is **consistent** (A -> A/G, inferred, not quoted).
- Three trios give ~75 Gbps against the ~55 Gbps worst case: ~36 % headroom. No fourth trio is needed, and the Atom area line stays at ~1-2 mm2.
- An in-chassis sensor is a short channel (a few cm of flex), so the 75 Gbps condition applies. A.
- Reliability rule (Francis, 16 Dec): no twins or derating; standby-off ports. Compliant.
- No re-rank. Conf stays 0.9.
