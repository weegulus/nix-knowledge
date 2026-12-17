---
source: cairns/nixos-man-configuration-gpu-accel-intel.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-gpu-accel-intel

> NixOS manual, configuration/gpu-accel.chapter.md: Intel -- Intel Gen12 and later GPUs are supported by the Intel NEO OpenCL runtime that is provided by the `intel-compute-runtime` package.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/gpu-accel.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-gpu-accel-opencl-intel

### Intel {#sec-gpu-accel-opencl-intel}

[Intel Gen12 and later GPUs](https://en.wikipedia.org/wiki/List_of_Intel_graphics_processing_units#Gen12)
are supported by the Intel NEO OpenCL runtime that is provided by the `intel-compute-runtime` package.
The previous generations (8,9 and 11), have been moved to the `intel-compute-runtime-legacy1` package.
The proprietary Intel OpenCL runtime, in the `intel-ocl` package, is an alternative for Gen7 GPUs.

Both `intel-compute-runtime` packages, as well as the `intel-ocl` package can be added to
[](#opt-hardware.graphics.extraPackages)
to enable OpenCL support. For example, for Gen12 and later GPUs, the following
configuration can be used:

```nix
{ hardware.graphics.extraPackages = [ intel-compute-runtime ]; }
```

## Related cairns

- [[nix-reference]]
