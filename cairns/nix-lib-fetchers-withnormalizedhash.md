+++
name = "nix-lib-fetchers-withnormalizedhash"
description = "lib.fetchers.withNormalizedHash -- Wraps a function which accepts `outputHash{,Algo}` into one which accepts `hash` or `sha{256,512}` Example"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fetchers-withnormalizedhash"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fetchers.withNormalizedHash

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fetchers.nix:200` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fetchers/withNormalizedHash/

Wraps a function which accepts `outputHash{,Algo}` into one which accepts `hash` or `sha{256,512}`

# Example
```nix
withNormalizedHash { hashTypes = [ "sha256" "sha512" ]; } (
  { outputHash, outputHashAlgo, ... }:
  ...
)
```
is a function which accepts one of `hash`, `sha256`, or `sha512` (or the original's `outputHash` and `outputHashAlgo`).

Its `functionArgs` metadata only lists `hash` as a parameter, optional iff. `outputHash` was an optional parameter of
the original function.  `sha256`, `sha512`, `outputHash`, or `outputHashAlgo` are not mentioned in the `functionArgs`
metadata.

# Type
```
withNormalizedHash :: { hashTypes :: [String]; } -> (AttrSet -> a) -> (AttrSet -> a)
```

# Arguments

hashTypes
: the set of attribute names accepted as hash inputs, in addition to `hash`
: they must correspond to a valid value for `outputHashAlgo`, currently one of: `md5`, `sha1`, `sha256`, or `sha512`.

f
: the function to be wrapped

::: {.note}
In nixpkgs, `mkDerivation` rejects MD5 `outputHash`es, and SHA-1 is being deprecated.

As such, there is no reason to add `md5` to `hashTypes`, and
`sha1` should only ever be included for backwards compatibility.
:::

# Output

`withNormalizedHash { inherit hashTypes; } f` is functionally equivalent to
```nix
args: f (normalizeHash {
  inherit hashTypes;
  required = !(lib.functionArgs f).outputHash;
} args)
```

However, `withNormalizedHash` preserves `functionArgs` metadata insofar as possible,
and is implemented somewhat more efficiently.
