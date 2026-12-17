---
source: cairns/nix-man-command-ref-nix-env-delete-generations-keep-most-recent-by-count-number-of-generations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-delete-generations-keep-most-recent-by-count-number-of-generations

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/delete-generations.md: Keep most-recent by count (number of generations) --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/delete-generations.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/delete-generations.html

## Keep most-recent by count (number of generations)

```console
$ nix-env --delete-generations +5
```

Suppose `30` is the current generation, and we currently have generations numbered `20` through `32`.

Then this command will delete generations `20` through `25` (`<= 30 - 5`),
and keep generations `26` through `31` (`> 30 - 5`).

## Related cairns

- [[nix-reference]]
