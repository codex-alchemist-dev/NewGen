# Round 191: A5 second pass (DLB-class hardware task queue inside the HWTD, every family)

> **Update (round 245):** Third pass: xUI (ASPLOS 2025) measures Intel UIPI at 1,360 cycles on Sapphire Rapids, mostly the receiver flush; tracked interrupts save 414. Messages to the HWTD terminate in director cores; replies use xUI-style delivery. No re-rank. See round245/275-A5-THIRD-PASS.md.

Research only. Not V2. Everything here is **proposed**; Francis decides. Rank 45, value 0.70, conf 0.8. Status E (V1 Xeon SKU-page DLB). Morning Q2: "DLB in the HWTD for every family, or Xeon only?"

## V1 re-check
Re-grepped Intel/Eventide/** (style and script stripped) for "Dynamic Load Balancer" and "DLB". Hits are on the Xeon 500 SKU pages only (count printed in this round's run). r136 stands. G.

## New evidence
- **ADM, "Flexible Architectural Support for Fine-Grain Scheduling"** (Sanchez, Yoo, Kozyrakis; ASPLOS 2010; Stanford publication page):
  - Asynchronous direct messages between cores, bypassing the memory hierarchy, let **mostly-software** schedulers match the hardware-only task-queue scheduler Carbon (ISCA 2007) on performance and scalability with the same algorithm.
  - With an application-tailored policy they **beat Carbon by up to 70 %**.
  - Scale: CMPs with "tens to hundreds of cores", tasks of "a few thousand instructions".
  - G (paraphrased by the fetch tool).

## What it changes
- This is the key design lesson for A5. **A fixed-function DLB queue is not the best client form.** A messaging primitive plus a programmable policy wins when workloads differ, and client workloads (game job systems, oneTBB, browsers) differ far more than packet pipelines.
- The V1 HWTD already has the right shape for that: **programmable director cores** (Francis card: "scalable director cores", one per compute tile and GPU, one root). So A5 re-specifies as **ADM-style core-to-core message queues terminated in the director cores**, with the scheduling policy in director-core firmware. The DLB stays as V1 states on Xeon for packet/event pipelines. A/S.
- This also softens r136's weakest link ("dead silicon without runtime support"). A programmable policy can be shipped and updated with the OS or runtime, instead of waiting for runtimes to adopt a fixed queue API. A.
- **No re-rank.** The client benefit is still software-dependent (A), and the area is still unknown.

## Rule (proposed)
- Every family gets core-to-HWTD message queues (ADM-class, a few entries per core).
- Director cores run the task-scheduling policy (work-stealing, priority, affinity) as firmware, and AFFINITY modes can swap it.
- Xeon keeps the full V1 DLB for packet/event work.
- Atom (1 director core) gets the queues but a fixed simple policy.

## Answer to Morning Q2 (proposed)
Every family, but as programmable HWTD messaging rather than a copy of Xeon's DLB.
