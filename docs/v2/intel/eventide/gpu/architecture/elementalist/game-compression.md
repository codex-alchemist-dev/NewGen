# Game asset compression vs Rubin (Dec 15)

Francis: "Any other compression related to games we can improve to beat Rubin? DirectStorage and the Vulkan equivalent?"

## Already kept (do not re-propose)
- Fixed-function GDeflate/Zstd DirectStorage decompressor; hardware streaming loop (sampler feedback -> decompressor -> tiled pages); BC + ASTC + neural textures in one sampler; in-sampler neural texture decode; stochastic texture filtering; lossless compression on every memory path; inline lossless weight decompression for XMX5.

## State of the art (Dec 2026)
- **DirectStorage 1.4 (Microsoft, Mar 2026):** adds Zstd; GPU path is Microsoft's open-source compute shader (chunks <=256 KB), vendors promise "hardware specific optimizations" later. GACL 1.0 build-time conditioning: BCn bitstream shuffling (BC1/3/4/5, BC7 planned) plus lossy BLER/CLER entropy reduction, up to 50% better Zstd ratio; DirectStorage un-shuffles after decompress.
- **Vulkan VK_EXT_memory_decompression:** vkCmdDecompressMemoryEXT + indirect-count variant; only GDeflate 1.0 defined; says nothing about shaders vs hardware.
- **NVIDIA (RTX IO / Rubin):** decompression runs on shaders or copy engines; no published fixed-function Zstd + GACL path on GeForce.

## Proposed hardware (cards to Francis)
1. **GACL un-shuffle inside the decompressor** (grounded, format defined by Microsoft): BCn de-shuffle (BC1/3/4/5/7) at line rate as the last stage of the engine, so GACL assets cost zero shader time. Rubin runs this on shaders.
2. **Compressed-resident assets, decompress on fill** (research: NVIDIA "Buddy Compression" ISCA 2020, IBM MXT): streamed textures and meshes stay Zstd/GDeflate-compressed in ZAM; the engine decompresses when lines fill the 512 MB L3. ~1.5-2x effective capacity and bandwidth for streamed assets. Needs ~TB/s engine throughput.
3. **Dense Geometry Format decode in RTU5 + mesh path** (research: AMD DGF, HPG 2024, proposed for hardware): compressed geometry blocks decoded directly by the ray tracer and rasterizer, ~3-6x smaller meshes and BVH leaves; fits Feingeometrie clusters.
4. **Decompressor throughput ladder**: ~100 GB/s storage path (PCIe 6 NVMe peaks ~32 GB/s), ~1 TB/s per tile on-fill path (needed for #2). Speculative sizing.

## Formats and stream-to-VRAM API (for the driver thread; coordinator syncs)
- **Formats in hardware:** GDeflate 1.0 (DirectStorage + VK_EXT_memory_decompression), Zstd (DirectStorage 1.4), LZ4 (compute/data), GACL BCn un-shuffle (BC1/3/4/5/7), DGF geometry (if kept).
- **API surface:** Windows = DirectStorage 1.4 queues with GPU destination, routed to the hardware engine instead of the compute shader. Vulkan = VK_EXT_memory_decompression (direct + indirect count); driver exposes Zstd and GACL un-shuffle as an extra method bit (propose a Khronos EXT addition through the open Mesa driver). Both map onto one hardware decompression queue that the sampler-feedback streaming loop can also feed with no CPU round trip.
- **Driver/API needed:** Zstd/GACL method in Vulkan, DirectStorage hardware routing, compressed-resident page tables (#2), DGF in DXR/Vulkan RT (#3), P2P NVMe->GPU path (Eventide platform level).

## DECIDED (Francis cards, Dec 15): all four KEPT
- GACL BCn un-shuffle (BC1/3/4/5/7) inside the decompression engine.
- Compressed-resident streamed assets, decompress on L3 fill.
- Dense Geometry Format decode in RTU5 + mesh path.
- Engine sizing: ~100 GB/s storage path + ~1 TB/s per tile on-fill path.
