---
source: cairns/nix-man-command-ref-nix-store-gc-examples.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-gc-examples

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/gc.md: Examples -- To delete all unreachable paths, just do:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/gc.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/gc.html

# Examples

To delete all unreachable paths, just do:

```console
$ nix-store --gc
deleting `/nix/store/kq82idx6g0nyzsp2s14gfsc38npai7lf-cairo-1.0.4.tar.gz.drv'
...
8825586 bytes freed (8.42 MiB)
```

To delete at least 100 MiBs of unreachable paths:

```console
$ nix-store --gc --max-freed $((100 * 1024 * 1024))
```

## Related cairns

- [[nix-reference]]
