---
source: cairns/nix-man-protocols-store-path-inner-fingerprint.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-protocols-store-path-inner-fingerprint

> nix 2.35.6+jobserver (live) manual, protocols/store-path.md: Inner fingerprint -- - `inner-fingerprint` = one of the following based on `type`: - if `type` = `"text:" ...`: the string written to the resulting store path.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/protocols/store-path.md`
url: https://nix.dev/manual/nix/latest/protocols/store-path.html

## Inner fingerprint

- `inner-fingerprint` = one of the following based on `type`:

  - if `type` = `"text:" ...`:

    the string written to the resulting store path.

  - if `type` = `"source:" ...`:

    the [Nix Archive (NAR)] serialization of the [file system object](https://nix.dev/manual/nix/latest/store/file-system-object.html) of the store object.

  - if `type` = `"output:" id`:

    - For input-addressed derivation outputs:

      the [ATerm](https://nix.dev/manual/nix/latest/protocols/derivation-aterm.html) serialization of the derivation modulo fixed output derivations.

    - For content-addressed store paths:

      ```ebnf
      "fixed:out:" rec algo ":" hash ":"
      ```

      where

      - `rec` = one of:

        - ```ebnf
          | ""
          ```
          (empty string) for hashes of the flat (single file) serialization

        - ```ebnf
          | "r:"
          ```
          hashes of the for [Nix Archive (NAR)] (arbitrary file system object) serialization

        - ```ebnf
          | "git:"
          ```
          hashes of the [Git blob/tree](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects) [Merkel tree](https://en.wikipedia.org/wiki/Merkle_tree) format

      - ```ebnf
        algo = "md5" | "sha1" | "sha256"
        ```

      - `hash` = base-16 representation of the path or flat hash of the contents of the path (or expected contents of the path for fixed-output derivations).

      Note that `id` = `"out"`, regardless of the name part of the store path.
      Also note that NAR + SHA-256 must not use this case, and instead must use the `type` = `"source:" ...` case.

[Nix Archive (NAR)]: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive
[SHA-256]: https://en.m.wikipedia.org/wiki/SHA-256

## Related cairns

- [[nix-reference]]
