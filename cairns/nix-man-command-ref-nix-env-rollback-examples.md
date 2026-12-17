+++
name = "nix-man-command-ref-nix-env-rollback-examples"
description = "nix 2.35.6+jobserver (live) manual, command-ref/nix-env/rollback.md: Examples --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/rollback.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/rollback.html

# Examples

```console
$ nix-env --rollback
switching from generation 92 to 91
```

```console
$ nix-env --rollback
error: no generation older than the current (91) exists
```
