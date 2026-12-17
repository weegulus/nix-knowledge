+++
name = "nix-lib-options-mergedefaultoption"
description = "lib.options.mergeDefaultOption -- A merge function that merges multiple definitions of an option into a single value :::{.caution} This function is used as the default merge operation in `lib.types.mkOptionType`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-options-mergedefaultoption", "lib-mergedefaultoption"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.options.mergeDefaultOption

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/options.nix:423` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.mergeDefaultOption`

noogle: https://noogle.dev/f/lib/options/mergeDefaultOption/

A merge function that merges multiple definitions of an option into a single value

:::{.caution}
This function is used as the default merge operation in `lib.types.mkOptionType`. In most cases, explicit usage of this function is unnecessary.
:::

# Inputs

`loc`
: location of the option in the configuration as a list of strings.

  e.g. `["boot" "loader "grub" "enable"]`

`defs`
: list of definition values and locations.

  e.g. `[ { file = "/foo.nix"; value = 1; } { file = "/bar.nix"; value = 2 } ]`

# Example
:::{.example}
## `lib.options.mergeDefaultOption` usage example

```nix
myType = mkOptionType {
  name = "myType";
  merge = mergeDefaultOption; # <- This line is redundant. It is the default already.
};
```

:::

# Merge behavior

Merging requires all definition values to have the same type.

- If all definitions are booleans, the result of a `foldl'` with the `or` operation is returned.
- If all definitions are strings, they are concatenated. (`lib.concatStrings`)
- If all definitions are integers and all are equal, the first one is returned.
- If all definitions are lists, they are concatenated. (`++`)
- If all definitions are attribute sets, they are merged. (`lib.mergeAttrs`)
- If all definitions are functions, the first function is applied to the result of the second function. (`f -> x: f x`)
- Otherwise, an error is thrown.
