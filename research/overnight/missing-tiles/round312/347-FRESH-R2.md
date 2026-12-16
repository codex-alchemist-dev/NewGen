# 347 · Freshness pass, rank 39: R2 (MLO link parking at low load) + a correction to r301

**v2-docs watch:** no commits after e408aaa touch docs/v2/intel.

## R2
**Item:** when traffic is light, park all but one Wi-Fi 7/8 MLO link on the Killer S1 to save power; the Killer gaming band is exempt. Extends V1's Full MLO. Proposed only; Francis decides.

**Kept-decision check (first):** the approved 14A-E roster's Wi-Fi 8 item (tech-roster.md S1) lists throughput, latency and loss targets but no MLO power-save behaviour. The Killer S1 transmit decisions (T1 Doherty + DPD, T2 array-gain uplink) cut transmit power, not idle link count. Not covered.

**Freshness:** EMLSR (enhanced multi-link single-radio) is the standard Wi-Fi 7 way to listen on several links with one radio (ThinkPalm explainer; arXiv 2309.15951). A recent patent covers dynamically selecting radios on a station to reduce battery use (US 12,732,914). Reviews still report MLO behaviour as uneven in practice (RTINGS, Tom's Hardware). R2's part stays the policy: HWTD-driven parking with a latency-protected gaming link.

**Verdict:** no re-score. R2 stays rank 39.

## Correction to r301 (A8)
Reading the roster in full for R2 turned up **S4: "10GbE on the I/O tile (V1 has 2.5GbE)"**, which is kept. The r301 sweep missed it because the line says "10GbE", not "Ethernet". With S4 plus the P8 56G/224G PHYs already credited in r301, A8's remaining new part is only RDMA transport and an IEEE 1588 timestamp unit. **A8 impact 1.7 -> 1.0** (reason on the rank_all.py line). A8 stays near the bottom.

Also noted: roster **S5 "6G-ready RF front end"** (product-voice wording, no 6G spec claimed) is kept. That is the same idea as X6, which this research withdrew in r18 because the 6G spec was too far off. Francis kept a wording-only version; nothing to change here.

Sources: origin/v2-docs nodes/14A-E/tech-roster.md S1, S4, S5, T1, T2; https://thinkpalm.com/blogs/enhanced-multi-link-single-radio-emlsr-in-wifi-7/ ; https://arxiv.org/pdf/2309.15951 ; https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12732914 ; https://www.rtings.com/router/learn/research/wifi-7-mlo
