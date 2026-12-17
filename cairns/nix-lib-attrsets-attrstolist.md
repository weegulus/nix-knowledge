+++
name = "nix-lib-attrsets-attrstolist"
description = "lib.attrsets.attrsToList -- Deconstruct an attrset to a list of name-value pairs as expected by `builtins.listToAttrs`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-attrstolist", "lib-attrstolist"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.attrsToList

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1124` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.attrsToList`

noogle: https://noogle.dev/f/lib/attrsets/attrsToList/

Deconstruct an attrset to a list of name-value pairs as expected by [`builtins.listToAttrs`](https://nixos.org/manual/nix/stable/language/builtins.html#builtins-listToAttrs).
Each element of the resulting list is an attribute set with these attributes:
- `name` (string): The name of the attribute
- `value` (any): The value of the attribute

The following is always true:
```nix
builtins.listToAttrs (attrsToList attrs) == attrs
```

:::{.warning}
The opposite is not always true. In general expect that
```nix
attrsToList (builtins.listToAttrs list) != list
```

This is because the `listToAttrs` removes duplicate names and doesn't preserve the order of the list.
:::

# Inputs

`set`

: The attribute set to deconstruct.

# Type

```
attrsToList :: { [String] :: a } -> [{ name :: String; value :: a; }]
```

# Examples
:::{.example}
## `lib.attrsets.attrsToList` usage example

```nix
attrsToList { foo = 1; bar = "asdf"; }
=> [ { name = "bar"; value = "asdf"; } { name = "foo"; value = 1; } ]
```

:::
