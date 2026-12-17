---
source: cairns/nixpkgs-man-interoperability-openxr.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-interoperability-openxr

> nixpkgs manual, interoperability/openxr.md: OpenXR in NixOS -- OpenXR is a standard for eXtended Reality (XR) applications and drivers (providers).

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/interoperability/openxr.md`

# OpenXR in NixOS

OpenXR is a standard for eXtended Reality (XR) applications and drivers (providers).

OpenXR runtime providers must ensure that the library path of the runtime's shared library can be loaded by Nix applications. If your OpenXR runtime provider runs in an FHSEnv, this means you may have to use `auto-patchelf` to link dependencies to the Nix store.

## Related cairns

- [[nix-reference]]
