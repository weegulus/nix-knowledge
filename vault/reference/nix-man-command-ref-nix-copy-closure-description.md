---
source: cairns/nix-man-command-ref-nix-copy-closure-description.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-copy-closure-description

> nix 2.35.6+jobserver (live) manual, command-ref/nix-copy-closure.md: Description -- Given _paths_ from one machine, `nix-copy-closure` computes the closure of those paths (i.e.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-copy-closure.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-copy-closure.html

# Description

Given _paths_ from one machine, `nix-copy-closure` computes the [closure](https://nix.dev/manual/nix/latest/glossary.html#gloss-closure) of those paths (i.e. all their dependencies in the Nix store), and copies [store objects](https://nix.dev/manual/nix/latest/glossary.html#gloss-store-object) in that closure to another machine via SSH.
It doesn’t copy store objects that are already present on the other machine.

> **Note**
>
> While the Nix store to use on the local machine can be specified on the command line with the [`--store`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-store) option, the Nix store to be accessed on the remote machine can only be [configured statically](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#configuration-file) on that remote machine.

Since `nix-copy-closure` calls `ssh`, you may need to authenticate with the remote machine.
In fact, you may be asked for authentication _twice_ because `nix-copy-closure` currently connects twice to the remote machine: first to get the set of paths missing on the target machine, and second to send the dump of those paths.
When using public key authentication, you can avoid typing the passphrase with `ssh-agent`.

## Related cairns

- [[nix-reference]]
