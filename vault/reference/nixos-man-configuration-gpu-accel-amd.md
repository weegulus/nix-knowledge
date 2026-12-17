---
source: cairns/nixos-man-configuration-gpu-accel-amd.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-gpu-accel-amd

> NixOS manual, configuration/gpu-accel.chapter.md: AMD -- Modern AMD Graphics Core Next (GCN) GPUs are supported through the rocmPackages.clr.icd package.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/gpu-accel.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-gpu-accel-opencl-amd

### AMD {#sec-gpu-accel-opencl-amd}

Modern AMD [Graphics Core
Next](https://en.wikipedia.org/wiki/Graphics_Core_Next) (GCN) GPUs are
supported through the rocmPackages.clr.icd package. Adding this package to
[](#opt-hardware.graphics.extraPackages)
enables OpenCL support:

```nix
{ hardware.graphics.extraPackages = [ rocmPackages.clr.icd ]; }
```

## Related cairns

- [[nix-reference]]
