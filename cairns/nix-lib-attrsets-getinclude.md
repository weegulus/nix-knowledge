+++
name = "nix-lib-attrsets-getinclude"
description = "lib.attrsets.getInclude -- Get a package's `include` output."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-getinclude", "lib-getinclude"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.getInclude

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:2117` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.getInclude`

noogle: https://noogle.dev/f/lib/attrsets/getInclude/

Get a package's `include` output.
If the output does not exist, fallback to `.dev`, then to `.out`, and then to the default.

# Inputs

`pkg`

: The package whose `include` output will be retrieved.

# Type

```
getInclude :: Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.attrsets.getInclude` usage example

```nix
"${getInclude pkgs.openssl}"
=> "/nix/store/00000000000000000000000000000000-openssl-1.0.1r-dev"
```

:::
