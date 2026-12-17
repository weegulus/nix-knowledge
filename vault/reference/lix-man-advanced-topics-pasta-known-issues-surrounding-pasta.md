---
source: cairns/lix-man-advanced-topics-pasta-known-issues-surrounding-pasta.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-advanced-topics-pasta-known-issues-surrounding-pasta

> lix 2.96.0 manual, advanced-topics/pasta.md: Known issues surrounding Pasta -- - Only the first DNS server in `/etc/resolv.conf` is considered: failover is not possible.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/advanced-topics/pasta.md`

## Known issues surrounding Pasta

- Only the first DNS server in `/etc/resolv.conf` is considered: failover is not possible.
- [Reduced feature set compared to the Linux kernel](https://passt.top/passt/about/#features)
- [Performance overhead in multi-gigabits contexts and IMIX MTUs](https://passt.top/passt/about/#performance_1)

## Related cairns

- [[nix-reference]]
