+++
name = "nix-lib-trivial-defaultto"
description = "lib.trivial.defaultTo -- Returns `maybeValue` if not null, otherwise return `default`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-trivial-defaultto", "lib-defaultto"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.trivial.defaultTo

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/trivial.nix:414` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.defaultTo`

noogle: https://noogle.dev/f/lib/trivial/defaultTo/

Returns `maybeValue` if not null, otherwise return `default`.

# Inputs

`default`

: 1\. Function argument

`maybeValue`

: 2\. Function argument

# Type

```
defaultTo :: a -> (b | Null) -> (b | a)
```

# Examples
:::{.example}
## `lib.trivial.defaultTo` usage example

```nix
defaultTo "default" null
=> "default"
defaultTo "default" "foo"
=> "foo"
defaultTo "default" false
=> false
```

:::
