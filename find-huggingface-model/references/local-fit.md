# Local inference fit

## Inspect the target

Run only the applicable read-only probes. Confirm that the execution host is the target, especially inside containers, VMs and remote sessions. Collect model names and capacities only. If a probe is missing, mark the field unknown.

- macOS: `sysctl machdep.cpu.brand_string hw.memsize` (RAM in bytes), `uname -m`. For GPU details filter `system_profiler SPDisplaysDataType` to chipset and VRAM lines.
- Linux: `lscpu` for architecture and CPU model, `free -b` for RAM, `lspci` for display controllers. Check container limits when relevant.
- Windows PowerShell: `Get-CimInstance Win32_Processor | Select-Object Name`, `Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory`, `Get-CimInstance Win32_VideoController | Select-Object Name`.
- NVIDIA: `nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv`. For other discrete GPUs use the vendor's available memory tool. Keep devices separate unless the backend supports the intended split. Check free disk on the target volume before suggesting large downloads.

## Budget peak memory

Prefer measured peaks on matching hardware, runtime, quantization, batch and context. Otherwise show assumptions and distinguish a lower bound from an estimated peak. Convert bytes to GiB by dividing by 2^30.

1. **Weights.** Sum only the selected artifact's required shards and components. For a rough fallback use total parameters × effective bits per weight / 8 bytes, allowing for scales, mixed precision and unquantized layers. Report total and active MoE parameters separately. Normally all experts need storage. Check actual resident placement, especially with offloading. Distinguish FP16/BF16, GGUF quant types, MLX conversions, GPTQ and AWQ.
2. **KV cache.** For a standard full-attention decoder with equal key/value dimensions, estimate bytes as `2 × layers × KV heads × head dimension × bytes per cache element × allocated tokens per sequence × simultaneous sequences`. Read the actual config and backend allocation policy. Weight quantization does not determine cache precision. For 32 layers, 8 KV heads, dimension 128, FP16 cache and one sequence, 8,192 tokens use 1 GiB and 32,768 use 4 GiB. For sliding windows, hybrid layers, latent attention, prefix sharing or compressed caches use backend-specific evidence instead. See [cache strategies](https://huggingface.co/docs/transformers/en/kv_cache).
3. **Other allocations.** Include runtime buffers, prompt processing peaks, additional encoders and OS/application headroom. State which costs are unknown. Compare at the requested context and one smaller feasible setting if useful. Check model and runtime context limits separately.
4. **Placement.** Apple Silicon shares one pool between CPU and GPU. On discrete GPUs check VRAM and host RAM separately. Explain the likely latency cost of CPU offload and verify backend support. Disk size alone cannot predict peak memory.

Use **likely** when the supported configuration has credible headroom, **tight** when margins are small or depend on adjustments, **insufficient** when a required allocation exceeds its budget, and **unknown** when evidence cannot support a judgment. Avoid promising throughput or successful loading without a matching run.
