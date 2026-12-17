---
source: cairns/nixpkgs-man-build-helpers-special-vm-tools-vm-tools-makeimagetestscript-examples.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-vm-tools-vm-tools-makeimagetestscript-examples

> nixpkgs manual, build-helpers/special/vm-tools.section.md: Examples -- Create a script for running a Fedora 43 VM:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/vm-tools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#vm-tools-makeImageTestScript-examples

### Examples {#vm-tools-makeImageTestScript-examples}

Create a script for running a Fedora 43 VM:
```nix
{ pkgs }: pkgs.vmTools.makeImageTestScript pkgs.vmTools.diskImages.fedora43x86_64
```

Create a script for running an Ubuntu 24.04 VM:
```nix
{ pkgs }: pkgs.vmTools.makeImageTestScript pkgs.vmTools.diskImages.ubuntu2404x86_64
```

## Related cairns

- [[nix-reference]]
