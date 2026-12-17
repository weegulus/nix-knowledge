---
source: cairns/nix-man-command-ref-nix-store-delete-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-delete-example

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/delete.md: Example --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/delete.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/delete.html

# Example

```console
$ nix-store --delete /nix/store/gjak3al7lj61x4gj6rln4f5pc5v0f67n-mesa-6.4
0 bytes freed (0.00 MiB)
error: cannot delete path `/nix/store/gjak3al7lj61x4gj6rln4f5pc5v0f67n-mesa-6.4' since it is still alive
```

## Related cairns

- [[nix-reference]]
