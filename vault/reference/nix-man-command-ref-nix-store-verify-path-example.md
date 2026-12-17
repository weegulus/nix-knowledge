---
source: cairns/nix-man-command-ref-nix-store-verify-path-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-verify-path-example

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/verify-path.md: Example -- To verify the integrity of the `svn` command and all its dependencies:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/verify-path.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/verify-path.html

## Example

To verify the integrity of the `svn` command and all its dependencies:

```console
$ nix-store --verify-path $(nix-store --query --requisites $(which svn))
```

## Related cairns

- [[nix-reference]]
