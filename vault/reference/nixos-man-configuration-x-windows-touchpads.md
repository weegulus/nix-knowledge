---
source: cairns/nixos-man-configuration-x-windows-touchpads.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-x-windows-touchpads

> NixOS manual, configuration/x-windows.chapter.md: Touchpads -- Support for Synaptics touchpads (found in many laptops such as the Dell Latitude series) can be enabled as follows:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/x-windows.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#sec-x11-touchpads

## Touchpads {#sec-x11-touchpads}

Support for Synaptics touchpads (found in many laptops such as the Dell
Latitude series) can be enabled as follows:

```nix
{ services.libinput.enable = true; }
```

The driver has many options (see [](#ch-options)).
For instance, the following disables tap-to-click behavior:

```nix
{ services.libinput.touchpad.tapping = false; }
```

Note: the use of `services.xserver.synaptics` is deprecated since NixOS
17.09.

## Related cairns

- [[nix-reference]]
