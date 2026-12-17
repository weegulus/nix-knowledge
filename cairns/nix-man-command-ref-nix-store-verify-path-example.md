+++
name = "nix-man-command-ref-nix-store-verify-path-example"
description = "nix 2.35.6+jobserver (live) manual, command-ref/nix-store/verify-path.md: Example -- To verify the integrity of the `svn` command and all its dependencies:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/verify-path.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/verify-path.html

## Example

To verify the integrity of the `svn` command and all its dependencies:

```console
$ nix-store --verify-path $(nix-store --query --requisites $(which svn))
```
