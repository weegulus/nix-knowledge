---
source: cairns/nix-man-development-benchmarking-configure-build-with-benchmarks.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-benchmarking-configure-build-with-benchmarks

> nix 2.35.6+jobserver (live) manual, development/benchmarking.md: Configure Build with Benchmarks -- From the project root, configure the build with benchmarks enabled and optimization:

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/benchmarking.md`
url: https://nix.dev/manual/nix/latest/development/benchmarking.html

### Configure Build with Benchmarks

From the project root, configure the build with benchmarks enabled and optimization:

```bash
cd build
meson configure -Dbenchmarks=true -Dbuildtype=debugoptimized
```

The `debugoptimized` build type provides:
- Compiler optimizations for realistic performance measurements
- Debug symbols for profiling and analysis
- Balance between performance and debuggability

## Related cairns

- [[nix-reference]]
