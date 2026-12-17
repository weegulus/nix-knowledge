+++
name = "nix-lib-trivial-checklistofenum"
description = "lib.trivial.checkListOfEnum -- Check if the elements in a list are valid values from a enum, returning the identity function, or throwing an error message otherwise."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-checklistofenum", "lib-checklistofenum"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.checkListOfEnum

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:1041` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.checkListOfEnum`

noogle: https://noogle.dev/f/lib/trivial/checkListOfEnum/

Check if the elements in a list are valid values from a enum, returning the identity function, or throwing an error message otherwise.

# Inputs

`msg`

: 1\. Function argument

`valid`

: 2\. Function argument

`given`

: 3\. Function argument

# Type

```
checkListOfEnum :: String -> [a] -> [a] -> ((b -> b) | Never)
```

# Examples
:::{.example}
## `lib.trivial.checkListOfEnum` usage example

```nix
let colorVariants = ["bright" "dark" "black"]
in checkListOfEnum "color variants" [ "standard" "light" "dark" ] colorVariants;
=>
error: color variants: bright, black unexpected; valid ones: standard, light, dark
```

:::
