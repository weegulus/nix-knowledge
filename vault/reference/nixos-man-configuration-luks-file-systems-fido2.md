---
source: cairns/nixos-man-configuration-luks-file-systems-fido2.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-luks-file-systems-fido2

> NixOS manual, configuration/luks-file-systems.section.md: FIDO2 -- NixOS also supports unlocking your LUKS-Encrypted file system using a FIDO2 compatible token.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/luks-file-systems.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-luks-file-systems-fido2

## FIDO2 {#sec-luks-file-systems-fido2}

NixOS also supports unlocking your LUKS-Encrypted file system using a
FIDO2 compatible token. The following example adds support for
unlocking the existing LUKS2 volume `root` using any enrolled FIDO2
compatible tokens.

```nix
{
  boot.initrd = {
    luks.devices.root = {
      crypttabExtraOpts = [ "fido2-device=auto" ];
      device = "/dev/sda2";
    };
  };
}
```

All tokens that should be used for unlocking the LUKS2-encrypted volume must
first be enrolled using [systemd-cryptenroll](https://www.freedesktop.org/software/systemd/man/systemd-cryptenroll.html).
In the following example, a new key slot for the first discovered token is
added to the LUKS volume.

```ShellSession
# systemd-cryptenroll --fido2-device=auto /dev/sda2
```

Existing key slots are left intact, unless `--wipe-slot=` is specified. It is
recommended to add a recovery key that should be stored in a secure physical
location and can be entered wherever a password would be entered.

```ShellSession
# systemd-cryptenroll --recovery-key /dev/sda2
```

## Related cairns

- [[nix-reference]]
