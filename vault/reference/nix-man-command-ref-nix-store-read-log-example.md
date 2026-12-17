---
source: cairns/nix-man-command-ref-nix-store-read-log-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-store-read-log-example

> nix 2.35.6+jobserver (live) manual, command-ref/nix-store/read-log.md: Example --

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-store/read-log.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-store/read-log.html

# Example

```console
$ nix-store --read-log $(which ktorrent)
building /nix/store/dhc73pvzpnzxhdgpimsd9sw39di66ph1-ktorrent-2.2.1
unpacking sources
unpacking source archive /nix/store/p8n1jpqs27mgkjw07pb5269717nzf5f8-ktorrent-2.2.1.tar.gz
ktorrent-2.2.1/
ktorrent-2.2.1/NEWS
...
```

## Related cairns

- [[nix-reference]]
