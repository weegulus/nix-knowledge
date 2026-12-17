---
source: cairns/nix-man-store-derivation-outputs-input-address-performance.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-derivation-outputs-input-address-performance

> nix 2.35.6+jobserver (live) manual, store/derivation/outputs/input-address.md: Performance -- The recursion in the algorithm is potentially inefficient: it could call itself once for each path by which a subderivation can be reached, i.e., `O(V^k)` ti...

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/derivation/outputs/input-address.md`
url: https://nix.dev/manual/nix/latest/store/derivation/outputs/input-address.html

### Performance

The recursion in the algorithm is potentially inefficient:
it could call itself once for each path by which a subderivation can be reached, i.e., `O(V^k)` times for a derivation graph with `V` derivations and with out-degree of at most `k`.
In the actual implementation, [memoisation](https://en.wikipedia.org/wiki/Memoization) is used to reduce this cost to be proportional to the total number of `inputDrvOutputs` encountered.

## Related cairns

- [[nix-reference]]
