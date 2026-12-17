+++
name = "nix-lib-types-anything"
description = "lib.types.anything -- A type that accepts any value and recursively merges attribute sets together."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-types-anything"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.types.anything

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/types.nix:483` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

A type that accepts any value and recursively merges attribute sets
together. This type is recommended when the option type is unknown.

::: {.example}
# `types.anything`

Two definitions of this type like

```nix
{
  str = lib.mkDefault "foo";
  pkg.hello = pkgs.hello;
  fun.fun = x: x + 1;
}
```

```nix
{
  str = lib.mkIf true "bar";
  pkg.gcc = pkgs.gcc;
  fun.fun = lib.mkForce (x: x + 2);
}
```

will get merged to

```nix
{
  str = "bar";
  pkg.gcc = pkgs.gcc;
  pkg.hello = pkgs.hello;
  fun.fun = x: x + 2;
}
```
:::
