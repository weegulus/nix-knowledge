---
source: cairns/nix-man-protocols-store-path-fingerprint.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-store-path-fingerprint

> nix 2.35.6+jobserver (live) manual, protocols/store-path.md: Fingerprint -- -

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/store-path.md`
url: https://nix.dev/manual/nix/latest/protocols/store-path.html

## Fingerprint

- ```ebnf
  fingerprint = type ":sha256:" inner-digest ":" store ":" name
  ```

  Note that it includes the location of the store as well as the name to make sure that changes to either of those are reflected in the hash
  (e.g. you won't get `/nix/store/<digest>-name1` and `/nix/store/<digest>-name2`, or `/gnu/store/<digest>-name1`, with equal hash parts).

- `type` = one of:

  - ```ebnf
    | "text" { ":" store-path }
    ```

    This is for the
    ["Text"](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-text)
    method of content addressing store objects.
    The optional trailing store paths are the references of the store object.

  - ```ebnf
    | "source" { ":" store-path } [ ":self" ]
    ```

    This is for the
    ["Nix Archive"](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-nix-archive)
    method of content addressing store objects,
    if the hash algorithm is [SHA-256].
    Just like in the "Text" case, we can have the store objects referenced by their paths.
    Additionally, we can have an optional `:self` label to denote self-reference.

  - ```ebnf
    | "output:" id
    ```

    For either the outputs built from derivations,
    or content-addressed store objects that are not using one of the two above cases.
    To be explicit about the latter, that is currently these methods:

    - ["Flat"](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-flat)
    - ["Git"](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-git)
    - ["Nix Archive"](https://nix.dev/manual/nix/latest/store/store-object/content-address.html#method-nix-archive) if the hash algorithm is not [SHA-256].

    `id` is the name of the output (usually, "out").
    For content-addressed store objects, `id`, is always "out".

- `inner-digest` = base-16 representation of a SHA-256 hash of `inner-fingerprint`.
  The base-16 encoding uses lower-cased hex digits.

## Related cairns

- [[nix-reference]]
