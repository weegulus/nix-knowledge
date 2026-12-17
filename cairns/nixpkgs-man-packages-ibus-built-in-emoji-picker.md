+++
name = "nixpkgs-man-packages-ibus-built-in-emoji-picker"
description = "nixpkgs manual, packages/ibus.section.md: Built-in emoji picker -- The `ibus-engines.typing-booster` package contains a program named `emoji-picker`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/ibus.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-ibus-typing-booster-emoji-picker

## Built-in emoji picker {#sec-ibus-typing-booster-emoji-picker}

The `ibus-engines.typing-booster` package contains a program named `emoji-picker`. To display all emojis correctly, a special font such as `noto-fonts-color-emoji` is needed:

On NixOS, it can be installed using the following expression:

```nix
{ pkgs, ... }:
{
  fonts.packages = with pkgs; [ noto-fonts-color-emoji ];
}
```
