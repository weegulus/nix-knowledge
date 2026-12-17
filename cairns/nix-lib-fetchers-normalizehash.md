+++
name = "nix-lib-fetchers-normalizehash"
description = "lib.fetchers.normalizeHash -- Converts an attrset containing one of `hash`, `sha256` or `sha512`, into one containing `outputHash{,Algo}` as accepted by `mkDerivation`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fetchers-normalizehash"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fetchers.normalizeHash

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fetchers.nix:112` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/fetchers/normalizeHash/

Converts an attrset containing one of `hash`, `sha256` or `sha512`,
into one containing `outputHash{,Algo}` as accepted by `mkDerivation`.

An appropriate “fake hash” is substituted when the hash value is `""`,
as is the [convention for fetchers](#sec-pkgs-fetchers-updating-source-hashes-fakehash-method).

All other attributes in the set remain as-is.

# Type
```
normalizeHash :: { hashTypes :: [String]; required :: Bool; } -> AttrSet -> AttrSet
```

# Arguments

hashTypes
: the set of attribute names accepted as hash inputs, in addition to `hash`

required
: whether to throw if no hash was present in the input; otherwise returns the original input, unmodified

# Example
::: {.example}
## `lib.fetchers.normalizeHash` usage example
```nix
normalizeHash { } { hash = ""; foo = "bar"; }
=>
{
  outputHash = lib.fakeHash;
  outputHashAlgo = null;
  foo = "bar";
}
```

```nix
normalizeHash { } { sha256 = lib.fakeSha256; }
=>
{
  outputHash = lib.fakeSha256;
  outputHashAlgo = "sha256";
}
```

```nix
normalizeHash { } { sha512 = lib.fakeSha512; }
=>
{
  outputHash = lib.fakeSha512;
  outputHashAlgo = "sha512";
}
```
:::
