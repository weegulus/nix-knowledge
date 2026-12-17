+++
name = "lix-man-advanced-topics-pasta-known-issues-surrounding-pasta"
description = "lix 2.96.0 manual, advanced-topics/pasta.md: Known issues surrounding Pasta -- - Only the first DNS server in `/etc/resolv.conf` is considered: failover is not possible."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/advanced-topics/pasta.md`

## Known issues surrounding Pasta

- Only the first DNS server in `/etc/resolv.conf` is considered: failover is not possible.
- [Reduced feature set compared to the Linux kernel](https://passt.top/passt/about/#features)
- [Performance overhead in multi-gigabits contexts and IMIX MTUs](https://passt.top/passt/about/#performance_1)
