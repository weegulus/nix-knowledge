---
source: cairns/nixos-man-configuration-gpu-accel-sec-gpu-accel-va-api-intel.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-gpu-accel-sec-gpu-accel-va-api-intel

> NixOS manual, configuration/gpu-accel.chapter.md: Intel -- Modern Intel GPUs use the iHD driver, which can be installed with:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/gpu-accel.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-gpu-accel-va-api-intel

### Intel {#sec-gpu-accel-va-api-intel}

Modern Intel GPUs use the iHD driver, which can be installed with:

```nix
{ hardware.graphics.extraPackages = [ intel-media-driver ]; }
```

Older Intel GPUs use the i965 driver, which can be installed with:

```nix
{ hardware.graphics.extraPackages = [ intel-vaapi-driver ]; }
```

## Related cairns

- [[nix-reference]]
