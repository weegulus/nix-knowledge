---
source: cairns/nixos-man-installation-installing-example-partition-schemes-for-nixos-on-dev-sda-mbr.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-installing-example-partition-schemes-for-nixos-on-dev-sda-mbr

> NixOS manual, installation/installing.chapter.md: Example partition schemes for NixOS on `/dev/sda` (MBR) --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/installing.chapter.md`

### Example partition schemes for NixOS on `/dev/sda` (MBR)
```ShellSession
# parted /dev/sda -- mklabel msdos
# parted /dev/sda -- mkpart primary 1MB -8GB
# parted /dev/sda -- mkpart primary linux-swap -8GB 100%
```
:::

::: {#ex-partition-scheme-UEFI .example}

## Related cairns

- [[nix-reference]]
