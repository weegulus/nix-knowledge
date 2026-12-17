---
source: cairns/nix-man-command-ref-conf-file-prefix-integer-settings.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-conf-file-prefix-integer-settings

> nix 2.35.6+jobserver (live) manual, command-ref/conf-file-prefix.md: Integer settings -- Settings that have an integer type support the suffixes `K`, `M`, `G` and `T`.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/conf-file-prefix.md`
url: https://nix.dev/manual/nix/latest/command-ref/conf-file-prefix.html

## Integer settings

Settings that have an integer type support the suffixes `K`, `M`, `G`
and `T`. These cause the specified value to be multiplied by 2^10,
2^20, 2^30 and 2^40, respectively. For instance, `--min-free 1M` is
equivalent to `--min-free 1048576`.

## Related cairns

- [[nix-reference]]
