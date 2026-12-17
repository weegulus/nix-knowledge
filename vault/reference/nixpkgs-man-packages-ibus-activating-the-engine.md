---
source: cairns/nixpkgs-man-packages-ibus-activating-the-engine.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-ibus-activating-the-engine

> nixpkgs manual, packages/ibus.section.md: Activating the engine -- IBus needs to be configured accordingly to activate `typing-booster`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/ibus.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-ibus-typing-booster-activate

## Activating the engine {#sec-ibus-typing-booster-activate}

IBus needs to be configured accordingly to activate `typing-booster`. The configuration depends on the desktop manager in use. For detailed instructions, please refer to the [upstream docs](https://mike-fabian.github.io/ibus-typing-booster/).

On NixOS, you need to explicitly enable `ibus` with given engines before customizing your desktop to use `typing-booster`. This can be achieved using the `ibus` module:

```nix
{ pkgs, ... }:
{
  i18n.inputMethod = {
    enable = true;
    type = "ibus";
    ibus.engines = with pkgs.ibus-engines; [ typing-booster ];
  };
}
```

## Related cairns

- [[nix-reference]]
