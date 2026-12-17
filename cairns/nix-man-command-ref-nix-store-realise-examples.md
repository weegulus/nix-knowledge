+++
name = "nix-man-command-ref-nix-store-realise-examples"
description = "nix 2.35.6+jobserver (live) manual, command-ref/nix-store/realise.md: Examples -- This operation is typically used to build [store derivation]s produced by `nix-instantiate`:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/realise.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/realise.html

# Examples

This operation is typically used to build [store derivation]s produced by
[`nix-instantiate`](https://nix.dev/manual/nix/latest/command-ref/nix-instantiate.html):

```console
$ nix-store --realise $(nix-instantiate ./test.nix)
/nix/store/6gwmy5jcnwdlz6aqqhksz863f1l8xc2w-aterm-2.3.1
```

This is essentially what [`nix-build`](https://nix.dev/manual/nix/latest/command-ref/nix-build.html) does.

To test whether a previously-built derivation is deterministic:

```console
$ nix-build '<nixpkgs>' --attr hello --check -K
```

Use [`nix-store --read-log`](./read-log.md) to show the stderr and stdout of a build:

```console
$ nix-store --read-log $(nix-instantiate ./test.nix)
```
