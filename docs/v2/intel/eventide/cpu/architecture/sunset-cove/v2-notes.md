# Sunset Cove (DP) V2 notes (from the Elementalist V2 thread)

- **Kept: 4×4 clustered decode, 16-wide,** clusters split across its 2 SMT threads (8-wide per thread). Keeps DP the widest core, well above Lunar Eclipse V2's 9-wide; the efficiency gap lives in ROB depth, port count and SMT. V1: 10-wide, 720 ROB, 20 ports.
