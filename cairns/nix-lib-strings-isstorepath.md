+++
name = "nix-lib-strings-isstorepath"
description = "lib.strings.isStorePath -- Check whether a value `x` is a store path."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-isstorepath", "lib-isstorepath"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.isStorePath

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2736` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.isStorePath`

noogle: https://noogle.dev/f/lib/strings/isStorePath/

Check whether a value `x` is a store path.

# Inputs

`x`
: 1\. Function argument

# Type

```
isStorePath :: Any -> Bool
```

# Examples
:::{.example}
## `lib.strings.isStorePath` usage example

```nix
isStorePath "/nix/store/d945ibfx9x185xf04b890y4f9g3cbb63-python-2.7.11/bin/python"
=> false
isStorePath "/nix/store/d945ibfx9x185xf04b890y4f9g3cbb63-python-2.7.11"
=> true
isStorePath pkgs.python
=> true
isStorePath [] || isStorePath 42 || isStorePath {} || …
=> false
```

:::
