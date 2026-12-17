---
source: cairns/nix-man-command-ref-nix-env-delete-generations-delete-explicit-generation-numbers.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-delete-generations-delete-explicit-generation-numbers

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/delete-generations.md: Delete explicit generation numbers --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/delete-generations.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/delete-generations.html

## Delete explicit generation numbers

```console
$ nix-env --delete-generations 3 4 8
```

Delete the generations numbered 3, 4, and 8, so long as the current active generation is not any of those.

## Related cairns

- [[nix-reference]]
