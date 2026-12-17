---
source: cairns/nix-man-command-ref-nix-env-delete-generations-keep-most-recent-by-time-number-of-days.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-env-delete-generations-keep-most-recent-by-time-number-of-days

> nix 2.35.6+jobserver (live) manual, command-ref/nix-env/delete-generations.md: Keep most-recent by time (number of days) --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-env/delete-generations.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-env/delete-generations.html

## Keep most-recent by time (number of days)

```console
$ nix-env --delete-generations 30d
```

This command will delete all generations older than 30 days, except for the generation that was active 30 days ago (if it currently exists).

## Related cairns

- [[nix-reference]]
