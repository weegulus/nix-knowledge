+++
name = "nix-lib-asserts-assertmsg"
description = "lib.asserts.assertMsg -- Throw if `pred` is false, else return `pred`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-asserts-assertmsg", "lib-assertmsg"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.asserts.assertMsg

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/asserts.nix:53` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.assertMsg`

noogle: https://noogle.dev/f/lib/asserts/assertMsg/

Throw if `pred` is false, else return `pred`.
Intended to be used to augment asserts with helpful error messages.

# Inputs

`pred`

: Predicate that needs to succeed, otherwise `msg` is thrown

`msg`

: Message to throw in case `pred` fails

# Type

```
assertMsg :: Bool -> String -> Bool
```

# Examples
:::{.example}
## `lib.asserts.assertMsg` usage example

```nix
assertMsg false "nope"
stderr> error: nope
assert assertMsg ("foo" == "bar") "foo is not bar, silly"; ""
stderr> error: foo is not bar, silly
```

:::
