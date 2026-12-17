---
source: cairns/nix-man-development-benchmarking-benchmarks-not-building.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-benchmarking-benchmarks-not-building

> nix 2.35.6+jobserver (live) manual, development/benchmarking.md: Benchmarks not building -- Ensure benchmarks are enabled:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/benchmarking.md`
url: https://nix.dev/manual/nix/latest/development/benchmarking.html

### Benchmarks not building

Ensure benchmarks are enabled:
```bash
meson configure build | grep benchmarks
# Should show: benchmarks true
```

## Related cairns

- [[nix-reference]]
