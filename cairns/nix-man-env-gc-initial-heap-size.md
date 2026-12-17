+++
name = "nix-man-env-gc-initial-heap-size"
description = "nix 2.35.6+jobserver (live) environment variable GC_INITIAL_HEAP_SIZE -- If Nix has been configured to use the Boehm garbage collector, this variable sets the initial size of the heap in bytes."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual", "env-gc-initial-heap-size"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# env: GC_INITIAL_HEAP_SIZE

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/env-common.md`

- <span id="env-GC_INITIAL_HEAP_SIZE">[`GC_INITIAL_HEAP_SIZE`](#env-GC_INITIAL_HEAP_SIZE)</span>

  If Nix has been configured to use the Boehm garbage collector, this
  variable sets the initial size of the heap in bytes. It defaults to
  384 MiB. Setting it to a low value reduces memory consumption, but
  will increase runtime due to the overhead of garbage collection.
