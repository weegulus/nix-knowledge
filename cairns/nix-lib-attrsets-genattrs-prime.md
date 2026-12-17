+++
name = "nix-lib-attrsets-genattrs-prime"
description = "lib.attrsets.genAttrs' -- Like `genAttrs`, but allows the name of each attribute to be specified in addition to the value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-genattrs-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.genAttrs'

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:1382` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/attrsets/genAttrs'/

Like `genAttrs`, but allows the name of each attribute to be specified in addition to the value.
The applied function should return both the new name and value as a `nameValuePair`.
::: {.warning}
In case of attribute name collision the first entry determines the value,
all subsequent conflicting entries for the same name are silently ignored.
:::

# Inputs

`xs`

: A list of strings `s` used as generator.

`f`

: A function, given a string `s` from the list `xs`, returns a new `nameValuePair`.

# Type

```
genAttrs' :: [a] -> (a -> { name :: String; value :: b; }) -> { [String] :: b }
```

# Examples
:::{.example}
## `lib.attrsets.genAttrs'` usage example

```nix
genAttrs' [ "foo" "bar" ] (s: nameValuePair ("x_" + s) ("y_" + s))
=> { x_foo = "y_foo"; x_bar = "y_bar"; }
```

:::
