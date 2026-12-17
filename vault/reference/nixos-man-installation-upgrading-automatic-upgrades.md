---
source: cairns/nixos-man-installation-upgrading-automatic-upgrades.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-installation-upgrading-automatic-upgrades

> NixOS manual, installation/upgrading.chapter.md: Automatic Upgrades -- You can keep a NixOS system up-to-date automatically by adding the following to `configuration.nix`:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/installation/upgrading.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-upgrading-automatic

## Automatic Upgrades {#sec-upgrading-automatic}

You can keep a NixOS system up-to-date automatically by adding the
following to `configuration.nix`:

```nix
{
  system.autoUpgrade.enable = true;
  system.autoUpgrade.allowReboot = true;
}
```

This enables a periodically executed systemd service named
`nixos-upgrade.service`. If the `allowReboot` option is `false`, it runs
`nixos-rebuild switch --upgrade` to upgrade NixOS to the latest version
in the current channel. (To see when the service runs, see `systemctl list-timers`.)
If `allowReboot` is `true`, then the system will automatically reboot if
the new generation contains a different kernel, initrd or kernel
modules. You can also specify a channel explicitly, e.g.

```nix
{ system.autoUpgrade.channel = "https://channels.nixos.org/nixos-26.05"; }
```

## Related cairns

- [[nix-reference]]
