+++
name = "nix-lib-derivations-warnoninstantiate"
description = "lib.derivations.warnOnInstantiate -- Wrap a derivation such that instantiating it produces a warning."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-derivations-warnoninstantiate", "lib-warnoninstantiate"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.derivations.warnOnInstantiate

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/derivations.nix:254` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.warnOnInstantiate`

noogle: https://noogle.dev/f/lib/derivations/warnOnInstantiate/

Wrap a derivation such that instantiating it produces a warning.

All attributes will be wrapped with `lib.warn` except from `.meta`, `.name`,
and `.type` which are used by `nix search`, and `.outputName` which avoids
double warnings with `nix-instantiate` and `nix-build`.

# Inputs

`msg`
: The warning message to emit (via `lib.warn`).

`drv`
: The derivation to wrap.

# Type

```
warnOnInstantiate :: String -> Derivation -> Derivation
```

# Examples
:::{.example}
## `lib.derivations.warnOnInstantiate` usage example

```nix
{
  myPackage = warnOnInstantiate "myPackage has been renamed to my-package" my-package;
}
```

:::
