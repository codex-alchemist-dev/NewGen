# Top 10 product questions for Francis (from the 69 in OPEN-QUESTIONS.md)

This is research only, not V2. It covers product questions only and nothing about pages or layout. Questions are ranked by how much the answer changes the Eventide **product**: which chips exist, what silicon they carry, and what they deliver. Settled-in-V2 items are left out. Nothing here is decided; each answer is Francis's.

| Rank | Question | Why it changes the product | Source |
|---|---|---|---|
| 1 | **Which GPU lineup is canon?** The overview's E/D cards (E580 = 18 Xe5 cores, D380 exists), or the SKU model's per-tier tiles (E580 = 150 cores, E980/D330/D360 exist)? | It sets every GPU tile that ships, its size and which SKUs carry it. The two lineups disagree on most models. | Q12 (H1, GD-7) · brief: `decisions/H1-gpu-lineup-evidence.md` |
| 2 | **What does each SKU deliver undocked vs docked?** The SKU GPU (X9 ~2.2 PFLOPS peak) and CPU MT (~28k CB24-class) figures are reachable on the 2 kW dock. Undocked at 176 W, the GPU is ~90–100 TFLOPS and the CPU needs GPU/NPU/ZAM mostly idle. Is the product defined by its docked peak, its undocked sustained, or both? | It sets the performance the laptop is designed and sold around, and which numbers the power and cooling must hold. | Q55, Q56 (GX-2, SM-2) · brief: `decisions/Q2-undocked-vs-docked-evidence.md` |
| 3 | **Is Core Xeon a mobile chip, a socketed workstation/server chip (FCLGA, 1S–8S, UPI), or both?** | It decides package, socket, cooling class and whether multi-socket exists at all. | Q31 (M18, TS-4) · brief: `decisions/Q3-xeon-form-factor-evidence.md` |
| 4 | **How does Core i500 work without an LP Island?** It still lists Druid, LP-Island-first battery mode, MESH/BVH fallbacks to UHE/LPE and the LPNPU co-pilot. Does it gain a small LP Island, or do those features drop? | It adds or removes a whole tile (and core classes) on 20 SKUs. | Q27, Q36 (H9, TD-2, TD-5) · brief: `decisions/Q4-core-i500-no-lp-island-evidence.md` |
| 5 | **Who gets Unleashed and the GPU together?** Core Ultra GPU parts are locked and Unleashed parts have no GPU. Should a U-line HKX (E1080 + Unleashed) exist, and is Unleashed tied to Elementalist/V8 or open to any unlocked part? | It creates or rules out a halo laptop SKU and sets which chips get dock mode. | Q30, Q49 (M15, PW-1) · brief: `decisions/Q5-unleashed-plus-gpu-evidence.md` |
| 6 | **Which core leads single-thread?** By V1's own IPC × clock, DP (1.41×) edges UHP (1.39×), and both sit at ~Apple M5 level. UHP's lead comes from V8 bursts. Raise UHP IPC, make DP the ST lead, or keep V8 as UHP's edge? | It sets the UHP core's design target (IPC vs clock) and its role in the lineup. | Q57, Q45 (SM-1, DN-1) · brief: `decisions/Q6-st-lead-core-evidence.md` |
| 7 | **Which Atom/Atom Ultra core counts are real?** The family text has 0–2 UHE and a P7 7-core foldable. The model has A9 3 UHE, P9 4 UHE and a P9-599HF 3+6 foldable. | It defines the phone chips' core configurations and which one is the foldable part. | Q25 (H5, M7) · brief: `decisions/Q7-atom-core-counts-evidence.md` |
| 8 | **Where does V8 HyperBOOST exist?** One octet per Compute Tile or per package, what happens on 2/4/6-UHP parts, and is it only on unlocked (K) parts? 34 locked SKUs carry a V8 clock. | It sets which chips have the burst sequencer and how many UHP octets the silicon needs. | Q3, Q44 (H4, DN-4) · brief: `decisions/Q8-v8-scope-evidence.md` |
| 9 | **Wi-Fi 7 or Wi-Fi 8 in a 2028 product?** Real Wi-Fi 8 certification is Jan 2028, and client Wi-Fi 8 chips ship from end 2026. Bluetooth 6.2 was superseded by 6.3 in May 2026. | It decides the Killer S1 radio generation on 99 SKUs (pairs with missing-tiles C9). | Q65 (CN-1, CN-2) · brief: `decisions/Q9-wifi8-evidence.md` |
| 10 | **Kache Kore per tier: fixed 4 GB everywhere, or 0.5–4 GB by tier?** And 8 ns or 9 ns? | It sets the bLLC capacity, and so the stacked-tier silicon, on every SKU below the flagship. | Q22 (M4, CA-2) · brief: `decisions/Q10-kache-per-tier-evidence.md` |

## Next five (in case there is time)

- **NPU headline and Core Ultra NPUs** (Q23, Q28): is it 256, 344 or 352 TOPS, and should any Core Ultra reach the 256-TOPS HNPU?
- **XMX5 TOPS basis** (Q13/51; open in V2): precision and sparsity behind "+340%" and "2×".
- **SPE AVX-512 FMA ports** (Q53): 1 or 2 per core. That sets X9 AVX-512 at 16.6 or 66.4 TFLOPS.
- **Camera ceiling** (Q64): raise the IPU from 160–201 MP to ≥320 MP, which real 2026 phone ISPs already reach.
- **Max memory** (Q20 remainder): DDR6 +1 TB or +2 TB next to the 2 TB ZAM.

Full wording, sources and research context for each question: `OPEN-QUESTIONS.md`.
