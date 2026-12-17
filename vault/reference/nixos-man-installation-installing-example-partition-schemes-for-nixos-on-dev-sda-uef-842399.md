---
source: cairns/nixos-man-installation-installing-example-partition-schemes-for-nixos-on-dev-sda-uef-842399.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-installing-example-partition-schemes-for-nixos-on-dev-sda-uef-842399

> NixOS manual, installation/installing.chapter.md: Example partition schemes for NixOS on `/dev/sda` (UEFI) --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/installing.chapter.md`

### Example partition schemes for NixOS on `/dev/sda` (UEFI)
```ShellSession
# parted /dev/sda -- mklabel gpt
# parted /dev/sda -- mkpart root ext4 512MB -8GB
# parted /dev/sda -- mkpart swap linux-swap -8GB 100%
# parted /dev/sda -- mkpart ESP fat32 1MB 512MB
# parted /dev/sda -- set 3 esp on
```
:::

::: {#ex-install-sequence .example}

## Related cairns

- [[nix-reference]]
