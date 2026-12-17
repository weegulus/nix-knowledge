---
source: cairns/nix-man-command-ref-nix-store-import-examples.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-import-examples

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/import.md: Examples -- Example Given a closure of GNU Hello as a file:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/import.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/import.html

# Examples

> **Example**
>
> Given a closure of GNU Hello as a file:
>
> ```shell-session
> $ storePath="$(nix-build '<nixpkgs>' -I nixpkgs=channel:nixpkgs-unstable -A hello --no-out-link)"
> $ nix-store --export $(nix-store --query --requisites $storePath) > hello.closure
> ```
>
> Import the closure into a [remote SSH store](https://nix.dev/manual/nix/latest/store/types/ssh-store.html) using the [`--store`](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-store) option:
>
> ```console
> $ nix-store --import --store ssh://alice@itchy.example.org < hello.closure
> ```

## Related cairns

- [[nix-reference]]
