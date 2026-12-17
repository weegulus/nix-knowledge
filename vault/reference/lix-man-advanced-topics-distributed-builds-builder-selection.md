---
source: cairns/lix-man-advanced-topics-distributed-builds-builder-selection.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-advanced-topics-distributed-builds-builder-selection

> lix 2.96.0 manual, advanced-topics/distributed-builds.md: Builder selection -- The configuration(s) above specify several machines that can perform `i686-linux` builds.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/advanced-topics/distributed-builds.md`

## Builder selection
The configuration(s) above specify several machines that can perform `i686-linux` builds.
However, `granite` will only do builds that have the attribute

```nix
requiredSystemFeatures = [ "benchmark" ];
```

or

```nix
requiredSystemFeatures = [ "benchmark" "kvm" ];
```

`diorite` cannot do builds that require `kvm`, but `andesite` does support
such builds. For regular builds, `diorite` will be preferred over
`andesite` because it has a higher speed factor.

## Related cairns

- [[nix-reference]]
