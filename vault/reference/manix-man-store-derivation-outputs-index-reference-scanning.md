---
source: cairns/manix-man-store-derivation-outputs-index-reference-scanning.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-derivation-outputs-index-reference-scanning

> manix 2.37.0pre-5cc4538 manual, store/derivation/outputs/index.md: Reference scanning -- Besides the output checks, there is one more per-output setting.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/derivation/outputs/index.md`

## Reference scanning {#reference-scanning}

Besides the output checks, there is one more per-output setting.
It is *not* a check — nothing is verified about the produced store object — but it is configured in the same per-output manner, so it is documented here:

- [*unsafe discard references*]{#unsafe-discard-references}:
  Disables [scanning the output for run-time references](../../building.md#scanning-for-references) altogether.
  The output is then registered as having no references, regardless of its contents.

  This is useful, for example, when generating self-contained filesystem images with their own embedded Nix store:
  hashes found inside such an image refer to the embedded store and not to the host's Nix store.

  As the name suggests, this is unsafe: discarding references that are in fact needed at run time makes the closure incomplete, so copying the output elsewhere will not bring its dependencies along.

[closure]: https://nix.dev/manual/nix/latest/glossary.html#gloss-closure
[nar size]: https://nix.dev/manual/nix/latest/store/store-object.html#nar-size
[closure nar size]: https://nix.dev/manual/nix/latest/store/store-object.html#closure-nar-size
[reference]: https://nix.dev/manual/nix/latest/glossary.html#gloss-reference
[requisite]: https://nix.dev/manual/nix/latest/store/store-object.html#references

## Related cairns

- [[nix-reference]]
