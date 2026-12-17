+++
name = "nix-man-command-ref-nix-env-set-examples"
description = "nix 2.35.6+jobserver (live) manual, command-ref/nix-env/set.md: Examples -- The following updates a profile such that its current generation will contain just Firefox:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/set.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/set.html

## Examples

The following updates a profile such that its current generation will
contain just Firefox:

```console
$ nix-env --profile /nix/var/nix/profiles/browser --set firefox
```
