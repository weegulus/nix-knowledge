---
source: cairns/nixos-man-administration-maintenance-mode.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-administration-maintenance-mode

> NixOS manual, administration/maintenance-mode.section.md: Maintenance Mode -- You can enter rescue mode by running:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/maintenance-mode.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-maintenance-mode

# Maintenance Mode {#sec-maintenance-mode}

You can enter rescue mode by running:

```ShellSession
# systemctl rescue
```

This will eventually give you a single-user root shell. Systemd will
stop (almost) all system services. To get out of maintenance mode, just
exit from the rescue shell.

## Related cairns

- [[nix-reference]]
