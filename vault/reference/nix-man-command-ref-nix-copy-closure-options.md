---
source: cairns/nix-man-command-ref-nix-copy-closure-options.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-copy-closure-options

> nix 2.35.6+jobserver (live) manual, command-ref/nix-copy-closure.md: Options -- - `--to` Copy the closure of _paths_ from a Nix store accessible from the local machine to the Nix store on the remote _machine_.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-copy-closure.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-copy-closure.html

# Options

- `--to`

  Copy the closure of _paths_ from a Nix store accessible from the local machine to the Nix store on the remote _machine_.
  This is the default behavior.

- `--from`

  Copy the closure of _paths_ from the Nix store on the remote _machine_ to the local machine's specified Nix store.

- `--gzip`

  Enable compression of the SSH connection.

- `--include-outputs`

  Also copy the outputs of [store derivation]s included in the closure.

  [store derivation]: https://nix.dev/manual/nix/latest/glossary.html#gloss-store-derivation

- `--use-substitutes` / `-s`

  Attempt to download missing store objects on the target from [substituters](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-substituters).
  Any store objects that cannot be substituted on the target are still copied normally from the source.
  This is useful, for instance, if the connection between the source and target machine is slow, but the connection between the target machine and `cache.nixos.org` (the default binary cache server) is fast.

{{#include ./opt-common.md}}

## Related cairns

- [[nix-reference]]
