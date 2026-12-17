---
source: cairns/nixos-man-configuration-x-windows-auto-login.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-x-windows-auto-login

> NixOS manual, configuration/x-windows.chapter.md: Auto-login -- The x11 login screen can be skipped entirely, automatically logging you into your window manager and desktop environment when you boot your computer.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/x-windows.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-x11-auto-login

## Auto-login {#sec-x11-auto-login}

The x11 login screen can be skipped entirely, automatically logging you
into your window manager and desktop environment when you boot your
computer.

This is especially helpful if you have disk encryption enabled. Since
you already have to provide a password to decrypt your disk, entering a
second password to login can be redundant.

To enable auto-login, you need to define your default window manager and
desktop environment. If you wanted no desktop environment and i3 as your
your window manager, you'd define:

```nix
{ services.displayManager.defaultSession = "none+i3"; }
```

Every display manager in NixOS supports auto-login, here is an example
using lightdm for a user `alice`:

```nix
{
  services.xserver.displayManager.lightdm.enable = true;
  services.displayManager.autoLogin.enable = true;
  services.displayManager.autoLogin.user = "alice";
}
```

## Related cairns

- [[nix-reference]]
