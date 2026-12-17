---
source: cairns/nixos-man-contributing-to-this-manual-paths-nixos-options-environment-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-contributing-to-this-manual-paths-nixos-options-environment-variables

> NixOS manual, contributing-to-this-manual.chapter.md: Paths, NixOS options, environment variables -- Constant paths should be marked with `Pa`, NixOS options with `Va`, and environment variables with `Ev`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/contributing-to-this-manual.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#ssec-contributing-nixos-tools-options-and-environment

### Paths, NixOS options, environment variables {#ssec-contributing-nixos-tools-options-and-environment}

Constant paths should be marked with `Pa`, NixOS options with `Va`, and environment variables with `Ev`.

Generated paths, e.g. `result/bin/run-hostname-vm` (where `hostname` is a variable or arguments) should be marked as `Ql` inline literals with their variable components marked appropriately.

 - When `hostname` refers to an argument, it becomes `.Ql result/bin/run- Ns Ar hostname Ns -vm`
 - When `hostname` refers to a variable, it becomes `.Ql result/bin/run- Ns Va hostname Ns -vm`

## Related cairns

- [[nix-reference]]
