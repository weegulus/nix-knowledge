---
source: cairns/manix-man-command-ref-nix-store-register-validity-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-command-ref-nix-store-register-validity-options

> manix 2.37.0pre-5cc4538 manual, command-ref/nix-store/register-validity.md: Options -- - `--reregister` Register the store objects even if they are already marked as valid in the store.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/command-ref/nix-store/register-validity.md`

# Options

- `--reregister`

  Register the store objects even if they are already marked as valid in the store.
  Without this flag, already-valid store objects are skipped.

- `--hash-given`

  Expect the NAR hash and size in the input, as described above, instead of computing them from the store objects.

{{#include ./opt-common.md}}

{{#include ../opt-common.md}}

{{#include ../env-common.md}}

[file system objects]: https://nix.dev/manual/nix/latest/store/file-system-object.html
[local store]: https://nix.dev/manual/nix/latest/store/types/local-store.html
[metadata]: https://nix.dev/manual/nix/latest/store/store-object.html#metadata
[store object]: https://nix.dev/manual/nix/latest/store/store-object.html
[store path]: https://nix.dev/manual/nix/latest/store/store-path.html
[validity]: https://nix.dev/manual/nix/latest/glossary.html#gloss-validity
[Nix Archive]: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive
[reference]: https://nix.dev/manual/nix/latest/glossary.html#gloss-reference
[closure]: https://nix.dev/manual/nix/latest/glossary.html#gloss-closure
[deriver]: https://nix.dev/manual/nix/latest/glossary.html#gloss-deriver

## Related cairns

- [[nix-reference]]
