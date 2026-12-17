+++
name = "nix-lib-strings-sanitizederivationname"
description = "lib.strings.sanitizeDerivationName -- Creates a valid derivation name from a potentially invalid one."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-strings-sanitizederivationname"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.strings.sanitizeDerivationName

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2962` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/strings/sanitizeDerivationName/

Creates a valid derivation name from a potentially invalid one.

# Inputs

`string`
: 1\. Function argument

# Type

```
sanitizeDerivationName :: String -> String
```

# Examples
:::{.example}
## `lib.strings.sanitizeDerivationName` usage example

```nix
sanitizeDerivationName "../hello.bar # foo"
=> "-hello.bar-foo"
sanitizeDerivationName ""
=> "unknown"
sanitizeDerivationName pkgs.hello
=> "-nix-store-2g75chlbpxlrqn15zlby2dfh8hr9qwbk-hello-2.10"
```

:::
