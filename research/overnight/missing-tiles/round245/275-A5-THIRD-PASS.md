# Round 245: A5 third pass (DLB-class task queue inside the HWTD, every family)

Item: A5, rank 45, value 0.70, conf 0.8. Second pass: round191/201.

## Movable assumption
r191 re-specified A5 as ADM-style core-to-HWTD message queues with policy in director-core firmware. Its weak link: what a message actually costs on a modern x86 core. If notification is cheap only in simulation, the client benefit shrinks.

## Fresh source (G)
"Extended User Interrupts (xUI): Fast and Flexible Notification without Polling" (Aydogmus, Guo, Zuberi, Garfinkel, Tullsen, Ousterhout, Taram; ASPLOS 2025), via the Dangling Pointers review (Oct 2025), fetched:
- Intel UIPI on Sapphire Rapids: **1,360 cycles** end to end; the largest cost is the receiver's pipeline flush.
- xUI "tracked interrupts" inject handler micro-ops without squashing in-flight work: **-414 cycles** on the receiver (simulation).
- xUI also adds userspace timers, device-sourced user interrupts, and GC safepoints.
- Linux mainline UINTR status is not stated in the source (the 2021-22 RFC is what search returns; A: not merged).

## What it changes
- Shipping x86 already has a core-to-core user notification primitive (UIPI), so A5 does not invent the ISA side. G.
- Its cost (~1,360 cycles, ~0.3 µs at 4-5 GHz) is set by the receiver flush. Proposed rule addition: messages to the HWTD terminate in the **director cores**, not in application cores, so the sender never pays a flush; replies to app cores use xUI-style tracked delivery. A/S.
- Software dependence (r136, r191) is unchanged: no runtime uses UIPI widely, and mainline support is unconfirmed. Conf stays 0.8.
- Reliability rule (Francis, 16 Dec): no runtime cost when unused; a few queue entries per core is small area (A). Compliant.
- No re-rank.
