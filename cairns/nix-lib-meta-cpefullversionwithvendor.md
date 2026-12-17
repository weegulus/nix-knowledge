+++
name = "nix-lib-meta-cpefullversionwithvendor"
description = "lib.meta.cpeFullVersionWithVendor -- Generate CPE parts from inputs."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-meta-cpefullversionwithvendor"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.meta.cpeFullVersionWithVendor

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/meta.nix:716` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/meta/cpeFullVersionWithVendor/

Generate [CPE parts](#var-meta-identifiers-cpeParts) from inputs. Copies `vendor` and `version` to the output, and sets `update` to `*`.

# Inputs

`vendor`

: package's vendor

`version`

: package's version

# Type

```
cpeFullVersionWithVendor :: String -> String -> { update :: String; vendor :: String; version :: String; }
```

# Examples
:::{.example}
## `lib.meta.cpeFullVersionWithVendor` usage example

```nix
lib.meta.cpeFullVersionWithVendor "gnu" "1.2.3"
=> {
  vendor = "gnu";
  version = "1.2.3";
  update = "*";
}
```

:::
:::{.example}
## `lib.meta.cpeFullVersionWithVendor` usage in derivations

```nix
mkDerivation rec {
  version = "1.2.3";
  # ...
  meta = {
    # ...
    identifiers.cpeParts = lib.meta.cpeFullVersionWithVendor "gnu" version;
  };
}
```
:::
