---
source: cairns/nixos-man-configuration-xfce.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-xfce

> NixOS manual, configuration/xfce.chapter.md: Xfce Desktop Environment -- To enable the Xfce Desktop Environment, set

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/xfce.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-xfce

# Xfce Desktop Environment {#sec-xfce}

To enable the Xfce Desktop Environment, set

```nix
{
  services.xserver.desktopManager.xfce.enable = true;
  services.displayManager.defaultSession = "xfce";
}
```

Optionally, *picom* can be enabled for nice graphical effects, some
example settings:

```nix
{
  services.picom = {
    enable = true;
    fade = true;
    inactiveOpacity = 0.9;
    shadow = true;
    fadeDelta = 4;
  };
}
```

Some Xfce programs are not installed automatically. To install them
manually (system wide), put them into your
[](#opt-environment.systemPackages).

## Related cairns

- [[nix-reference]]
