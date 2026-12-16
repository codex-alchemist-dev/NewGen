# Round 136: A5 assumption audit (DLB-class hardware task queue inside the HWTD, every family)

Research only. Not V2. Everything here is **proposed**; Francis decides.
Item: A5 (01-CATEGORY-A line 48; re-labelled N -> E in round 40), rank 45: a DLB-class hardware queue manager as a director-core peripheral in the Thread Director tile, spreading fine-grained tasks across many cores without locks, in every family (V1 lists DLB on Xeon 500 only). Morning question 2: "DLB in the HWTD for every family, or Xeon only?"
Labels: G grounded (source checked), A assumption, S speculative.

## 1. V1 check (done first)
- DLB appears **only on the 6 Xeon 500 SKU pages**: "Intel Dynamic Load Balancer (DLB) Hardware work-queue balancing across cores for packet-processing and event-driven workloads" (e.g. SKU/X9-599HKX). G (verbatim).
- Technology/ThreadDirector: "The Thread Director lives inside the FOveros 2.0 interconnect fabric — a smart mux/demux layer between cache, cores, GPU command queues, and I/O ... makes dispatch decisions before the OS scheduler even sees a runnable thread"; latency table "Core wake / sleep 1–10 ns", "Frequency & voltage scale 10–100 ns". G (verbatim).
- GPU side already has hardware queues: Elementalist "unified command queues" across 4x E1080; 2DKanvas has its own command queue. G.
- Consequence: V1 has hardware *thread* dispatch (HWTD) and hardware *work-queue* balancing (DLB, Xeon only). A5 joins them and extends DLB-class queues to every family. Extension, not re-proposal. G.

## 2. Precedents (web-checked)
| Claim | Label | Source |
|---|---|---|
| DLB2 (DPDK eventdev): 32 scheduling domains; 2 reorder-buffer groups (1x1024 ... 32x32 entries); 64-entry atomic buffer per load-balanced queue; 4 priority levels; 16-bit flow IDs; atomic+ordered or atomic+unordered per queue; CQ depth 32-128; 4 classes of service | G | DPDK 22.07 DLB2 guide |
| DLB offloads queue management with lockless shared-queue access, keeps order, cuts tail latency, lets workers drop to low power at light load (qualitative; no numbers on the page) | G (claims) | Intel "Proof Points of DLB" |
| Hardware task queues for client task-graph runtimes (game job systems, oneTBB) | A | Academic precedent (e.g. Carbon, ISCA 2007) not re-fetched; no shipping client DLB found |

## 3. Assumptions re-checked
| Assumption | Label | Check |
|---|---|---|
| ~1-2 mm2 as a director-core peripheral on the TD tile | A | DLB die area not published |
| Gains for ordinary task-graph runtimes on 288+ SPE cores | **A, weakest link** | DLB's public evidence is packet/event pipelines; game job systems use work-stealing deques today. Value needs runtime adoption (oneTBB / game engines / OS) |
| TD tile node | **Update** | Round 1 said 14A-E; the approved node move put Thread Director on **06E** (Francis card, Dec 15). A5 follows the TD tile to 06E. G (kept decision) |

## 4. Trade-offs (up front)
- Without runtime support, a client DLB is dead silicon; Xeon-only (V1 today) avoids that risk. This is exactly Morning Q2. A.
- Small SKUs (Atom: 1 director core) gain little from lock-free fan-out across few cores; reach is mostly Core Ultra / Xeon. A.
- Overlaps tile-tech C1 "Hardware Task Rings" (round 40 note); present A5 as the HWTD-side queue and C1 as the core-side ring, or merge. A.

## 5. Ranking
Kept at **0.70** (rank 45). DLB's mechanism is grounded, but the client benefit stays A and depends on software. No change to rank_all.py. Node corrected to 06E (doesn't change cost).

> **Update (round 191):** ADM (ASPLOS 2010): messaging + software policy matches hardware task queues (Carbon) and beats them by up to 70 % with tailored policies. Re-specified A5 as ADM-style queues into the programmable HWTD director cores; Xeon keeps the V1 DLB. No re-rank. See round191/201-A5-SECOND-PASS.md.
