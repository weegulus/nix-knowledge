---
source: cairns/nixpkgs-man-build-helpers-special-vm-tools-vm-tools-diskimagefuns-examples.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-vm-tools-vm-tools-diskimagefuns-examples

> nixpkgs manual, build-helpers/special/vm-tools.section.md: Examples -- 8GiB image containing Firefox in addition to the default packages:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/vm-tools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#vm-tools-diskImageFuns-examples

### Examples {#vm-tools-diskImageFuns-examples}

8GiB image containing Firefox in addition to the default packages:
```nix
{ pkgs }:
pkgs.vmTools.diskImageFuns.ubuntu2404x86_64 {
  extraPackages = [ "firefox" ];
  size = 8192;
}
```

## Related cairns

- [[nix-reference]]
