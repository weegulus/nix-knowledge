---
source: cairns/nixpkgs-man-build-helpers-special-vm-tools-vm-tools-extractfs-examples.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-vm-tools-vm-tools-extractfs-examples

> nixpkgs manual, build-helpers/special/vm-tools.section.md: Examples -- Extract the contents of an ISO file:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/vm-tools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#vm-tools-extractFs-examples

### Examples {#vm-tools-extractFs-examples}

Extract the contents of an ISO file:
```nix
{ pkgs }: with pkgs; with vmTools; extractFs { file = ./image.iso; }
```

## Related cairns

- [[nix-reference]]
