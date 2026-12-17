+++
name = "nix-lib-asserts-checkassertwarn"
description = "lib.asserts.checkAssertWarn -- Wrap a value with logic that throws an error when assertions fail and emits any warnings."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-asserts-checkassertwarn"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.asserts.checkAssertWarn

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/asserts.nix:195` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/asserts/checkAssertWarn/

Wrap a value with logic that throws an error when assertions
fail and emits any warnings.

# Inputs

`assertions`

: A list of assertions. If any of their `assertion` attrs is `false`, their `message` attrs will be emitted in a `throw`.

`warnings`

: A list of strings to emit as warnings. This function does no filtering on this list.

`val`

: A value to return, wrapped in `warn`, if a `throw` is not necessary.

# Type

```
checkAssertWarn :: [{ assertion :: Bool; message :: String; }] -> [String] -> a -> a
```

# Examples
:::{.example}
## `lib.asserts.checkAssertWarn` usage example
```nix
checkAssertWarn
  [ { assertion = false; message = "Will fail"; } ]
  [ ]
  null
stderr>        error:
stderr>        Failed assertions:
stderr>        - Will fail

checkAssertWarn
  [ { assertion = true; message = "Will not fail"; } ]
  [ "Will warn" ]
  null
stderr> evaluation warning: Will warn
null
```

:::
