---
source: cairns/manix-man-protocols-derivation-aterm-masked-derivations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-protocols-derivation-aterm-masked-derivations

> manix 2.37.0pre-5cc4538 manual, protocols/derivation-aterm.md: Masked derivations -- An input-addressed output path is computed by hashing the ATerm representation of a derivation that has been masked first: parts of it are blanked out before...

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/protocols/derivation-aterm.md`

## Masked derivations {#input-address-encoding}

An [input-addressed](https://nix.dev/manual/nix/latest/store/derivation/outputs/input-address.html) output path is computed by hashing the ATerm representation of a derivation that has been [masked](https://nix.dev/manual/nix/latest/store/derivation/outputs/input-address.html#input-masked-drv) first: parts of it are blanked out before hashing, so that derivations differing only in what was blanked hash alike.

Their encoding differs from the grammar above in two productions:

```ebnf
masked-derivation   = "Derive(" fields ")" ;

input-drv           = "(" drv-hash "," output-names ")" ;
drv-hash            = verbatim ;   (* lowercase hexadecimal *)
```

That is:

- There is no version header.
  A masked derivation is only ever constructed once dynamic derivations have been resolved away, so it never needs one, and `DrvWithVersion(...)` does not occur.

- An `inputDrvs` key is a hash rather than a store path, and its node is always the flat `output-names` — the nested form the `dynamic-derivations` version allows cannot appear, for the same reason.

See [input addressing](https://nix.dev/manual/nix/latest/store/derivation/outputs/input-address.html#input-masked-drv) for how those hashes are derived and why; in short, they identify an input derivation up to what it produces rather than how, so that changing where a fixed-output input is fetched from does not change anything downstream.

Replacing the input derivation paths with hashes like this is *input masking*, and is performed on all derivations.

Whether the outputs carry their paths depends on what is being hashed.
When computing a derivation's own output paths they are *output masked* too — `output-path`, and the environment variable named after each output, are empty — since those paths are what is being computed; the result is *fully masked*.
When hashing a derivation to stand in for it as an *input* to another, they are left as they are, and the result is *input-masked* only.

The result is not a derivation that can be built, written to the store, or read back by `parse`: its inputs name hashes, not paths.
It exists only to be hashed.

## Related cairns

- [[nix-reference]]
