---
source: cairns/nix-man-development-benchmarking-profiling-with-benchmarks.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-benchmarking-profiling-with-benchmarks

> nix 2.35.6+jobserver (live) manual, development/benchmarking.md: Profiling with Benchmarks -- For deeper performance analysis, combine benchmarks with profiling tools:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/benchmarking.md`
url: https://nix.dev/manual/nix/latest/development/benchmarking.html

## Profiling with Benchmarks

For deeper performance analysis, combine benchmarks with profiling tools:

```bash
# Using Linux perf
perf record ./build/src/libstore-tests/nix-store-benchmarks
perf report
```

## Related cairns

- [[nix-reference]]
