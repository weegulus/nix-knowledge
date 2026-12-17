---
source: cairns/nix-man-development-benchmarking-basic-usage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-benchmarking-basic-usage

> nix 2.35.6+jobserver (live) manual, development/benchmarking.md: Basic Usage -- Run benchmark executables directly.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/benchmarking.md`
url: https://nix.dev/manual/nix/latest/development/benchmarking.html

### Basic Usage

Run benchmark executables directly. For example, to run store benchmarks:

```bash
./build/src/libstore-tests/nix-store-benchmarks
```

As more benchmark executables are added, run them similarly from their respective build directories.

## Related cairns

- [[nix-reference]]
