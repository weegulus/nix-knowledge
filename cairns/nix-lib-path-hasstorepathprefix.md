+++
name = "nix-lib-path-hasstorepathprefix"
description = "lib.path.hasStorePathPrefix -- Whether a path has a store path as a prefix."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-path-hasstorepathprefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.path.hasStorePathPrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/path/default.nix:500` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/path/hasStorePathPrefix/

Whether a [path](https://nixos.org/manual/nix/stable/language/values.html#type-path)
has a [store path](https://nixos.org/manual/nix/stable/store/store-path.html#store-path)
as a prefix.

:::{.note}
As with all functions of this `lib.path` library, it does not work on paths in strings,
which is how you'd typically get store paths.

Instead, this function only handles path values themselves,
which occur when Nix files in the store use relative path expressions.
:::

# Inputs

`path`

: 1\. Function argument

# Type

```
hasStorePathPrefix :: Path -> Bool
```

# Examples
:::{.example}
## `hasStorePathPrefix` usage example

```nix
# Subpaths of derivation outputs have a store path as a prefix
hasStorePathPrefix /nix/store/nvl9ic0pj1fpyln3zaqrf4cclbqdfn1j-foo/bar/baz
=> true

# The store directory itself is not a store path
hasStorePathPrefix /nix/store
=> false

# Derivation outputs are store paths themselves
hasStorePathPrefix /nix/store/nvl9ic0pj1fpyln3zaqrf4cclbqdfn1j-foo
=> true

# Paths outside the Nix store don't have a store path prefix
hasStorePathPrefix /home/user
=> false

# Not all paths under the Nix store are store paths
hasStorePathPrefix /nix/store/.links/10gg8k3rmbw8p7gszarbk7qyd9jwxhcfq9i6s5i0qikx8alkk4hq
=> false

# Store derivations are also store paths themselves
hasStorePathPrefix /nix/store/nvl9ic0pj1fpyln3zaqrf4cclbqdfn1j-foo.drv
=> true
```

:::
