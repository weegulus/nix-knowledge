---
source: cairns/nixos-man-development-activation-script-nixos-snippets.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-activation-script-nixos-snippets

> NixOS manual, development/activation-script.section.md: NixOS snippets -- There are some snippets NixOS enables by default because disabling them would most likely break your system.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/activation-script.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-activation-script-nixos-snippets

## NixOS snippets {#sec-activation-script-nixos-snippets}

There are some snippets NixOS enables by default because disabling them would
most likely break your system. This section lists a few of them and what they
do:

- `binsh` creates `/bin/sh` which points to the runtime shell
- `etc` sets up the contents of `/etc`, this includes systemd units and
  excludes `/etc/passwd`, `/etc/group`, and `/etc/shadow` (which are managed by
  the `users` snippet)
- `modprobe` sets the path to the `modprobe` binary for module auto-loading
- `specialfs` is responsible for mounting filesystems like `/proc` and `sys`
- `users` creates and removes users and groups by managing `/etc/passwd`,
  `/etc/group` and `/etc/shadow`. This also creates home directories
- `usrbinenv` creates `/usr/bin/env`

## Related cairns

- [[nix-reference]]
