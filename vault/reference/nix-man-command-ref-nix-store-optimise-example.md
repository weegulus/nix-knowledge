---
source: cairns/nix-man-command-ref-nix-store-optimise-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-optimise-example

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/optimise.md: Example --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/optimise.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/optimise.html

## Example

```console
$ nix-store --optimise
hashing files in `/nix/store/qhqx7l2f1kmwihc9bnxs7rc159hsxnf3-gcc-4.1.1'
...
541838819 bytes (516.74 MiB) freed by hard-linking 54143 files;
there are 114486 files with equal contents out of 215894 files in total
```

[Nix Archive]: https://nix.dev/manual/nix/latest/store/file-system-object/content-address.html#serial-nix-archive

## Related cairns

- [[nix-reference]]
