# SPE AVX-512 FLOPS: the missing number behind "Server Farm" (Extend #8)

Research only, not V2; numbers only. V1 Venusmont says "AVX-512 + VNNI2 Full Width" and "sized identically to those in the DP core", and badges the core "Server Farm" (`CPU_Venusmont.txt` L11, L28, L103–L104, L155–L156). No page gives an FMA count or a FLOPS figure, so every figure below depends on one assumption:

- **S (assumption): FMA ports.** "Full width" is read as 512-bit FMA. 1 port = 32 FP32 FLOP/clk; 2 ports (the server Golden Cove/Lion Cove-class layout, general knowledge) = 64 FP32 FLOP/clk.
- **G (page):** 72 SPE per Compute Tile, 288 on X9 (4 tiles); 1.8 GHz base, 3.6 GHz turbo.

| FP32 peak | 1 FMA port | 2 FMA ports |
|---|---|---|
| Per tile at 1.8 GHz base | 4.1 TFLOPS | 8.3 TFLOPS |
| Per tile at 3.6 GHz | 8.3 TFLOPS | 16.6 TFLOPS |
| X9 (288 SPE) at 1.8 GHz | 16.6 TFLOPS | 33.2 TFLOPS |
| X9 (288 SPE) at 3.6 GHz | 33.2 TFLOPS | 66.4 TFLOPS |

**Real reference (general knowledge, not fetched):** a 128-core Xeon 6980P with 2 AVX-512 FMA ports at ~2.0 GHz under AVX-512 gives ~16.4 TFLOPS FP32.

**Reading:** even at base clock and one FMA port, X9's SPE array matches a top 2024 Xeon socket. With 2 ports it is ~2×, and at 3.6 GHz up to ~4×. "Server Farm" is **Backed** on any reading.

**Extend:** printing one figure (e.g. "up to 66 TFLOPS FP32 AVX-512 on X9") would give the badge a number. The FMA port count is the one fact Francis would need to set; it is logged as OQ 53.

FP64 is half of each FP32 figure. VNNI2 INT8 is 4× FP32 ops per lane (general knowledge for VNNI). Neither is stated on the page.
